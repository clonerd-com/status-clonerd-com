from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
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
    assert 'id="stream-mode-badge"' in index_html
    assert "https://app.clonerd.com" in index_html


def test_html_script_contains_deep_link_handler():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    assert "function handleAppDeepLink" in index_html
    assert "handleAppDeepLink();" in index_html
    assert "app.clonerd.com/${window.location.search}" in index_html


def test_sse_stream_error_guard():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    # Ensure sse.close() is called in sse.onerror alongside bounded recovery
    assert "sse.onerror" in index_html
    assert "sse.close()" in index_html
    assert "cleanupLiveStream" in index_html


def test_sse_stream_content_type_preflight():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

    # Static fallback returns text/html; EventSource must not open against it.
    assert "async function streamSupportsEventSource" in index_html
    assert "text/event-stream" in index_html
    assert "X-Stream-Probe" in index_html
    assert "'polling-only'" in index_html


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

    target_app_url = f"https://app.clonerd.com/?{parsed.query}"
    assert target_app_url.startswith("https://app.clonerd.com/?v=1&theme=dark")
    assert "item=6be54c67-f568-41a3-a309-9896f2e23a78" in target_app_url


def _start_status_test_server(sse_script: list[str]):
    """Serve REPO_ROOT static files plus a scripted /status/stream SSE endpoint."""
    lock = threading.Lock()
    state: dict[str, Any] = {
        "stream_requests": 0,
        "stream_probes": 0,
        "status_requests": 0,
        "open_streams": [],
        "sse_script": list(sse_script),
    }

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            return

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path == "/status/stream":
                if self.headers.get("X-Stream-Probe") == "1":
                    with lock:
                        state["stream_probes"] += 1
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                with lock:
                    idx = state["stream_requests"]
                    state["stream_requests"] += 1
                    script = state["sse_script"]
                    action = script[idx] if idx < len(script) else "fail"

                if action == "fail":
                    body = b"stream temporarily unavailable\n"
                    self.send_response(503)
                    self.send_header("Content-Type", "text/plain")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return

                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                status_payload = json.loads((REPO_ROOT / "status.json").read_text(encoding="utf-8"))
                msg = f"data: {json.dumps({'event': 'initial_status', 'data': status_payload})}\n\n".encode("utf-8")
                self.wfile.write(msg)
                self.wfile.flush()

                stop_evt = threading.Event()
                with lock:
                    state["open_streams"].append(stop_evt)
                try:
                    # Keep stream open until client closes or server stops
                    while not stop_evt.is_set():
                        stop_evt.wait(0.1)
                except OSError:
                    pass
                return

            if parsed.path in ("/", "/index.html"):
                target = REPO_ROOT / "index.html"
                ctype = "text/html; charset=utf-8"
            elif parsed.path in ("/status.json", "/public/status.json"):
                with lock:
                    state["status_requests"] += 1
                target = REPO_ROOT / "status.json"
                ctype = "application/json; charset=utf-8"
            elif parsed.path == "/public/incidents.json":
                rel = REPO_ROOT / "public" / "incidents.json"
                if not rel.exists():
                    self.send_response(404)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                target = rel
                ctype = "application/json; charset=utf-8"
            else:
                self.send_response(404)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return

            body = target.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                # Probe requests abort after reading response headers.
                pass

    class QuietThreadingHTTPServer(ThreadingHTTPServer):
        def handle_error(self, request: Any, client_address: Any) -> None:
            if isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError)):
                return
            super().handle_error(request, client_address)

    server = QuietThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def stop_server() -> None:
        with lock:
            for evt in state["open_streams"]:
                evt.set()
        server.shutdown()
        server.server_close()

    return server, state, lock, stop_server


def _run_real_browser_suite() -> None:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        launch_kwargs: dict[str, Any] = {"headless": True}
        if Path("/usr/bin/google-chrome").exists() and os.environ.get("PLAYWRIGHT_USE_BUNDLED") != "1":
            launch_kwargs["executable_path"] = "/usr/bin/google-chrome"
        try:
            browser = p.chromium.launch(**launch_kwargs)
        except Exception:
            browser = p.chromium.launch(headless=True)

        try:
            # 1. Real SSE transient failure -> bounded backoff recovery -> clean pagehide teardown
            server, state, lock, stop_server = _start_status_test_server(["fail", "open"])
            base_url = f"http://127.0.0.1:{server.server_port}"
            try:
                ctx = browser.new_context()
                page = ctx.new_page()
                page.add_init_script(
                    "window.__STATUS_SSE_CONFIG = { retryDelaysMs: [30, 60], maxRetries: 3 };"
                )
                page.goto(f"{base_url}/", wait_until="domcontentloaded")
                page.wait_for_function(
                    "() => window.__statusLiveStream && window.__statusLiveStream.getState().state === 'connected'",
                    timeout=5000,
                )
                stream_state = page.evaluate("() => window.__statusLiveStream.getState()")
                badge = page.locator("#stream-mode-badge")
                assert stream_state["state"] == "connected"
                assert stream_state["failureCount"] == 0
                assert stream_state["hasActiveStream"] is True
                assert stream_state["hasPendingReconnect"] is False
                assert stream_state["pollingIntervalMs"] == 15000
                assert badge.get_attribute("data-sse-state") == "connected"
                assert "SSE" in (badge.text_content() or "")
                with lock:
                    assert state["stream_requests"] == 2
                    assert state["status_requests"] >= 1

                # Verify real cleanup on pagehide stops SSE and leaves zero pending timers
                page.evaluate("() => window.dispatchEvent(new Event('pagehide'))")
                closed_state = page.evaluate("() => window.__statusLiveStream.getState()")
                assert closed_state["state"] == "closed"
                assert closed_state["hasActiveStream"] is False
                assert closed_state["hasPendingReconnect"] is False
                time.sleep(0.15)
                with lock:
                    assert state["stream_requests"] == 2
                ctx.close()
            finally:
                stop_server()

            # 2. Persistent SSE failure -> bounded retries only (no storm) -> intentional polling-only + 15s polling intact
            server2, state2, lock2, stop_server2 = _start_status_test_server(["fail", "fail", "fail"])
            base_url2 = f"http://127.0.0.1:{server2.server_port}"
            try:
                ctx2 = browser.new_context()
                page2 = ctx2.new_page()
                page2.add_init_script(
                    "window.__STATUS_SSE_CONFIG = { retryDelaysMs: [20, 30], maxRetries: 2 };"
                )
                page2.goto(f"{base_url2}/", wait_until="domcontentloaded")
                page2.wait_for_function(
                    "() => window.__statusLiveStream && window.__statusLiveStream.getState().state === 'polling-only'",
                    timeout=5000,
                )
                time.sleep(0.15)
                polling_state = page2.evaluate("() => window.__statusLiveStream.getState()")
                badge2 = page2.locator("#stream-mode-badge")
                assert polling_state["state"] == "polling-only"
                assert polling_state["failureCount"] == 2
                assert polling_state["hasActiveStream"] is False
                assert polling_state["hasPendingReconnect"] is False
                assert polling_state["pollingIntervalMs"] == 15000
                assert badge2.get_attribute("data-sse-state") == "polling-only"
                assert "15s" in (badge2.text_content() or "")
                with lock2:
                    # 1 initial connection + 2 bounded retries, zero retry storm
                    assert state2["stream_requests"] == 3
                    assert state2["status_requests"] >= 1
                ctx2.close()
            finally:
                stop_server2()

            # 3. Static text/html fallback (Caddy try_files) -> no EventSource at all, no MIME console error
            server_fallback, state_fallback, lock_fallback, stop_server_fallback = _start_status_test_server(["open"])
            base_url_fallback = f"http://127.0.0.1:{server_fallback.server_port}"
            try:
                ctx_fallback = browser.new_context()
                page_fallback = ctx_fallback.new_page()
                console_errors: list[str] = []
                page_fallback.on(
                    "console",
                    lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
                )
                page_fallback.add_init_script(
                    "window.__STATUS_SSE_CONFIG = { retryDelaysMs: [20], maxRetries: 1, streamUrl: '/index.html' };"
                )
                page_fallback.goto(f"{base_url_fallback}/", wait_until="domcontentloaded")
                page_fallback.wait_for_function(
                    "() => window.__statusLiveStream && window.__statusLiveStream.getState().state === 'polling-only'",
                    timeout=5000,
                )
                fallback_state = page_fallback.evaluate("() => window.__statusLiveStream.getState()")
                assert fallback_state["state"] == "polling-only"
                assert fallback_state["hasActiveStream"] is False
                assert fallback_state["hasPendingReconnect"] is False
                assert not [err for err in console_errors if "MIME type" in err or "EventSource" in err]
                with lock_fallback:
                    assert state_fallback["stream_requests"] == 0
                    assert state_fallback["status_requests"] >= 1
                ctx_fallback.close()
            finally:
                stop_server_fallback()

            # 4. Real deep-link handler execution in Chromium across views, missing/encoded IDs, XSS, and telemetry ownership
            server3, _state3, _lock3, stop_server3 = _start_status_test_server(["open"])
            base_url3 = f"http://127.0.0.1:{server3.server_port}"
            try:
                ctx3 = browser.new_context()
                page3 = ctx3.new_page()

                # 3a. No deep-link params -> card stays hidden
                page3.goto(f"{base_url3}/?foo=bar", wait_until="domcontentloaded")
                assert page3.locator("#app-deeplink-box").evaluate("el => getComputedStyle(el).display") == "none"

                # 3b. Host deep-link with long UUID and full query preservation
                full_query = (
                    "?v=1&theme=dark&view=hosts&tab=detail"
                    "&item=6be54c67-f568-41a3-a309-9896f2e23a78"
                    "&trace=8e7638cbbe594dc9bdf9aa36699640e5&surface=work"
                )
                page3.goto(f"{base_url3}/{full_query}", wait_until="domcontentloaded")
                assert page3.locator("#app-deeplink-box").evaluate("el => getComputedStyle(el).display") == "flex"
                assert "Węzeł Host / Maszyna" in (page3.locator("#deeplink-view-type").text_content() or "")
                assert page3.locator("#deeplink-title").text_content() == "Inspekcja Węzła: 6be54c67...3a78"
                assert page3.locator("#meta-view").text_content() == "hosts"
                assert page3.locator("#meta-item").text_content() == "6be54c67-f568-41a3-a309-9896f2e23a78"
                assert page3.locator("#meta-tab").text_content() == "detail"
                assert page3.locator("#btn-open-app").get_attribute("href") == f"https://app.clonerd.com/{full_query}"
                # Telemetry ownership: routing card never proves selected host health
                desc_text = page3.locator("#deeplink-desc").text_content() or ""
                tag_text = page3.locator("#deeplink-source-tag").text_content() or ""
                assert "nie potwierdza stanu zdrowia" in desc_text
                assert "brak oceny stanu hosta" in tag_text

                # 3c. Account deep-link without item ID
                page3.goto(f"{base_url3}/?view=accounts", wait_until="domcontentloaded")
                assert "Konto / Użytkownik" in (page3.locator("#deeplink-view-type").text_content() or "")
                assert page3.locator("#deeplink-title").text_content() == "Nawigacja Aplikacji: Konto / Użytkownik"
                assert page3.locator("#meta-view").text_content() == "accounts"
                assert page3.locator("#meta-item").text_content() == "brak"
                assert page3.locator("#meta-tab").text_content() == "ogólny"
                assert "nie potwierdza stanu zdrowia" in (page3.locator("#deeplink-desc").text_content() or "")

                # 3d. Overview deep-link with surface fallback
                page3.goto(f"{base_url3}/?view=overview&surface=ops", wait_until="domcontentloaded")
                assert "Przegląd Systemu" in (page3.locator("#deeplink-view-type").text_content() or "")
                assert page3.locator("#meta-tab").text_content() == "surface=ops"

                # 3e. Encoded ID + XSS payload -> decoded as safe text, query preserved verbatim, script unexecuted
                xss_raw = "?view=hosts&item=host%20alpha%2Fnode%3F%3Cimg%20src%3Dx%20onerror%3Dwindow.__xss%3D1%3E&tab=sec%26audit"
                page3.goto(f"{base_url3}/{xss_raw}", wait_until="domcontentloaded")
                decoded_item = "host alpha/node?<img src=x onerror=window.__xss=1>"
                assert page3.locator("#meta-item").text_content() == decoded_item
                assert page3.locator("#meta-tab").text_content() == "sec&audit"
                assert page3.locator("#meta-item img").count() == 0
                assert page3.locator("#deeplink-desc img").count() == 0
                assert page3.evaluate("() => window.__xss === undefined") is True
                assert page3.locator("#btn-open-app").get_attribute("href") == f"https://app.clonerd.com/{xss_raw}"
                ctx3.close()
            finally:
                stop_server3()
        finally:
            browser.close()


def _find_playwright_python() -> str | None:
    for candidate in ("/usr/bin/python3", shutil.which("python3")):
        if not candidate or not Path(candidate).exists():
            continue
        probe = subprocess.run(
            [candidate, "-c", "import playwright.sync_api"],
            capture_output=True,
            text=True,
        )
        if probe.returncode == 0:
            return candidate
    return None


def test_real_browser_sse_recovery_and_deeplinks():
    try:
        import playwright.sync_api  # noqa: F401
    except ImportError:
        py = _find_playwright_python()
        assert py is not None, "Playwright is required to run real browser SSE and deep-link tests"
        proc = subprocess.run([py, __file__, "--run-browser-suite"], capture_output=True, text=True)
        assert proc.returncode == 0, f"Browser suite failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    else:
        _run_real_browser_suite()


if __name__ == "__main__":
    if "--run-browser-suite" in sys.argv:
        _run_real_browser_suite()
