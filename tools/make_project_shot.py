#!/usr/bin/env python3
"""New C/C++ Project の画面のスクショに、オレンジの枠と番号（①〜⑤）を付ける。日本語と英語の章で同じ画像を使う。

    python3 tools/make_project_shot.py スクショ.png books/pico/images/crow-new-project.png

- スクショは、VS Code のピコの拡張機能の New C/C++ Project の画面（幅 681 px、縦に並んだ形）
- ① Name ② Board type ③ Location（Change まで）④ Console over USB ⑤ Generate C++ code
- Location のフォルダの名前（ユーザー名が入る）は灰色で隠す
- 番号の丸が入るように、左右に余白を足す
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ORANGE = (255, 140, 0)
PAD = 44                                   # 左右に足す余白
# (番号, 枠の左上・右下, 丸を置く側)  座標は元のスクショの点
BOXES = [(1, (31, 94, 571, 134), "left"),
         (2, (31, 171, 661, 211), "left"),
         (3, (31, 247, 662, 289), "left"),
         (4, (349, 678, 600, 706), "right"),
         (5, (38, 846, 168, 879), "left")]
HIDE = (84, 255, 568, 281)                 # Location のフォルダの名前
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def main(src, out):
    shot = Image.open(src).convert("RGB")
    w, h = shot.size
    img = Image.new("RGB", (w + 2 * PAD, h), shot.getpixel((2, h - 2)))
    img.paste(shot, (PAD, 0))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = HIDE
    d.rectangle((x0 + PAD, y0, x1 + PAD, y1), fill=(58, 63, 76))
    d.rectangle((x0 + PAD + 6, y0 + 7, x0 + PAD + 150, y1 - 7), fill=(120, 124, 132))
    font = ImageFont.truetype(FONT, 17)
    for n, (bx0, by0, bx1, by1), side in BOXES:
        d.rounded_rectangle((bx0 + PAD, by0, bx1 + PAD, by1), radius=5, outline=ORANGE, width=3)
        cy = (by0 + by1) / 2
        cx = bx0 + PAD - 22 if side == "left" else bx1 + PAD + 22
        d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=ORANGE, outline=(255, 255, 255), width=2)
        d.text((cx, cy), str(n), font=font, fill=(255, 255, 255), anchor="mm")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    main(*sys.argv[1:3])
