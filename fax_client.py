"""Sending a PDF by fax through Sinch's Fax API (v3). https://developers.sinch.com/docs/fax/api-reference/

Only two calls: send a fax, and read a fax's status. Sinch's own status is what counts: a callback only tells us to look.
"""

from __future__ import annotations

import base64
import json
import logging
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request

import config

log = logging.getLogger(__name__)
BASE = "https://fax.api.sinch.com/v3/projects"
TOKEN_URL = "https://auth.sinch.com/oauth2/token"
DONE = {"COMPLETED": "delivered", "FAILURE": "failed"}
_token: tuple[str, float] | None = None


class FaxRejected(Exception):
    """Sinch won't send this fax (bad number, blocked destination, unreadable file). Retrying won't help."""


class FaxUnavailable(Exception):
    """Sinch didn't answer or had a problem of its own. Try again later."""


def is_configured() -> bool:
    return bool(config.SINCH_PROJECT_ID and config.SINCH_KEY_ID and config.SINCH_KEY_SECRET)


def _basic() -> str:
    return "Basic " + base64.b64encode(f"{config.SINCH_KEY_ID}:{config.SINCH_KEY_SECRET}".encode()).decode()


def _bearer() -> str:
    """OAuth for production (Sinch rate-limits basic auth). Tokens are reused until a minute before they expire."""
    global _token
    if _token and _token[1] > time.time() + 60:
        return "Bearer " + _token[0]
    request = urllib.request.Request(TOKEN_URL, data=b"grant_type=client_credentials", method="POST",
                                     headers={"Authorization": _basic(), "Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read())
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise FaxUnavailable("auth") from exc
    _token = (data["access_token"], time.time() + int(data.get("expires_in") or 3600))
    return "Bearer " + _token[0]


def _call(method: str, path: str, body: bytes | None = None, content_type: str | None = None) -> dict:
    headers = {"Authorization": _bearer(), "Accept": "application/json"}
    if content_type:
        headers["Content-Type"] = content_type
    request = urllib.request.Request(f"{BASE}/{config.SINCH_PROJECT_ID}/{path}", data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as exc:
        exc.read()  # the body can repeat the number; it isn't logged
        if 400 <= exc.code < 500 and exc.code not in (401, 403, 408, 429):
            raise FaxRejected(f"sinch_{exc.code}") from exc
        raise FaxUnavailable(f"sinch_{exc.code}") from exc
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise FaxUnavailable("network") from exc


def send(pdf: bytes, to: str, callback_url: str | None = None, header: str = "") -> dict:
    """Start a fax. Returns Sinch's fax object ({"id", "status", ...})."""
    boundary = "bk" + secrets.token_hex(12)
    fields = {"to": to, "maxRetries": str(config.FAX_MAX_RETRIES), "imageConversionMethod": "MONOCHROME"}
    if config.FAX_FROM_NUMBER:
        fields["from"] = config.FAX_FROM_NUMBER
    if callback_url:
        fields.update(callbackUrl=callback_url, callbackUrlContentType="application/json")
    if header:
        fields["headerText"] = header[:50]
    parts = [f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"\r\n\r\n{value}\r\n".encode() for key, value in fields.items()]
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"appeal.pdf\"\r\n"
                 "Content-Type: application/pdf\r\n\r\n".encode() + pdf + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    return _call("POST", "faxes", b"".join(parts), f"multipart/form-data; boundary={boundary}")


def get(fax_id: str) -> dict:
    return _call("GET", f"faxes/{urllib.parse.quote(fax_id)}")


def to_e164(number: str) -> str | None:
    """A US or Canadian fax number as +1XXXXXXXXXX, or None."""
    digits = "".join(ch for ch in str(number or "") if ch.isdigit())
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10 or digits[0] in "01" or digits[3] in "01":
        return None
    if digits[:3] in NOT_US_OR_CANADA or digits[3:6] in PREMIUM_EXCHANGES:
        return None
    return "+1" + digits


# Area codes in the +1 system that are other countries (mostly the Caribbean), plus premium and non-geographic codes.
# Calls there can cost far more than a US fax, and a fax that fails is refunded.
NOT_US_OR_CANADA = frozenset({
    "242", "246", "264", "268", "284", "345", "441", "473", "649", "658", "664", "721", "758", "767", "784", "809", "829",
    "849", "868", "869", "876", "500", "521", "522", "533", "544", "566", "577", "588", "600", "700", "900",
})
PREMIUM_EXCHANGES = frozenset({"976"})
