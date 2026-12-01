#!/usr/bin/env python3
"""データベースの教科書（books/db）の図を作る。

    python3 tools/make_db_figures.py [DBeaver の最初の画面のスクショ.png]

- db-overview.svg   集める機器・PostgreSQL・見る道具の全体（1章）
- db-er.svg         共通の表とカラス撃退器の表のつながり（6章）
- db-index.svg      索引がない・あるときの探し方（8章）
- db-aws.svg        AWS に出したときの形（11章）
- dbeaver-start.png DBeaver の最初の画面に番号を付けたもの（3章。スクショを渡したときだけ作り直す）
作り直したら python3 tools/translate_figures.py db で英語の図も作り直す。
"""
import sys
from pathlib import Path

from make_xmas_figures import INK, SUB, line, svg, text

OUT = Path(__file__).resolve().parent.parent / "books" / "db" / "images"
BLUE, GREEN, ORANGE, GRAY, PALE = "#2f6fde", "#2e7d32", "#e07b00", "#8a8f98", "#eef3fb"


def box(x, y, w, h, title, lines=(), color=BLUE, fill="#ffffff"):
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{color}" stroke-width="2"/>',
         text(x + w / 2, y + 22, title, 13, "middle", 700, color)]
    for i, s in enumerate(lines):
        b.append(text(x + w / 2, y + 42 + i * 17, s, 11, "middle", 400, SUB))
    return b


def arrow(x1, y1, x2, y2, color=GRAY, label="", dy=-6):
    b = [f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="2.5" fill="none" marker-end="url(#arr)"/>']
    if label:
        b.append(text((x1 + x2) / 2, (y1 + y2) / 2 + dy, label, 11, "middle", 700, color))
    return b


MARKER = ('<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
          f'<path d="M0 0 L10 5 L0 10 Z" fill="{GRAY}"/></marker></defs>')


def overview():
    b = [MARKER]
    devs = [("カラス撃退器", "見つけた・水を出した"), ("牛舎の受信機", "牛の1時間ごとの行動"), ("畑のセンサー", "土の水分・地温")]
    for i, (name, sub) in enumerate(devs):
        y = 60 + i * 78
        b += box(30, y, 190, 60, name, [sub], GREEN)
        b += arrow(222, y + 30, 330, 150 + (i - 1) * 22, GREEN)
    b += box(335, 70, 200, 160, "PostgreSQL", ["データベース farm", "表: farms・devices・", "crow_・cow_・soil_ …", "", "今: この PC の Docker", "のちに: AWS（RDS）"], BLUE, PALE)
    b += box(640, 60, 170, 60, "DBeaver", ["表を見る・SQL を打つ"], ORANGE)
    b += box(640, 150, 170, 60, "スマホ・PC の画面", ["のちに作る"], ORANGE)
    b += arrow(637, 90, 538, 120, ORANGE, "SQL", -8)
    b += arrow(637, 180, 538, 175, ORANGE)
    b.append(text(125, 300, "集める（書く）", 12, "middle", 700, GREEN))
    b.append(text(435, 300, "ためる・守る", 12, "middle", 700, BLUE))
    b.append(text(725, 300, "見る（読む）", 12, "middle", 700, ORANGE))
    return svg(840, 320, "データベースの全体", b)


def er():
    b = [MARKER]
    tables = {
        "farms": (330, 50, ["id（主キー）", "name"]),
        "users": (40, 50, ["id（主キー）", "email（重ならない）", "name"]),
        "farm_members": (40, 190, ["farm_id → farms", "user_id → users", "role"]),
        "devices": (330, 190, ["id（主キー）", "farm_id → farms", "kind・name"]),
        "crow_detections": (620, 60, ["id（主キー）", "(device_id, farm_id)", "  → devices", "detected_at・x・y"]),
        "crow_shots": (620, 230, ["detection_id", "  → crow_detections", "(device_id, farm_id) → devices", "pan・tilt・duration_ms"]),
        "crow_reports": (330, 330, ["farm_id → farms", "observed_on・crows", "created_by → users"]),
    }
    w = 230
    for name, (x, y, cols) in tables.items():
        color = GREEN if name.startswith("crow_") else BLUE
        b += box(x, y, w, 34 + len(cols) * 17, name, cols, color)
    # 矢印は「指す側の表 → 指される表」
    links = [[(40 + w, 230), (328, 92)],                       # farm_members → farms
             [(155, 190), (155, 139)],                         # farm_members → users
             [(445, 190), (445, 120)],                         # devices → farms
             [(620, 110), (562, 212)],                         # crow_detections → devices
             [(620, 285), (562, 252)],                         # crow_shots → devices
             [(735, 230), (735, 164)],                         # crow_shots → crow_detections
             [(330, 360), (305, 360), (305, 104), (328, 104)],  # crow_reports → farms（devices の左を通る）
             [(330, 395), (20, 395), (20, 100), (38, 100)]]     # crow_reports → users
    for pts in links:
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        b.append(f'<path d="{d}" stroke="{GRAY}" stroke-width="1.8" stroke-dasharray="5 3" fill="none" marker-end="url(#arr)"/>')
    b.append(text(40, 425, "→ は「この列の値は、向こうの表の行を指す」（外部キー）", 12, "start", 700, SUB))
    return svg(890, 445, "表のつながり（共通の表とカラス撃退器の表）", b)


def index_fig():
    b = [MARKER]
    b.append(text(200, 50, "索引なし: 全部の行を見る", 13, "middle", 700, ORANGE))
    for i in range(10):
        y = 66 + i * 22
        hit = i == 6
        b.append(f'<rect x="80" y="{y}" width="240" height="18" rx="3" fill="{"#fff3e0" if hit else "#f4f5f7"}" stroke="{ORANGE if hit else "#d0d4da"}"/>')
        b.append(text(92, y + 13, f"cow_no {[417, 88, 951, 123, 640, 302, 123, 775, 59, 868][i]}", 11, "start", 400, INK))
    b += arrow(60, 66, 60, 280, ORANGE)
    b.append(text(200, 310, "100万行なら 100万回くらべる（32ミリ秒）", 11, "middle", 700, SUB))
    b.append(text(600, 50, "索引あり: 並べた見出しから飛ぶ", 13, "middle", 700, GREEN))
    keys = [59, 88, 123, 123, 302, 417]
    for i, k in enumerate(keys):
        y = 66 + i * 22
        b.append(f'<rect x="470" y="{y}" width="110" height="18" rx="3" fill="{"#e8f5e9" if k == 123 else "#f4f5f7"}" stroke="{GREEN if k == 123 else "#d0d4da"}"/>')
        b.append(text(482, y + 13, f"{k}", 11, "start", 700 if k == 123 else 400, INK))
    b.append(text(525, 210, "（小さい順に並んでいる）", 10, "middle", 400, SUB))
    for y in (110, 132):
        b += arrow(582, y + 9, 660, 150 + (y - 110), GREEN)
    b += box(662, 120, 120, 70, "その行だけ", ["読む"], GREEN)
    b.append(text(600, 310, "1000行だけ読む（1.7ミリ秒）", 11, "middle", 700, SUB))
    return svg(820, 330, "索引（インデックス）のしくみ", b)


def aws():
    b = [MARKER]
    b.append('<rect x="250" y="40" width="560" height="300" rx="12" fill="#fff8ec" stroke="#e07b00" stroke-width="2" stroke-dasharray="6 4"/>')
    b.append(text(265, 62, "AWS 東京リージョン（ap-northeast-1）", 13, "start", 700, ORANGE))
    b.append('<rect x="280" y="80" width="500" height="240" rx="10" fill="#f4f8ff" stroke="#2f6fde" stroke-width="1.5"/>')
    b.append(text(295, 102, "VPC（自分だけのネットワーク）", 12, "start", 700, BLUE))
    b.append('<rect x="520" y="120" width="240" height="180" rx="8" fill="#ffffff" stroke="#2e7d32" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(text(535, 140, "プライベートサブネット", 11, "start", 700, GREEN))
    b += box(545, 155, 190, 90, "RDS for PostgreSQL", ["db farm（手元と同じ表）", "自動バックアップ", "SSL が必須"], BLUE, PALE)
    b.append(text(640, 280, "外から直接はつなげない", 11, "middle", 700, SUB))
    b += box(300, 160, 180, 70, "API・踏み台", ["のちに作るアプリ、", "または管理の入り口"], ORANGE)
    b += arrow(482, 195, 543, 200, BLUE, "5432", -8)
    b += box(30, 90, 190, 60, "自分の PC", ["DBeaver・dbmate"], GRAY)
    b += box(30, 230, 190, 60, "撃退器・受信機", ["測った値を送る"], GREEN)
    b += arrow(222, 120, 298, 180, GRAY)
    b.append(text(232, 175, "安全な道", 11, "start", 700, GRAY))
    b += arrow(222, 258, 298, 215, GREEN)
    b.append(text(232, 222, "HTTPS", 11, "start", 700, GREEN))
    b.append(text(420, 370, "セキュリティグループで、つないでよい相手と口（5432）だけを開ける", 12, "middle", 700, SUB))
    return svg(840, 390, "AWS に出したときの形", b)


def dbeaver_shot(src):
    """DBeaver の最初の画面に、オレンジの枠と番号を付ける"""
    from PIL import Image, ImageDraw, ImageFont
    img = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    marks = [(1, (6, 120, 78, 164), "right"), (2, (2, 180, 478, 350), "right"), (3, (330, 120, 448, 164), "right"),
             (4, (488, 600, 1480, 760), "left")]
    for n, (x0, y0, x1, y1), side in marks:
        d.rounded_rectangle((x0, y0, x1, y1), radius=8, outline=(255, 140, 0), width=5)
        cx = x1 + 30 if side == "right" else x0 + 30
        cy = y0 + 26 if side == "right" else y0 - 30
        if n == 2:
            cx, cy = x1 - 30, y1 - 30
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(255, 140, 0), outline=(255, 255, 255), width=3)
        d.text((cx, cy), str(n), font=font, fill=(255, 255, 255), anchor="mm")
    img.thumbnail((1400, 1400))
    img.save(OUT / "dbeaver-start.png", optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    figs = {"db-overview": overview, "db-er": er, "db-index": index_fig, "db-aws": aws}
    for name, make in figs.items():
        (OUT / f"{name}.svg").write_text(make())
    if len(sys.argv) > 1:
        dbeaver_shot(sys.argv[1])
        figs["dbeaver-start"] = None
    print("・".join(figs), "を作りました")


if __name__ == "__main__":
    main()
