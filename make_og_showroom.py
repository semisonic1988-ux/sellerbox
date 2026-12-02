#!/usr/bin/env python3
"""og_showroom.png (1200x630) 생성 — 셀러 쇼룸 공유 미리보기.

Pretendard woff2 -> ttf 변환 후 PIL로 합성. 외부 브라우저 없이 돌아간다.
"""
from __future__ import annotations

import io
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT_SRC = Path("/workspace/work/b2b_stock_market/fonts")
TMP = HERE / ".og_tmp"

W, H = 1200, 630
PAPER = (250, 248, 242)
INK = (16, 28, 24)
INK2 = (46, 60, 54)
MUTED = (107, 120, 113)
GREEN = (14, 106, 78)
MINT = (232, 242, 236)
LINE = (227, 227, 216)


def woff2_to_ttf(name: str) -> Path:
    TMP.mkdir(exist_ok=True)
    dst = TMP / f"{name}.ttf"
    if not dst.exists():
        f = TTFont(str(FONT_SRC / f"{name}.woff2"))
        f.flavor = None
        f.save(str(dst))
    return dst


def rounded(img: Image.Image, radius: int) -> Image.Image:
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.size[0] - 1, img.size[1] - 1), radius, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def main() -> int:
    xb = ImageFont.truetype(str(woff2_to_ttf("Pretendard-ExtraBold")), 82)
    h1 = ImageFont.truetype(str(woff2_to_ttf("Pretendard-Bold")), 40)
    lbl = ImageFont.truetype(str(woff2_to_ttf("Pretendard-ExtraBold")), 17)
    chip = ImageFont.truetype(str(woff2_to_ttf("Pretendard-Bold")), 19)
    card_name = ImageFont.truetype(str(woff2_to_ttf("Pretendard-ExtraBold")), 22)
    card_sub = ImageFont.truetype(str(woff2_to_ttf("Pretendard-Medium")), 14)

    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)

    # 은은한 격자
    for gx in range(0, W, 44):
        d.line([(gx, 0), (gx, H)], fill=(238, 236, 227))
    for gy in range(0, H, 44):
        d.line([(0, gy), (W, gy)], fill=(238, 236, 227))

    # 좌측 텍스트
    x = 76
    d.rounded_rectangle((x, 96, x + 236, 132), 8, fill=GREEN)
    d.text((x + 14, 104), "SELLERBOX SHOWROOM", font=lbl, fill=(255, 255, 255))

    d.text((x, 160), "셀러 쇼룸", font=xb, fill=INK)
    d.text((x, 268), "스토어 링크만 올리면,", font=h1, fill=INK2)
    d.text((x, 320), "검색·AI 소개 글과", font=h1, fill=INK2)
    d.text((x, 372), "쇼츠·카드뉴스 1편을 무료로", font=h1, fill=GREEN)

    d.line([(x, 452), (x + 520, 452)], fill=LINE, width=1)

    chips = ["제작·게시 0원", "영업일 2~3일", "영구 게시"]
    cx = x
    for c in chips:
        w = int(d.textlength(c, font=chip)) + 34
        d.rounded_rectangle((cx, 480, cx + w, 522), 10, fill=(255, 255, 255), outline=LINE)
        d.text((cx + 17, 490), c, font=chip, fill=INK2)
        cx += w + 12

    # 우측 카드
    card_w, card_h = 404, 470
    cx0, cy0 = 706, 80
    shadow = Image.new("RGBA", (card_w + 40, card_h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((20, 22, card_w + 20, card_h + 20), 24, fill=(16, 28, 24, 36))
    im.paste(Image.alpha_composite(im.crop((cx0 - 20, cy0 - 20, cx0 + card_w + 20, cy0 + card_h + 20)).convert("RGBA"), shadow).convert("RGB"), (cx0 - 20, cy0 - 20))

    d.rounded_rectangle((cx0, cy0, cx0 + card_w, cy0 + card_h), 24, fill=(255, 255, 255), outline=LINE)

    photo = Image.open(HERE / "img" / "showroom-noely.jpg").convert("RGB")
    tw, th = card_w - 28, 300
    ar = tw / th
    pw, ph = photo.size
    if pw / ph > ar:
        nw = int(ph * ar)
        photo = photo.crop(((pw - nw) // 2, 0, (pw - nw) // 2 + nw, ph))
    else:
        nh = int(pw / ar)
        photo = photo.crop((0, 0, pw, nh))
    photo = photo.resize((tw, th), Image.LANCZOS)
    im.paste(rounded(photo, 16), (cx0 + 14, cy0 + 14), rounded(photo, 16))

    badge_font = ImageFont.truetype(str(woff2_to_ttf("Pretendard-Bold")), 15)
    d.rounded_rectangle((cx0 + 28, cy0 + 28, cx0 + 126, cy0 + 58), 8, fill=(16, 28, 24))
    d.text((cx0 + 40, cy0 + 34), "샘플 쇼룸", font=badge_font, fill=(255, 255, 255))

    d.text((cx0 + 24, cy0 + 336), "노엘리", font=card_name, fill=INK)
    d.text((cx0 + 24, cy0 + 372), "NOELY · 여성 니트·아우터 자사몰", font=card_sub, fill=MUTED)

    pill = ImageFont.truetype(str(woff2_to_ttf("Pretendard-Bold")), 15)
    px = cx0 + 24
    for t in ["소개 글", "카드뉴스", "쇼츠"]:
        w = int(d.textlength(t, font=pill)) + 26
        d.rounded_rectangle((px, cy0 + 404, px + w, cy0 + 434), 7, fill=MINT)
        d.text((px + 13, cy0 + 410), t, font=pill, fill=GREEN)
        px += w + 8

    im.save(HERE / "og_showroom.png", "PNG", optimize=True)
    print("og_showroom.png", (HERE / "og_showroom.png").stat().st_size // 1024, "KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
