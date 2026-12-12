#!/usr/bin/env python3
"""データベースの教科書（books/db）の図を作る。

    python3 tools/make_db_figures.py [名前=スクショ.png ...]

- db-overview.svg   集める機器・PostgreSQL・見る道具の全体（1章）
- db-local.svg      今の構成（手元の PC の Docker。2章）
- db-prod.svg       これからの構成（AWS。2章）
- db-er.svg         共通の表とカラス撃退器の表のつながり（7章）
- db-index.svg      索引がない・あるときの探し方（9章）
- db-neon.svg       試験の間の形（Neon。13章）
- db-aws.svg        AWS に出したときの形（14章）
- dbeaver-名前.png  DBeaver のスクショに番号を付けたもの（4章。スクショを渡したときだけ作り直す）
- neon-名前.png     Neon の画面のスクショに番号を付け、パスワードなどを隠したもの（13章。neon-名前=スクショ.png で渡す）
  名前は SHOTS の start（最初の画面）・connect（接続の設定）・data（表の一覧とデータ）・
  sql（SQL エディタ）・manual（手動コミット）。名前を付けずに渡すと start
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
        "crow_shots": (620, 230, ["detection_id", "  → crow_detections", "(device_id, farm_id) → devices", "pan・tilt・duration_ms", "water（水道かタンクか）"]),
        "crow_events": (620, 365, ["(device_id, farm_id)", "  → devices", "happened_at・kind"]),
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
             [(330, 395), (20, 395), (20, 100), (38, 100)],    # crow_reports → users
             [(620, 410), (595, 410), (595, 268), (562, 268)]]  # crow_events → devices
    for pts in links:
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        b.append(f'<path d="{d}" stroke="{GRAY}" stroke-width="1.8" stroke-dasharray="5 3" fill="none" marker-end="url(#arr)"/>')
    b.append(text(40, 425, "→ は「この列の値は、向こうの表の行を指す」（外部キー）", 12, "start", 700, SUB))
    return svg(890, 465, "表のつながり（共通の表とカラス撃退器の表）", b)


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


def neon():
    """試験の間の構成: Neon に置いて、2人の DBeaver から見る"""
    b = [MARKER]
    b += box(20, 90, 230, 118, "自分の PC", ["手元の Docker（練習・先に試す）", "dbmate-neon（表を流す）", "neon（psql・CSV を入れる）", "~/farm-data（撃退器の CSV）"], GRAY)
    b.append('<rect x="300" y="40" width="250" height="220" rx="12" fill="#f4f8ff" stroke="#2f6fde" stroke-width="2" stroke-dasharray="6 4"/>')
    b.append(text(315, 62, "Neon（シンガポール）", 13, "start", 700, BLUE))
    b += box(320, 85, 210, 150, "PostgreSQL 17", ["データベース farm", "手元と同じ表", "試験の間の本物のデータ", "", "5分使わないと止まる"], BLUE, PALE)
    b += box(600, 70, 220, 60, "自分の DBeaver", ["接続名 farm-neon"], ORANGE)
    b += box(600, 170, 220, 60, "仲間の DBeaver", ["自分の Neon のアカウントで"], ORANGE)
    b += arrow(252, 150, 318, 155, GRAY, "SSL", -8)
    b += arrow(598, 100, 532, 130, ORANGE, "SSL", -8)
    b += arrow(598, 200, 532, 185, ORANGE)
    b.append(text(420, 300, "インターネット越しに、SSL でつなぐ（5432 番）", 12, "middle", 700, SUB))
    b.append(text(420, 324, "お客さんのデータを集めるときから、AWS の東京（14章）に移る", 12, "middle", 700, SUB))
    return svg(840, 345, "試験の間の形（Neon）", b)


def local():
    """手元（開発）の構成: PC の中の Docker と、つなぐ道具"""
    b = [MARKER]
    b.append('<rect x="20" y="44" width="800" height="330" rx="12" fill="#f7f8fa" stroke="#8a8f98" stroke-width="2"/>')
    b.append(text(36, 66, "自分の PC（Ubuntu）", 13, "start", 700, INK))
    # リポジトリのフォルダ
    b += box(40, 84, 220, 128, "~/apps/database", ["compose.yaml（設計図）", "db/migrations（表の作り）", "db/seeds（試しのデータ）", ".env（パスワード）"], GRAY)
    # Docker
    b.append('<rect x="300" y="84" width="500" height="270" rx="10" fill="#eef6ff" stroke="#2f6fde" stroke-width="2"/>')
    b.append(text(316, 106, "Docker", 13, "start", 700, BLUE))
    b += box(330, 120, 200, 92, "コンテナ db", ["postgres:17", "PostgreSQL が動く", "中の口 5432"], BLUE, "#ffffff")
    b += box(330, 250, 200, 80, "ボリューム", ["database_pgdata", "表とデータが残る場所"], GREEN, "#ffffff")
    b += box(580, 120, 200, 92, "コンテナ dbmate", ["1回ずつ動いて消える", "db:5432 につなぐ"], ORANGE, "#ffffff")
    b += arrow(430, 214, 430, 248, GREEN)
    b += arrow(578, 166, 532, 166, ORANGE, "SQL", -8)
    b.append(f'<path d="M262 100 L282 100 L282 76 L680 76 L680 118" stroke="{GRAY}" stroke-width="2.5" fill="none" marker-end="url(#arr)"/>')
    b.append(text(560, 71, "migrations を見せる", 10, "middle", 700, GRAY))
    # DBeaver
    b += box(40, 260, 220, 76, "DBeaver・psql", ["localhost:5432 につなぐ"], ORANGE)
    b += arrow(262, 300, 328, 190, ORANGE)
    b.append(text(282, 252, "5432", 11, "end", 700, ORANGE))
    b.append(text(420, 400, "PC の 5432 番は、この PC の中からだけ（127.0.0.1）。ほかの機械からはつなげない", 12, "middle", 700, SUB))
    return svg(840, 420, "今の構成（手元・開発）", b)


def prod():
    """これから（AWS・本番）の構成"""
    b = [MARKER]
    b += box(20, 70, 180, 64, "撃退器・受信機", ["測った値を送る"], GREEN)
    b += box(20, 160, 180, 64, "スマホ・PC の画面", ["お客さんが見る・入力する"], ORANGE)
    b += box(20, 280, 180, 64, "自分の PC", ["DBeaver・dbmate"], GRAY)
    b.append('<rect x="250" y="44" width="570" height="330" rx="12" fill="#fff8ec" stroke="#e07b00" stroke-width="2" stroke-dasharray="6 4"/>')
    b.append(text(266, 66, "AWS 東京リージョン", 13, "start", 700, ORANGE))
    b += box(290, 100, 190, 100, "受け取り口（API）", ["のちに作る", "牧場・機器を確かめる", "値を確かめて書く"], ORANGE, "#ffffff")
    b += box(290, 270, 190, 70, "踏み台", ["管理するときだけ"], GRAY, "#ffffff")
    b.append('<rect x="520" y="90" width="280" height="260" rx="10" fill="#f4f8ff" stroke="#2e7d32" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(text(535, 110, "外から直接つなげない所", 11, "start", 700, GREEN))
    b += box(545, 125, 230, 110, "RDS for PostgreSQL 17", ["表は手元と同じ（migrations）", "自動バックアップ", "パスワードは Secrets Manager"], BLUE, PALE)
    b.append(text(660, 270, "SQL を受けるのは", 11, "middle", 400, SUB))
    b.append(text(660, 287, "API と踏み台からだけ", 11, "middle", 700, SUB))
    b += arrow(202, 102, 288, 130, GREEN)
    b.append(text(230, 98, "HTTPS", 11, "middle", 700, GREEN))
    b += arrow(202, 192, 288, 170, ORANGE)
    b.append(text(232, 200, "HTTPS", 11, "middle", 700, ORANGE))
    b += arrow(482, 150, 543, 165, BLUE, "SQL", -8)
    b += arrow(202, 312, 288, 305, GRAY)
    b.append(text(245, 346, "安全な道", 11, "middle", 700, GRAY))
    b += arrow(482, 300, 560, 238, GRAY)
    b.append(text(420, 400, "機器やお客さんは、データベースに直接つながず、受け取り口を通す", 12, "middle", 700, SUB))
    return svg(840, 420, "これからの構成（AWS・本番）", b)


# スクショの名前 → (切り取る範囲, 拡大, 上に足す余白, 番号の一覧)
# 番号は (番号, 枠, 丸の中心)。座標は切り取ったあと・拡大する前。丸の y が None なら、上の余白に置く
SHOTS = {
    "start": (None, 1, 0, [(1, (6, 120, 78, 164), (108, 146)), (2, (2, 180, 478, 350), (448, 320)),
                           (3, (330, 120, 448, 164), (478, 146)), (4, (488, 600, 1480, 760), (518, 570))]),
    "connect": (None, 1, 0, [(1, (110, 246, 668, 280), (640, 263)), (2, (110, 390, 492, 424), (522, 407)),
                             (3, (60, 578, 730, 612), (700, 595)), (4, (8, 704, 120, 744), (148, 724)),
                             (5, (792, 704, 892, 744), (842, 678))]),
    "data": (None, 1, 0, [(1, (118, 459, 345, 484), (88, 471)), (2, (499, 104, 568, 136), (630, 120)),
                          (3, (500, 142, 1330, 166), (1290, 154)), (4, (1178, 174, 1500, 900), (1202, 860))]),
    "sql": (None, 1, 0, [(1, (218, 34, 300, 60), (259, 92)), (2, (476, 104, 1012, 128), (1040, 116)),
                         (3, (404, 540, 725, 935), (752, 562))]),
    "manual": ((280, 28, 1130, 132), 1.6, 64, [(1, (268, 6, 314, 32), (291, None)), (2, (413, 6, 493, 32), (453, None)),
                                               (3, (22, 6, 112, 32), (67, None)), (4, (134, 6, 244, 32), (189, None))]),
    # DBeaver で Neon につなぐ（13章）
    "neon": (None, 1, 0, [(1, (212, 414, 750, 458), (722, 436)), (2, (846, 414, 988, 458), (1012, 436)),
                          (3, (212, 466, 750, 510), (722, 488)), (4, (210, 631, 568, 675), (540, 653)),
                          (5, (210, 685, 568, 729), (540, 707)), (6, (668, 230, 862, 266), (640, 248)),
                          (7, (36, 806, 1130, 852), (1150, 829)), (8, (44, 1002, 218, 1050), (245, 1026))]),
    "dbeaver-neon-ssl": (None, 1, 0, [(1, (433, 228, 512, 270), (540, 249)), (2, (253, 766, 416, 814), (445, 790))]),
    "dbeaver-neon-tree": ((0, 18, 783, 643), 1, 0, [(1, (10, 4, 700, 34), (735, 19)), (2, (620, 237, 700, 562), (735, 400))],
                          [(190, 6, 690, 32)]),
    "dbeaver-neon-prod": (None, 1, 0, [(1, (443, 0, 592, 28), (517, 56)), (2, (623, 0, 807, 28), (715, 56)),
                                       (3, (918, 0, 1054, 30), (986, 58))]),
    # Neon の画面（13章）。5つめは灰色で隠す所（パスワード・プロジェクトの番号・人の名前）
    "neon-use": (None, 1, 0, [(1, (316, 318, 990, 366), (1022, 342))]),
    "neon-invite": (None, 1, 0, [(1, (300, 422, 395, 458), (425, 440))]),
    "neon-name": (None, 1, 0, [(1, (316, 423, 990, 483), (1022, 453))]),
    "neon-extras": (None, 1, 0, [(1, (613, 8, 987, 66), (1019, 37)), (2, (305, 660, 980, 712), (1012, 686))]),
    "neon-ready": (None, 1, 0, [(1, (305, 623, 980, 708), (1012, 665))], [(636, 398, 862, 428), (472, 431, 769, 461)]),
    "neon-connect": ((84, 0, 1140, 720), 1, 0, [(1, (542, 527, 808, 568), (838, 548)), (2, (60, 594, 1005, 650), (1030, 676))],
                     [(62, 596, 1000, 647)]),
}


def dbeaver_shot(name, src):
    """DBeaver・Neon のスクショに、オレンジの枠と番号を付ける（隠す所は灰色で塗る）"""
    from PIL import Image, ImageDraw, ImageFont
    crop, scale, pad, marks, *rest = SHOTS[name]
    img = Image.open(src).convert("RGB")
    if crop:
        img = img.crop(crop)
    for box in (rest[0] if rest else []):
        ImageDraw.Draw(img).rectangle(box, fill=(128, 128, 128))
    if scale != 1:
        img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    if pad:
        canvas = Image.new("RGB", (img.width, img.height + pad), (255, 255, 255))
        canvas.paste(img, (0, pad))
        img = canvas
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    for n, box, (cx, cy) in marks:
        x0, y0, x1, y1 = (v * scale + (pad if i % 2 else 0) for i, v in enumerate(box))
        d.rounded_rectangle((x0, y0, x1, y1), radius=8, outline=(255, 140, 0), width=5)
        cx, cy = cx * scale, (pad / 2 if cy is None else cy * scale + pad)
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(255, 140, 0), outline=(255, 255, 255), width=3)
        d.text((cx, cy), str(n), font=font, fill=(255, 255, 255), anchor="mm")
    img.thumbnail((1400, 1400))
    img.save(OUT / shot_file(name), optimize=True)


def shot_file(name):
    return f"{name}.png" if name.startswith(("neon-", "dbeaver-")) else f"dbeaver-{name}.png"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    figs = {"db-overview": overview, "db-local": local, "db-prod": prod, "db-er": er, "db-index": index_fig, "db-neon": neon, "db-aws": aws}
    for name, make in figs.items():
        (OUT / f"{name}.svg").write_text(make())
    for arg in sys.argv[1:]:
        name, src = arg.split("=", 1) if "=" in arg else ("start", arg)
        dbeaver_shot(name, src)
        figs[shot_file(name)[:-4]] = None
    print("・".join(figs), "を作りました")


if __name__ == "__main__":
    main()
