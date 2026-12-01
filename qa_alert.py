#!/usr/bin/env python3
"""알림방(카톡·텔레그램) 섹션 검증: 로컬 서버 + Playwright."""
from __future__ import annotations

import functools
import http.server
import json
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
QA = ROOT / "qa"
QA.mkdir(exist_ok=True)
PORT = 8907
BASE = f"http://127.0.0.1:{PORT}/"
KAKAO = "https://open.kakao.com/o/gx45RtZi"
TG = "https://t.me/sellerboxkr"


class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> int:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    httpd = S(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    out = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for label, w, h in (("desktop", 1440, 900), ("mobile", 390, 844)):
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(BASE, wait_until="load")
            page.wait_for_timeout(900)

            section = page.locator("#alerts")
            btns = page.locator("#alerts a.alert-btn")
            info = {
                "section_visible": section.is_visible(),
                "btn_count": btns.count(),
                "hrefs": [btns.nth(i).get_attribute("href") for i in range(btns.count())],
                "labels": [btns.nth(i).inner_text().replace("\n", " / ") for i in range(btns.count())],
                "footer_hrefs": page.eval_on_selector_all(
                    "footer .foot-links a", "els => els.map(e => [e.textContent.trim(), e.href])"
                ),
                "hscroll": page.evaluate("document.documentElement.scrollWidth - window.innerWidth"),
                "fonts_loaded": page.evaluate("document.fonts.status"),
                "errors": errors,
            }
            section.scroll_into_view_if_needed()
            page.wait_for_timeout(300)
            section.screenshot(path=str(QA / f"alert_{label}.png"))
            page.goto(BASE + "guide.html", wait_until="load")
            page.wait_for_timeout(600)
            info["guide_alerts"] = page.eval_on_selector_all(
                ".alerts a.alert-a", "els => els.map(e => e.href)"
            )
            info["guide_toc"] = page.eval_on_selector_all(".toc a", "els => els.map(e => e.textContent.trim() + ' -> ' + e.getAttribute('href'))")
            info["guide_h2"] = page.eval_on_selector_all(".body h2", "els => els.map(e => e.id + ': ' + e.textContent.trim())")
            page.locator(".alerts").screenshot(path=str(QA / f"guide_alert_{label}.png"))
            out[label] = info
            ctx.close()
        browser.close()
    httpd.shutdown()
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
