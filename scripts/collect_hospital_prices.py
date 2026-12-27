"""Collect hospitals' own published prices for data/published, from the files federal rules make them post.

Run the steps in order, on a small list of hospitals, from the repo root:

  python scripts/collect_hospital_prices.py find --missing 20   # or --oldest 20, or --only fl/miami/jackson-health-system-miami,...
  python scripts/collect_hospital_prices.py parse               # download, read and delete each file
  python scripts/collect_hospital_prices.py check               # what is accepted, what is held back and why, prices to look up by hand
  python scripts/collect_hospital_prices.py write               # put the accepted prices into data/published
  python scripts/collect_hospital_prices.py bump                # so production reloads them
  python -m pytest -q tests/test_price_list.py tests/test_published_data.py tests/test_collect_hospital_prices.py

find        --missing takes the biggest hospitals without prices, --oldest the ones whose file is oldest; both skip any tried lately
check       writes accepted.json; delete a hospital from it to keep that one out
JSON files need `pip install ijson`, which the web server doesn't.

~/Library/Application Support/BillKarma/price-data (or --folder) holds what carries over between runs:
  hospitals.csv  hospital (page address), name, address, city, state, zip, npi, beds, website
  state.json     "tried": hospital, date and result; "refused": sites never to ask again; "links": files known but not used yet
  work/          this run's found.json, accepted.json and parsed files; empty it before a new list

A file counts for a hospital only when it gives the hospital's own street address, or its NPI, and the name agrees. One request
at a time for each site, three seconds apart. A site that answers 401, 403, 429 or a bot check is never asked again."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import statistics
import struct
import sys
import threading
import time
import urllib.error
import urllib.request
import zipfile
import zlib
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import date, datetime, timedelta
from urllib.parse import quote, urljoin, urlparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from procedure_names import GROUP_OF, NAMES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "published")
FOLDER = os.path.expanduser("~/Library/Application Support/BillKarma/price-data")
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
OLDEST = "2025-01-01"  # older files are left out
MIN_SERVICES = 20  # fewer than this and the page would mislead more than help
GRADED_MIN = 20  # single-price procedures needed before a hospital's prices also count towards its grade
csv.field_size_limit(1 << 30)


# --- reading a file -------------------------------------------------------------------------------------------------

CODE_TYPES = {"CPT", "HCPCS", "CPTHCPCS", "HCPCSCPT", "CPT4", "HCPC", "CPTCODE", "HCPCSCODE"}
# Payers that stand for the list or cash price rather than an insurer
NOT_AN_INSURER = re.compile(r"default|non-?negotiated|self.?pay|uninsured|cash price|gross charge|chargemaster", re.I)


def number(value) -> float | None:
    try:
        n = float(str(value or "").replace("$", "").replace(",", "").strip())
    except ValueError:
        return None
    return n if 0 < n < 5e6 else None


def iso_date(value) -> str:
    text = str(value or "").strip().split("T")[0].split(" ")[0]
    for form in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%m-%d-%Y", "%Y/%m/%d", "%Y%m%d"):
        try:
            return datetime.strptime(text, form).date().isoformat()
        except ValueError:
            pass
    return ""


def _column(name: str) -> str:
    return re.sub(r"\s*\|\s*", "|", re.sub(r"\s+", " ", name.strip().lower().lstrip("\ufeff")))


def _facts(d: dict) -> dict:
    def items(v):
        return [str(x) for x in v] if isinstance(v, list) else [x.strip() for x in str(v or "").split("|") if x.strip()]
    return {"name": str(d.get("hospital_name") or ""), "updated": iso_date(d.get("last_updated_on")), "npis": items(d.get("type_2_npi")),
            "locations": items(d.get("location_name") or d.get("hospital_location")), "addresses": items(d.get("hospital_address"))}


def _csv_top(rows) -> tuple[dict, list[str]]:
    """(facts, column names): the two hospital lines, then the row that names the columns."""
    above = []
    for row in rows:
        names = [_column(c) for c in row]
        if "code|1" in names:
            for top, values in zip(above, above[1:]):
                keys = [_column(c) for c in top]
                if "hospital_name" in keys or "last_updated_on" in keys:
                    return _facts(dict(zip(keys, (v.strip() for v in values)))), names
            return _facts({}), names
        above.append(row)
        if len(above) > 12:
            break
    raise ValueError("no column names in the first lines")


def _read_csv(stream, codes):
    head = stream.peek(4)[:2]
    text = io.TextIOWrapper(stream, encoding="utf-16" if head in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", errors="replace", newline="")
    rows = csv.reader(line.replace("\0", "") for line in text)
    facts, columns = _csv_top(rows)
    yield facts
    at = {}
    for i, name in enumerate(columns):
        at.setdefault(name, i)
    code_columns = [(i, at.get(f"{name}|type")) for name, i in at.items() if re.fullmatch(r"code\|\[?(\d+|[ivx]+)\]?", name)]
    wide = [(i, m[1]) for i, name in enumerate(columns) if (m := re.fullmatch(r"standard_charge\|(.+)\|negotiated_dollar", name))]

    for row in rows:
        def cell(*names):
            return next((row[at[n]].strip() for n in names if n in at and at[n] < len(row)), "")
        found = [row[i].strip().upper() for i, kind in code_columns if i < len(row) and row[i].strip().upper() in codes
                 and kind is not None and kind < len(row) and re.sub(r"[^A-Z0-9]", "", row[kind].upper()) in CODE_TYPES]
        if not found:
            continue
        if "standard_charge|negotiated_dollar" in at:
            payers = [(cell("payer_name") + "|" + cell("plan_name"), number(cell("standard_charge|negotiated_dollar")))]
        else:
            payers = [(payer, number(row[i])) for i, payer in wide if i < len(row)]
        for code in dict.fromkeys(found):
            yield _row(code, cell("description"), cell("setting"), cell("billing_class"), cell("modifiers", "modifier"),
                       cell("standard_charge|gross", "standard_charge|gross_charge"), cell("standard_charge|discounted_cash"),
                       cell("standard_charge|min"), cell("standard_charge|max"), payers)


def _row(code, text, setting, billing_class, modifiers, gross, cash, low, high, payers) -> dict:
    payers = [(name, amount) for name, amount in payers if amount]
    amounts = [amount for name, amount in payers if not NOT_AN_INSURER.search(name)]
    return {"code": code, "text": text, "setting": setting.lower(), "class": billing_class.lower(), "modifiers": modifiers.strip(), "gross": number(gross),
            "cash": number(cash), "low": number(low), "high": number(high), "stand_in": bool(payers) and not amounts,
            "paid_low": min(amounts, default=None), "paid_high": max(amounts, default=None)}


class _NoMarks:
    """The stream without byte-order marks, which some files put before each joined document."""
    def __init__(self, raw):
        self.raw = raw

    def read(self, n=-1):
        return self.raw.read(n).replace(b"\xef\xbb\xbf", b"") if n else b""


def _read_json(stream, codes):
    import ijson
    from ijson.common import ObjectBuilder
    top, sent, held, builder, inside = {}, False, [], None, None
    for prefix, event, value in ijson.parse(_NoMarks(stream), multiple_values=True, use_float=True):
        if builder is not None:
            builder.event(event, value)
            if prefix == inside and event == "end_map":
                held += _json_rows(builder.value, codes)
                builder = None
                if sent:
                    yield from held
                    held = []
        elif prefix.endswith("standard_charge_information.item") and event == "start_map":
            if top.get("last_updated_on") and not sent:
                yield _facts(top)
                sent = True
            builder, inside = ObjectBuilder(), prefix
            builder.event(event, value)
        elif event in ("string", "number"):
            name = prefix.removeprefix("item.")
            if name.endswith(".item") and name.count(".") == 1:
                top.setdefault(name[:-5], []).append(value)
            elif "." not in name:
                top.setdefault(name, value)
    if not sent:  # some files keep the date at the end
        yield _facts(top)
    yield from held


def _json_rows(item: dict, codes) -> list[dict]:
    found = [str(c.get("code") or "").strip().upper() for c in item.get("code_information") or []
             if re.sub(r"[^A-Z0-9]", "", str(c.get("type") or "").upper()) in CODE_TYPES]
    rows = []
    for charge in item.get("standard_charges") or []:
        modifiers = charge.get("modifier_code") or charge.get("modifiers") or ""
        payers = [(f"{p.get('payer_name')}|{p.get('plan_name')}", number(p.get("standard_charge_dollar"))) for p in charge.get("payers_information") or []]
        for code in dict.fromkeys(c for c in found if c in codes):
            rows.append(_row(code, item.get("description") or "", charge.get("setting") or "", charge.get("billing_class") or "",
                             "|".join(map(str, modifiers)) if isinstance(modifiers, list) else str(modifiers), charge.get("gross_charge"),
                             charge.get("discounted_cash"), charge.get("minimum"), charge.get("maximum"), payers))
    return rows


def read_file(path: str, codes=NAMES):
    """The file's own facts (name, addresses, NPIs, date), then every charge row for our codes, one at a time."""
    with open(path, "rb") as f:
        magic = f.read(2)
    if magic == b"PK":
        archive = zipfile.ZipFile(path)
        streams = [archive.open(n) for n in archive.namelist() if n.lower().endswith((".csv", ".json", ".txt")) and "__MACOSX" not in n]
    else:
        streams = [(gzip.open if magic == b"\x1f\x8b" else open)(path, "rb")]
    if not streams:
        raise ValueError("nothing to read inside")
    for raw in streams:
        stream = io.BufferedReader(raw, 1 << 20)
        start = stream.peek(64)[:64].lstrip(b"\xef\xbb\xbf \r\n\t")[:1]
        if start == b"<":
            raise ValueError("a web page, not a price file")
        yield from (_read_json if start in (b"{", b"[") else _read_csv)(stream, codes)


# --- one price per procedure ----------------------------------------------------------------------------------------

DOCTORS_FEE = re.compile(r"\bPR\b|\bPRO\b|\bPROF(EE|ESSIONAL)?\b|\bPRO ?FEE\b|INTERP", re.I)


def limits(price_rows) -> dict[str, dict]:
    """For each code, the range prices already published fall in. One outside it is a units mistake or another service."""
    gross, paid, ranged = defaultdict(list), defaultdict(list), set()
    for r in price_rows:
        gross[r["cpt_code"]].append(float(r["gross"]))
        if r["insurer_low"]:
            paid[r["cpt_code"]].append(float(r["insurer_low"]))
        if r["gross_high"]:
            ranged.add(r["cpt_code"])
    return {c: {"low": min(g), "high": max(g), "typical": statistics.median(g), "paid_low": min(paid[c], default=0), "ranged": c in ranged}
            for c, g in gross.items() if len(g) >= 5}


def prices(rows, limit: dict[str, dict]) -> dict[str, dict]:
    """{code: gross, gross_high, cash, insurer_low, insurer_high, text} for outpatient hospital charges in dollars.

    gross is the lowest list price and gross_high the highest, when departments differ by no more than double; for an ER visit or
    a procedure, where lines that differ are different services, the code is left out. cash is given only when there is just one.
    The insurer range is the file's own, and is left out when it can't be right next to the list price."""
    by_code, rates_only, er_visits = defaultdict(list), defaultdict(list), defaultdict(set)
    for r in rows:
        if r["setting"] == "inpatient" or r["class"] == "professional" or DOCTORS_FEE.search(r["text"]):
            continue
        if r["modifiers"] in ("25", "27") and r["code"].startswith("9928") and r["gross"]:
            er_visits[r["code"]].add(r["gross"])  # the same visit on a day when more was done
        if not r["modifiers"]:
            (by_code if r["gross"] else rates_only)[r["code"]].append(r)
    found = {}
    for code, lines in by_code.items():
        ok = limit.get(code)
        gross = sorted({r["gross"] for r in lines} | er_visits[code])
        if not ok or not ok["low"] <= gross[0] <= ok["high"] or (len(gross) > 1 and (not ok["ranged"] or gross[-1] > 2 * gross[0])):
            continue
        cash = {r["cash"] for r in lines if r["cash"]}
        cash = cash.pop() if len(cash) == 1 else None
        text = lines[0]["text"]
        if not any(r["low"] or r["high"] or r["paid_low"] or r["stand_in"] for r in lines):
            lines = rates_only[code]  # many files give insurers' rates on rows of their own, without a list price
        if any(r["stand_in"] for r in lines):  # the file's own range counts the stand-in as an insurer
            low, high = [r["paid_low"] for r in lines if r["paid_low"]], [r["paid_high"] for r in lines if r["paid_high"]]
        else:
            low = [r["low"] for r in lines if r["low"]] or [r["paid_low"] for r in lines if r["paid_low"]]
            high = [r["high"] for r in lines if r["high"]] or [r["paid_high"] for r in lines if r["paid_high"]]
        paid = low and high and max(gross[0] / 100, ok["paid_low"]) <= min(low) <= max(high) <= 3 * gross[0]
        found[code] = {"gross": gross[0], "gross_high": gross[-1] if len(gross) > 1 else None, "text": text,
                       "cash": cash if cash and gross[0] / 50 <= cash <= gross[0] else None,
                       "insurer_low": min(low) if paid else None, "insurer_high": max(high) if paid else None}
    return found


def why_not(found: dict[str, dict], limit: dict[str, dict]) -> str:
    """Why a whole file is held back, or an empty string."""
    if len(found) < MIN_SERVICES:
        return f"only {len(found)} services with a list price"
    times = [v["gross"] / limit[c]["typical"] for c, v in found.items()]
    middle = statistics.median(times)
    if not 0.15 <= middle <= 7:
        return f"list prices are {middle:.2f} times the typical ones"
    if sum(not 0.2 <= t <= 5 for t in times) > len(times) / 3:  # often a clinic's or doctor's charges mixed in
        return "over a third of the list prices are far from typical"
    if len({v["gross"] for v in found.values()}) < len(found) / 5:
        return "too few different prices"
    visits = [found[c]["gross"] for c in ("99281", "99282", "99283", "99284", "99285") if c in found]
    return "the most serious ER visit costs less than the least" if len(visits) > 1 and visits[-1] < visits[0] else ""


# --- whose file is it? ----------------------------------------------------------------------------------------------

SHORT = dict(p.split(":") for p in (
    "street:st avenue:ave av:ave boulevard:blvd road:rd drive:dr lane:ln parkway:pkwy highway:hwy place:pl court:ct north:n south:s east:e west:w "
    "northwest:nw northeast:ne southwest:sw southeast:se saint:st mount:mt circle:cir square:sq terrace:ter freeway:fwy route:rt rte:rt center:ctr "
    "plaza:plz one:1 two:2 three:3 first:1 second:2 third:3 fourth:4 fifth:5 sixth:6 seventh:7 eighth:8 ninth:9 tenth:10 eleventh:11 twelfth:12").split())
STREET_WORDS = set("st ave blvd rd dr ln pkwy hwy pl ct cir sq ter way fwy n s e w nw ne sw se loop plz rt ctr".split())
COMMON_WORDS = set("the of and at a an in for inc llc lp ltd co corp corporation company hospital hospitals medical center centre ctr med health hlth "
                   "healthcare care system systems regional community general memorial campus dba network services district association".split())
KINDS = {"children", "childrens", "psychiatric", "behavioral", "rehabilitation", "womens", "heart", "surgical", "orthopedic", "cancer", "specialty"}


def _words(text: str) -> list[str]:
    text = re.sub(r"[.'’]", "", (text or "").lower().replace("_", " "))
    return [SHORT.get(w, w) for w in re.findall(r"[a-z0-9]+", re.sub(r"\b(\d+)(st|nd|rd|th)\b", r"\1", text))]


def same_address(hospital: dict, text: str) -> bool:
    """Same house number, same street, and the same ZIP code or city."""
    ours, theirs = _words(hospital["address"]), _words(text)
    house = next((w for w in ours if w[0].isdigit()), None)
    if house not in theirs:
        return False
    street = [w for w in ours[ours.index(house) + 1:] if w not in STREET_WORDS and (len(w) > 1 or w.isdigit())]
    after = theirs[theirs.index(house) + 1:][:8]
    zips = re.findall(r"\b\d{5}\b", re.sub(r"^\D*\d+", "", text.replace("_", " ")))
    city = " ".join(_words(hospital["city"]))
    return bool(street) and street[0] in after and (hospital["zip"][:5] in zips or bool(city) and city in " ".join(theirs))


def same_name(ours: str, theirs: str) -> bool:
    """At least half the telling words agree, and neither is a children's, psychiatric or other special hospital the other isn't."""
    a, b = set(_words(ours)), set(_words(theirs))
    if (a & KINDS) != (b & KINDS):
        return False
    x, y = (a - COMMON_WORDS, b - COMMON_WORDS) if a - COMMON_WORDS and b - COMMON_WORDS else (a, b)
    return bool(x and y) and 2 * len(x & y) >= min(len(x), len(y))


def belongs(hospital: dict, facts: dict) -> bool:
    """True when the file names this hospital at its address. A clinic or unit inside another hospital doesn't count as that hospital."""
    names, addresses = facts["locations"], facts["addresses"]
    if hospital.get("npi") and hospital["npi"] in facts["npis"] and any(same_name(hospital["name"], n) for n in names[:1] + [facts["name"]]):
        return True
    for i, address in enumerate(addresses):
        if same_address(hospital, address):
            here = [names[i]] if len(names) == len(addresses) else names[:1]
            if any(same_name(hospital["name"], n) for n in here + ([facts["name"]] if i == 0 else [])):
                return True
    return False


# --- fetching -------------------------------------------------------------------------------------------------------

PAUSE = 3  # seconds between two requests to one site
BOT_CHECK = re.compile(rb"captcha|just a moment|cf-chl|challenge-platform|incapsula|access denied|verify you are human", re.I)


class Refused(Exception):
    pass


refused: dict[str, dict] = {}  # site: date and reason, kept in state.json
_locks: dict[str, threading.Lock] = defaultdict(threading.Lock)
_last: dict[str, float] = {}


def site_of(url: str) -> str:
    return urlparse(url).netloc.lower().removeprefix("www.")


def refuse(url: str, reason: str):
    refused[site_of(url)] = {"date": date.today().isoformat(), "reason": reason}
    raise Refused(reason)


@contextmanager
def fetch(url: str, start: int = 0):
    """One request at a time for each site, PAUSE seconds apart; a site that has refused is never asked again."""
    site = site_of(url)
    if not url.lower().startswith(("https://", "http://")):
        raise ValueError("not a web address")
    with _locks[site]:
        if site in refused:
            raise Refused(refused[site]["reason"])
        time.sleep(max(0, _last.get(site, 0) + PAUSE - time.monotonic()))
        headers = {"User-Agent": USER_AGENT, **({"Range": f"bytes={start}-"} if start else {})}
        try:
            with urllib.request.urlopen(urllib.request.Request(quote(url, safe="%/:=&?~#+!$,;'@()*[]|"), headers=headers), timeout=60) as response:
                yield response
        except urllib.error.HTTPError as error:
            if error.code in (401, 403, 429) or error.headers.get("cf-mitigated"):
                if site_of(error.url or url) != site:  # sent on to another site, which refused
                    refused[site_of(error.url)] = {"date": date.today().isoformat(), "reason": str(error.code)}
                refuse(url, str(error.code))
            raise
        finally:
            _last[site] = time.monotonic()


def not_a_page(url: str, part: bytes) -> bytes:
    """The start of an answer, unless it is a web page; a bot check stops the site for good."""
    if part.lstrip(b"\xef\xbb\xbf \r\n\t")[:1] == b"<":
        if BOT_CHECK.search(part):
            refuse(url, "bot check")
        raise ValueError("a web page, not a file")
    return part


def download(url: str, path: str) -> None:
    """Carries on from what an earlier try left behind."""
    have = os.path.getsize(path) if os.path.exists(path) else 0
    try:
        with fetch(url, have) as response:
            first = response.read(65536)
            if response.status != 206:
                not_a_page(url, first)
            with open(path, "ab" if response.status == 206 else "wb") as out:
                out.write(first)
                shutil.copyfileobj(response, out, 1 << 20)
            if response.length:
                raise OSError(f"download ended {response.length} bytes short")
    except urllib.error.HTTPError as error:
        if error.code != 416:  # 416: it was already whole
            raise


def listed_files(website: str) -> list[tuple[str, str]]:
    """(location, file) for each price file a website names in its cms-hpt.txt."""
    for host in dict.fromkeys((f"www.{website}", website)):
        try:
            with fetch(f"https://{host}/cms-hpt.txt") as response:
                text, base = response.read(3_000_000), response.geturl()
            text = not_a_page(base, text).decode("utf-8-sig", "replace")
        except Refused:
            return []
        except (OSError, ValueError):
            continue
        found, location = [], ""
        for name, value in re.findall(r"^\s*(location-name|mrf-url)\s*:\s*(\S.*?)\s*$", text, re.I | re.M):
            if name.lower() == "mrf-url":
                found.append((location, urljoin(base, value)))
            else:
                location = value
        if found:
            return found
    return []


def first_facts(url: str) -> dict:
    """What the file says about itself, from its first part, so a file nobody needs is never fetched whole."""
    with fetch(url) as response:
        part = not_a_page(url, response.read(98304))
    if part[:2] == b"PK":
        name, extra = struct.unpack("<HH", part[26:30])
        body = part[30 + name + extra:]
        part = zlib.decompressobj(-15).decompress(body, 300_000) if part[8:10] == b"\x08\x00" else body
    elif part[:2] == b"\x1f\x8b":
        part = zlib.decompressobj(31).decompress(part, 300_000)
    text = part.decode("utf-16" if part[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", "replace")
    if text.lstrip()[:1] not in ("{", "["):
        return _csv_top(csv.reader(io.StringIO(text.replace("\0", ""))))[0]
    top, found = text.split('"standard_charge_information"')[0], {}
    for name, value in re.findall(r'"(\w+)"\s*:\s*(\[[^\]]*\]|"(?:[^"\\]|\\.)*")', top):
        try:
            found.setdefault(name, json.loads(value, strict=False))
        except ValueError:
            pass
    return _facts(found)


FAILED = (Refused, OSError, ValueError, EOFError, zlib.error, zipfile.BadZipFile, KeyError, struct.error, csv.Error)


# --- the published files --------------------------------------------------------------------------------------------

def read_published(name: str, folder: str = DATA) -> list[dict]:
    with gzip.open(os.path.join(folder, name), "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_published(name: str, rows: list[dict], folder: str = DATA) -> None:
    text = io.StringIO(newline="")
    out = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    out.writeheader()
    out.writerows(sorted(rows, key=lambda r: (r["hospital"], r.get("cpt_code", ""))))
    with open(os.path.join(folder, name), "wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as packed:
        packed.write(text.getvalue().encode())


def doubtful_cash(lists: list[dict]) -> tuple[dict[str, float], set[tuple[str, str]]]:
    """(the least each code's cash price can be, {(hospital, code)} whose cash price is one flat figure posted for unrelated services).
    Either is a part price, a fee or a placeholder. We tell people to ask for the cash price, so a doubtful one is left out."""
    by_code, by_price, counts = defaultdict(list), defaultdict(list), Counter()
    for r in lists:
        if r["cash"]:
            by_code[r["cpt_code"]].append(float(r["cash"]))
            by_price[r["hospital"], r["cash"]].append(r)
            counts[r["hospital"]] += 1
    least = {code: statistics.median(prices) / 20 for code, prices in by_code.items() if len(prices) >= 50}  # the middle hardly moves, so daily runs agree
    flat = set()
    for (hospital, _), rows in by_price.items():
        gross = [float(r["gross"]) for r in rows]
        if len(rows) >= max(10, counts[hospital] / 10) and len({GROUP_OF[r["cpt_code"]] for r in rows}) >= 5 and max(gross) > 3 * min(gross):
            flat |= {(hospital, r["cpt_code"]) for r in rows}
    return least, flat


def drop_doubtful_cash(lists: list[dict], graded: list[dict]) -> int:
    """Blank those cash prices in both files, and say how many."""
    least, flat = doubtful_cash(lists)
    dropped = 0
    for rows, column in ((lists, "cash"), (graded, "cash_price")):
        for r in rows:
            if r[column] and ((r["hospital"], r["cpt_code"]) in flat or float(r[column]) < least.get(r["cpt_code"], 0)):
                r[column] = ""
                dropped += 1
    return dropped


def publish(new: dict[str, dict], folder: str = DATA) -> None:
    """Put {hospital: {"url", "updated", "prices"}} in place of whatever those hospitals had."""
    lists, files, graded = (read_published(n, folder) for n in ("price_lists.csv.gz", "price_list_files.csv.gz", "hospital_prices.csv.gz"))
    basket, described = {r["cpt_code"] for r in graded}, {(r["hospital"], r["cpt_code"]): r["description"] for r in graded}
    counted = {r["hospital"] for r in graded}  # already part of a grade: a newer file must not drop it
    lists, files, graded = ([r for r in rows if r["hospital"] not in new] for rows in (lists, files, graded))
    short = lambda v: "" if v is None else str(int(v)) if v == int(v) else str(round(v, 2))
    for hospital, item in new.items():
        source = {"source_url": item["url"], "updated_on": item["updated"]}
        files.append({"hospital": hospital, **source})
        lists += [{"hospital": hospital, "cpt_code": c, **{k: short(p[k]) for k in ("gross", "gross_high", "cash", "insurer_low", "insurer_high")}}
                  for c, p in item["prices"].items()]
        single = {c: p for c, p in item["prices"].items() if c in basket and p["gross_high"] is None}
        if len(single) >= GRADED_MIN or hospital in counted:
            graded += [{"hospital": hospital, "cpt_code": c, "description": described.get((hospital, c), ""), "gross_charge": short(p["gross"]), "cash_price": short(p["cash"]),
                        "min_negotiated_rate": short(p["insurer_low"]), "max_negotiated_rate": short(p["insurer_high"]), **source} for c, p in single.items()]
    print(drop_doubtful_cash(lists, graded), "doubtful cash prices left out")
    for name, rows in (("price_lists.csv.gz", lists), ("price_list_files.csv.gz", files), ("hospital_prices.csv.gz", graded)):
        write_published(name, rows, folder)


def bump(root: str = ROOT) -> None:
    """New names for the versions production compares, so it loads the new files once."""
    today = date.today().isoformat()
    mark = f"{today.replace('-', '_')}_{datetime.now():%H%M}"
    for name, pattern, value in (("price_list.py", r'^SOURCE = ".*?"', f'SOURCE = "hospital_price_lists_{mark}"'),
                                 ("price_list.py", r'^READ_THROUGH = ".*?"', f'READ_THROUGH = "{today}"'),
                                 ("published_data.py", r'^PRICES_SOURCE = ".*', f'PRICES_SOURCE = "published_hospital_prices_{mark}"'),
                                 ("config.py", r'^HOSPITAL_DATA_UPDATED = ".*?"', f'HOSPITAL_DATA_UPDATED = "{today}"')):
        path = os.path.join(root, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        with open(path, "w", encoding="utf-8") as f:
            f.write(re.sub(pattern, value, text, count=1, flags=re.M))


# --- the steps ------------------------------------------------------------------------------------------------------

def _load(path: str, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _save(path: str, value) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".new", "w", encoding="utf-8") as f:
        json.dump(value, f, indent=1)
    os.replace(path + ".new", path)


def pick(hospitals: dict[str, dict], have: dict[str, str], tried: dict[str, dict], args) -> list[str]:
    if args.only:
        return [h for h in args.only.split(",") if h in hospitals]
    recent = (date.today() - timedelta(days=60)).isoformat()
    free = [h for h in hospitals if tried.get(h, {}).get("date", "") < recent]
    if args.oldest:
        return sorted((h for h in free if h in have), key=lambda h: have[h])[:args.oldest]
    return sorted((h for h in free if h not in have), key=lambda h: -float(hospitals[h]["beds"] or 0))[:args.missing]


def find(names: list[str], hospitals: dict[str, dict], links: dict[str, list[str]]) -> dict[str, list[str]]:
    """{hospital: files that name it at its address}. A hospital's own file, where its address comes first, beats a shared one."""
    def one(name):
        hospital, own, shared = hospitals[name], [], []
        listed = listed_files(hospital["website"]) if hospital.get("website") else []
        alike = [u for location, u in listed if same_name(hospital["name"], location)]
        for url in list(dict.fromkeys(links.get(name, []) + (alike or [u for _, u in listed][:40]))):
            try:
                facts = first_facts(url)
            except FAILED as error:
                print("skipped", name, url, type(error).__name__, str(error)[:100])
                continue
            if facts["updated"] >= OLDEST and belongs(hospital, facts):
                (own if facts["addresses"] and same_address(hospital, facts["addresses"][0]) else shared).append(url)
        return name, own or shared
    with ThreadPoolExecutor(8) as pool:
        return dict(pool.map(one, names))


def parse(urls: list[str], folder: str, limit: dict[str, dict]) -> dict[str, dict]:
    """{file: its date and prices, or why it could not be read}; each raw file is deleted once read."""
    os.makedirs(folder, exist_ok=True)

    def one(url):
        kept = os.path.join(folder, hashlib.sha256(url.encode()).hexdigest()[:20])
        if not os.path.exists(kept + ".json"):
            try:
                download(url, kept)
                reader = read_file(kept)
                result = {"updated": next(reader)["updated"], "prices": prices(reader, limit)}
            except FAILED as error:
                return url, {"error": f"{type(error).__name__} {error}"[:120]}
            _save(kept + ".json", result)
            os.remove(kept)
        return url, _load(kept + ".json", {})
    with ThreadPoolExecutor(3) as pool:
        return dict(pool.map(one, urls))


def wrong_date(updated: str, ours: str, today: str) -> str:
    """Why a file's date keeps it out, or "". Prices dated in the future aren't what the hospital charges yet."""
    if updated > today:
        return f"dated {updated}, which hasn't come yet"
    return "no newer than what we have" if updated <= ours else ""


def main() -> None:
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("step", choices=["find", "parse", "check", "write", "bump"])
    args.add_argument("--missing", type=int, default=20)
    args.add_argument("--oldest", type=int)
    args.add_argument("--only", help="hospital page addresses, separated by commas")
    args.add_argument("--folder", default=FOLDER)
    args = args.parse_args()
    if args.step == "bump":
        return bump()
    work = os.path.join(args.folder, "work")
    state_path, found_path, accepted_path = (os.path.join(*p) for p in ((args.folder, "state.json"), (work, "found.json"), (work, "accepted.json")))
    state = {"tried": {}, "refused": {}, "links": {}, **_load(state_path, {})}
    refused.update(state["refused"])
    with open(os.path.join(args.folder, "hospitals.csv"), newline="", encoding="utf-8") as f:
        hospitals = {r["hospital"]: r for r in csv.DictReader(f)}
    have = {r["hospital"]: r["updated_on"] for r in read_published("price_list_files.csv.gz")}
    today = date.today().isoformat()

    if args.step == "find":
        names = pick(hospitals, have, state["tried"], args)
        found = find(names, hospitals, state["links"])
        _save(found_path, found)
        for name in names:
            print(name, " ".join(found[name]) or "no file that names it at its address")
            if not found[name]:
                state["tried"][name] = {"date": today, "result": "no matching file found"}
    elif args.step in ("parse", "check"):
        found = {n: urls for n, urls in _load(found_path, {}).items() if urls}
        limit = limits(read_published("price_lists.csv.gz"))
        files = parse(sorted({u[0] for u in found.values() if len(u) == 1}), os.path.join(work, "parsed"), limit)
        accepted = {}
        for name, urls in found.items():
            file = files.get(urls[0], {"error": "more than one file names it: " + " ".join(urls)})
            reason = file.get("error") or wrong_date(file["updated"], have.get(name, ""), today) or why_not(file["prices"], limit)
            if args.step == "parse":
                print(name, file.get("error") or f"{len(file['prices'])} services")
                continue
            state["tried"][name] = {"date": today, "result": f"held back: {reason}" if reason else "accepted"}
            print(name, "HELD BACK: " + reason if reason else f"accepted, {len(file['prices'])} services, {file['updated']}, {urls[0]}")
            if not reason:
                accepted[name] = {"url": urls[0], **file}
                for code in [c for c in ("99284", "85025", "70450", "71046", "80053") if c in file["prices"]][:3]:
                    print("   look up by hand:", code, {k: v for k, v in file["prices"][code].items() if v is not None})
        if args.step == "check":
            _save(accepted_path, accepted)
    else:
        accepted = _load(accepted_path, {})
        if accepted:
            publish(accepted)
        for name in accepted:
            state["links"].pop(name, None)
            state["tried"][name] = {"date": today, "result": "written"}
        print(len(accepted), "hospitals written")
    state["refused"] = refused
    _save(state_path, state)


if __name__ == "__main__":
    main()
