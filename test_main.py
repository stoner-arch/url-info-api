from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

from info import extract_canonical, extract_favicon, extract_og, get_url_info
from main import app

client = TestClient(app)

HEADERS = {"X-API-Key": "demo-free"}

SAMPLE_HTML = """
<html lang="en">
  <head>
    <title>Acme Inc - Widgets & Gizmos</title>
    <meta name="description" content="The best widgets in town.">
    <meta name="keywords" content="widgets, gizmos">
    <meta name="author" content="Jane Doe">
    <meta property="og:title" content="Acme Inc">
    <meta property="og:description" content="Widgets & Gizmos">
    <meta property="og:image" content="https://acme.com/logo.png">
    <link rel="icon" href="/favicon.ico">
    <link rel="canonical" href="https://acme.com/home">
  </head>
  <body>
    <p>Hello world from Acme.</p>
  </body>
</html>
"""


def test_validate_url():
    from info import validate_url

    assert validate_url("https://example.com") == "https://example.com"
    try:
        validate_url("example.com")
    except ValueError:
        pass
    else:
        raise AssertionError("missing scheme should raise")


def test_extract_og():
    soup = BeautifulSoup(SAMPLE_HTML, "html.parser")
    og = extract_og(soup)
    assert og["og:title"] == "Acme Inc"
    assert og["og:image"] == "https://acme.com/logo.png"
    assert "og:url" not in og


def test_extract_favicon():
    soup = BeautifulSoup(SAMPLE_HTML, "html.parser")
    assert extract_favicon(soup, "https://acme.com") == "https://acme.com/favicon.ico"


def test_extract_canonical():
    soup = BeautifulSoup(SAMPLE_HTML, "html.parser")
    assert extract_canonical(soup, "https://acme.com") == "https://acme.com/home"


def test_get_url_info(monkeypatch):
    from info import fetch_html

    monkeypatch.setattr("info.fetch_html", lambda url: SAMPLE_HTML)
    data = get_url_info("https://acme.com")
    assert data["title"] == "Acme Inc - Widgets & Gizmos"
    assert data["meta_description"] == "The best widgets in town."
    assert data["author"] == "Jane Doe"
    assert data["lang"] == "en"
    assert data["favicon"] == "https://acme.com/favicon.ico"
    assert data["canonical"] == "https://acme.com/home"
    assert data["og"]["og:title"] == "Acme Inc"


def test_info_endpoint(monkeypatch):
    monkeypatch.setattr("info.fetch_html", lambda url: SAMPLE_HTML)
    response = client.get("/api/info", params={"url": "https://acme.com"}, headers=HEADERS)
    assert response.status_code == 200
    assert response.json()["title"] == "Acme Inc - Widgets & Gizmos"


def test_info_requires_key():
    response = client.get("/api/info", params={"url": "https://acme.com"})
    assert response.status_code == 401


def test_info_rejects_bad_url(monkeypatch):
    response = client.get("/api/info", params={"url": "not-a-url"}, headers=HEADERS)
    assert response.status_code == 400


def test_quota_endpoint():
    response = client.get("/api/quota", headers=HEADERS)
    assert response.status_code == 200
    assert response.json()["tier"] == "free"
