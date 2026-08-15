from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup

USER_AGENT = "URLInfoBot/0.1"

OG_PROPERTIES = [
    "og:title",
    "og:description",
    "og:image",
    "og:url",
    "og:type",
    "og:site_name",
]


def validate_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Provide a valid http/https URL, e.g. https://example.com")
    return url


def fetch_html(url: str) -> str:
    response = httpx.get(
        url,
        headers={"User-Agent": USER_AGENT},
        follow_redirects=True,
        timeout=15.0,
    )
    response.raise_for_status()
    if "text/html" not in response.headers.get("content-type", ""):
        raise ValueError("That URL did not return HTML.")
    return response.text


def _attr(soup, tag: str, attrs: dict) -> str | None:
    el = soup.find(tag, attrs=attrs)
    if el and el.get("content"):
        return el["content"].strip()
    return None


def extract_og(soup) -> dict:
    result = {}
    for prop in OG_PROPERTIES:
        value = _attr(soup, "meta", {"property": prop}) or _attr(soup, "meta", {"name": prop})
        if value:
            result[prop] = value
    return result


def extract_favicon(soup, base_url: str) -> str | None:
    for el in soup.find_all("link", rel=lambda v: v and "icon" in v.lower()):
        href = el.get("href")
        if href:
            return urljoin(base_url, href)
    return urljoin(base_url, "/favicon.ico")


def extract_canonical(soup, base_url: str) -> str | None:
    el = soup.find("link", rel=lambda v: v and "canonical" in v.lower())
    if el and el.get("href"):
        return urljoin(base_url, el["href"])
    return None


def extract_author(soup) -> str | None:
    return _attr(soup, "meta", {"name": "author"}) or _attr(soup, "meta", {"property": "article:author"})


def get_url_info(url: str) -> dict:
    validate_url(url)
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")
    base = urlparse(url)
    base_url = f"{base.scheme}://{base.netloc}"
    return {
        "url": url,
        "title": soup.title.get_text(strip=True) if soup.title else "",
        "meta_description": _attr(soup, "meta", {"name": "description"}) or "",
        "meta_keywords": _attr(soup, "meta", {"name": "keywords"}) or "",
        "author": extract_author(soup) or "",
        "favicon": extract_favicon(soup, base_url),
        "canonical": extract_canonical(soup, base_url),
        "lang": soup.html.get("lang") if soup.html else "",
        "og": extract_og(soup),
        "word_count": len(html.split()),
    }
