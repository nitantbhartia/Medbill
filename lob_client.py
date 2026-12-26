"""Lob print-and-mail API: check addresses, mail a certified letter, cancel it, read its tracking.

Errors never carry Lob's response text, which can repeat a patient's name and address."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

import config

log = logging.getLogger(__name__)
LOB_API = "https://api.lob.com/v1"
REJECTED_STATUSES = {400, 404, 422}


class LobRejected(RuntimeError):
    """Lob understood the request and refused it. Trying again won't help."""


class LobUnavailable(RuntimeError):
    """Lob couldn't be reached, is busy, or our account needs attention. Worth trying again."""


def _multipart(fields: dict, pdf: bytes) -> tuple[bytes, str]:
    boundary = secrets.token_hex(16)
    parts = [f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
             for name, value in fields.items()]
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="letter.pdf"\r\n'
                 f"Content-Type: application/pdf\r\n\r\n".encode() + pdf + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def _request(method: str, path: str, body: bytes | None = None, headers: dict | None = None) -> dict:
    credentials = base64.b64encode(f"{config.LOB_API_KEY}:".encode()).decode()
    request = urllib.request.Request(f"{LOB_API}/{path}", data=body, method=method,
                                     headers={"Authorization": f"Basic {credentials}", **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=config.LOB_TIMEOUT_SECONDS) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as exc:
        log.error("Lob %s %s failed with status %s", method, path.split("?")[0], exc.code)
        error = LobRejected if exc.code in REJECTED_STATUSES else LobUnavailable
        raise error(f"http_{exc.code}") from exc
    except (OSError, ValueError) as exc:
        log.error("Lob %s %s could not be reached: %s", method, path.split("?")[0], type(exc).__name__)
        raise LobUnavailable("unreachable") from exc


def verify_address(address: dict) -> dict:
    """{"deliverability", "normalized"}: how Lob reads a US address, and its standard form."""
    body = urllib.parse.urlencode({
        "primary_line": address["line1"], "secondary_line": address["line2"],
        "city": address["city"], "state": address["state"], "zip_code": address["zip"],
    }).encode()
    result = _request("POST", "us_verifications", body, {"Content-Type": "application/x-www-form-urlencoded"})
    parts = result.get("components") or {}
    normalized = {**address, "line1": result.get("primary_line") or address["line1"],
                  "line2": result.get("secondary_line") or address["line2"],
                  "city": parts.get("city") or address["city"], "state": parts.get("state") or address["state"],
                  "zip": parts.get("zip_code") or address["zip"]}
    return {"deliverability": result.get("deliverability") or "undeliverable", "normalized": normalized}


def _address_fields(prefix: str, address: dict) -> dict:
    fields = {"name": address["name"], "company": address.get("company"), "address_line1": address["line1"],
              "address_line2": address.get("line2"), "address_city": address["city"],
              "address_state": address["state"], "address_zip": address["zip"], "address_country": "US"}
    return {f"{prefix}[{key}]": value for key, value in fields.items() if value}


def create_letter(pdf: bytes, sender: dict, recipient: dict, order_id: str, description: str = "Billing letter") -> dict:
    """Mail a PDF by certified mail. The same order_id never mails twice."""
    fields = {
        "description": description, "metadata[order_id]": order_id,
        **_address_fields("to", recipient), **_address_fields("from", sender),
        "color": "false", "double_sided": "false", "use_type": "operational", "extra_service": "certified",
    }
    body, content_type = _multipart(fields, pdf)
    return _request("POST", "letters", body, {"Content-Type": content_type, "Idempotency-Key": order_id})


def find_letter(order_id: str) -> dict | None:
    """The letter made for this order, if Lob has it. Used when a request timed out and we don't know."""
    query = urllib.parse.urlencode({"metadata[order_id]": order_id, "limit": 1})
    letters = _request("GET", f"letters?{query}").get("data") or []
    return letters[0] if letters else None


def get_letter(lob_id: str) -> dict:
    return _request("GET", f"letters/{urllib.parse.quote(lob_id)}")


def cancel_letter(lob_id: str) -> None:
    """Raises LobRejected once the letter is past its cancellation window."""
    if not _request("DELETE", f"letters/{urllib.parse.quote(lob_id)}").get("deleted"):
        raise LobRejected("not_deleted")


def _sent_at(timestamp: str) -> float | None:
    """When Lob signed a notice. Its guide doesn't say how the time is written, so seconds, milliseconds and ISO dates are all read."""
    if timestamp.isdecimal():
        return int(timestamp) / 1000 if len(timestamp) > 11 else int(timestamp)
    try:
        sent = datetime.fromisoformat(timestamp)
    except ValueError:
        return None
    return (sent if sent.tzinfo else sent.replace(tzinfo=timezone.utc)).timestamp()


def webhook_is_authentic(payload: bytes, signature: str, timestamp: str) -> bool:
    """A refusal logs which check failed, so a wrong secret can be told from an odd or old timestamp. Never the secret or signature."""
    sent_at = _sent_at(timestamp)
    if sent_at is None:
        log.warning("Lob webhook refused: unreadable timestamp %r", timestamp[:40])
        return False
    age = time.time() - sent_at
    if abs(age) > config.WEBHOOK_TOLERANCE_SECONDS:
        log.warning("Lob webhook refused: sent %.0f seconds ago", age)
        return False
    expected = hmac.new(config.LOB_WEBHOOK_SECRET.encode(), f"{timestamp}.".encode() + payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        log.warning("Lob webhook refused: the signature doesn't match LOB_WEBHOOK_SECRET")
        return False
    return True
