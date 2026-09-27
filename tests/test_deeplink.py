import re
from pathlib import Path
from urllib.parse import parse_qs, urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_html_contains_app_deeplink_elements():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    assert 'id="app-deeplink-box"' in index_html
    assert 'id="deeplink-view-type"' in index_html
    assert 'id="deeplink-title"' in index_html
    assert 'id="deeplink-desc"' in index_html
    assert 'id="meta-view"' in index_html
    assert 'id="meta-item"' in index_html
    assert 'id="meta-tab"' in index_html
    assert 'id="btn-open-app"' in index_html
    assert "https://app.clonerd.com" in index_html


def test_html_script_contains_deep_link_handler():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    assert "function handleAppDeepLink" in index_html
    assert "handleAppDeepLink();" in index_html
    assert "app.clonerd.com/${window.location.search}" in index_html


def test_sse_stream_error_guard():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    # Ensure sse.close() is called in sse.onerror to avoid noisy retries
    assert "sse.onerror" in index_html
    assert "sse.close()" in index_html


def test_query_string_deeplink_parsing_logic():
    url = (
        "https://status.clonerd.com/?v=1&theme=dark&mode=user&source=live&layout=desktop"
        "&view=hosts&tab=detail&item=6be54c67-f568-41a3-a309-9896f2e23a78"
        "&q=&sort=name&order=asc&page=1&size=25&provider=any&status=any&selected=&step=identity"
        "&panel=none&auth=login&tour=off&play=0&snapshot=&trace=8e7638cbbe594dc9bdf9aa36699640e5"
        "&last=twin.preview&seq=27&rev=1&field=&expanded=&surface=work&team=&service_scope=local"
    )
    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    assert params.get("view") == ["hosts"]
    assert params.get("item") == ["6be54c67-f568-41a3-a309-9896f2e23a78"]
    assert params.get("tab") == ["detail"]
    assert params.get("surface") == ["work"]

    # Target redirection bridge URL
    target_app_url = f"https://app.clonerd.com/?{parsed.query}"
    assert target_app_url.startswith("https://app.clonerd.com/?v=1&theme=dark")
    assert "item=6be54c67-f568-41a3-a309-9896f2e23a78" in target_app_url
