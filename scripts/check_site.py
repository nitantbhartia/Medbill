"""Load the pages that matter on a running copy of the site and say what is broken.

    python scripts/check_site.py                          the live site
    python scripts/check_site.py http://localhost:8000    a local copy
    python scripts/check_site.py --sample 40              more pages from each sitemap

Read only: it never fills in a form, buys, mails or signs in. Exits 1 when something is wrong."""

import argparse
import random
import re
import time
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

LIVE = "https://billkarma.app"
CORE_PAGES = ("/", "/scan", "/paste-bill", "/price-game/", "/research/2026-cash-price-report/", "/city-prices/", "/free-care/", "/example-report", "/research/hospital-price-file-tracker/", "/guides/", "/hospitals/", "/tools/", "/calculator", "/appeals/", "/privacy/", "/terms/")
SLOW_BYTES = 3_000_000
TIMEOUT_SECONDS = 30
WORKERS = 6


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(url: str, follow: bool = True) -> tuple[int, str]:
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    request = urllib.request.Request(url, headers={"User-Agent": "site-check"})
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            return response.status, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, ""
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"could not load {url}: {error}", file=sys.stderr)
        return 0, ""


def page_problems(status: int, html: str) -> list[str]:
    if status != 200:
        return [f"answered {status}"]
    problems = []
    if not re.search(r"<title>\s*[^<\s]", html):
        problems.append("no title")
    if not re.search(r"<h1[\s>]", html):
        problems.append("no main heading")
    if re.search(r"<meta[^>]+name=[\"']robots[\"'][^>]+noindex", html):
        problems.append("hidden from Google (noindex)")
    if re.search(r"\{\{|\{%|Traceback \(most recent", html):
        problems.append("template code or an error is showing")
    if len(html) > SLOW_BYTES:
        problems.append("very large page")
    return problems


def sitemap_urls(base: str, path: str) -> list[str]:
    for wait in (0, 20):  # the first build of a big sitemap after a deploy can time out
        time.sleep(wait)
        status, xml = fetch(base + path)
        if status == 200:
            break
    else:
        return []
    return [url.replace(LIVE, base) for url in re.findall(r"<loc>([^<]+)</loc>", xml)]


def check(base: str, sample: int) -> list[str]:
    failures = []
    pages = {base + path: True for path in CORE_PAGES}
    sitemaps = sitemap_urls(base, "/sitemap.xml")
    if not sitemaps:
        failures.append("/sitemap.xml: missing or empty")
    for sitemap in sitemaps:
        urls = sitemap_urls(base, sitemap.removeprefix(base))
        print(f"{sitemap.removeprefix(base)}: {len(urls)} pages")
        if not urls:
            failures.append(f"{sitemap.removeprefix(base)}: missing or empty")
        # A page in a sitemap must answer by itself, without a redirect.
        pages.update({url: False for url in random.sample(urls, min(sample, len(urls))) if url not in pages})
    with ThreadPoolExecutor(WORKERS) as pool:
        results = pool.map(lambda item: (item[0], page_problems(*fetch(*item))), pages.items())
        failures += [f"{url.removeprefix(base)}: {', '.join(problems)}" for url, problems in results if problems]
    print(f"{len(pages)} pages checked")
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("base", nargs="?", default=LIVE)
    parser.add_argument("--sample", type=int, default=12, help="pages to try from each sitemap")
    args = parser.parse_args()
    failures = check(args.base.rstrip("/"), args.sample)
    if failures:
        sys.exit("PROBLEMS\n" + "\n".join(failures))
    print("All good.")


if __name__ == "__main__":
    main()
