#!/usr/bin/env python3
"""셀러 쇼룸(showroom) 화면 검증 — 로컬 서버로 띄워 데스크톱/모바일 스크린샷.

사용: python3 qa_showroom.py [base_url]
  base_url 생략 시 로컬(http://127.0.0.1:<port>/showroom/)을 띄워 캡처.
"""
from __future__ import annotations

import functools
import http.server
import socketserver
import sys
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
QA = ROOT / "qa"
QA.mkdir(exist_ok=True)


class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def serve() -> tuple[int, socketserver.ThreadingTCPServer]:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    httpd = S(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    time.sleep(0.4)
    return httpd.server_address[1], httpd


def run(base: str) -> int:
    url = base.rstrip("/") + "/"
    errors: list[str] = []
    with sync_playwright() as p:
        b = p.chromium.launch()

        # 데스크톱
        ctx = b.new_context(viewport={"width": 1440, "height": 960}, device_scale_factor=1, locale="ko-KR")
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.goto(url, wait_until="load")
        page.wait_for_timeout(900)

        page.screenshot(path=str(QA / "showroom_desktop_top.png"))
        page.screenshot(path=str(QA / "showroom_desktop_full.png"), full_page=True)

        # 쇼룸 상세 모달
        page.click('article.room[data-room="noely"]')
        page.wait_for_timeout(600)
        page.screenshot(path=str(QA / "showroom_desktop_modal.png"))
        modal_title = page.inner_text("#dRoomTitle")
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)

        # 모바일
        ctx2 = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                             locale="ko-KR", is_mobile=True, has_touch=True)
        m = ctx2.new_page()
        m.on("pageerror", lambda e: errors.append(f"mobile pageerror: {e}"))
        m.goto(url, wait_until="load")
        m.wait_for_timeout(900)
        m.screenshot(path=str(QA / "showroom_mobile_top.png"))
        m.screenshot(path=str(QA / "showroom_mobile_full.png"), full_page=True)
        m.click('article.room[data-room="eastcream"]')
        m.wait_for_timeout(600)
        m.screenshot(path=str(QA / "showroom_mobile_modal.png"))

        # 이미지 로드 확인
        broken = m.evaluate(
            "Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.currentSrc || i.src)"
        )
        b.close()

    print(f"url: {url}")
    print(f"modal title: {modal_title}")
    print(f"broken images: {broken}")
    print(f"errors: {errors}")
    print("screenshots:", ", ".join(sorted(p.name for p in QA.glob("showroom_*.png"))))
    return 0 if not broken and not errors else 1


if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise SystemExit(run(sys.argv[1]))
    port, httpd = serve()
    try:
        raise SystemExit(run(f"http://127.0.0.1:{port}/showroom"))
    finally:
        httpd.shutdown()
