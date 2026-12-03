#!/usr/bin/env python3
"""会社の教科書（books/company）の図を SVG で作る。

    python3 tools/make_company_figures.py
    python3 tools/translate_figures.py company     # 英語の図（images/en/）も作り直す

- setup-flow.svg       株式会社を作る流れ（3章）
- shares-vote.svg      株を何%持つと何を決められるか（4章）
- pl-steps.svg         損益計算書の5つの利益（6章）
- bs-boxes.svg         貸借対照表（6章）
- three-statements.svg 3つの決算書のつながり（6章）
- payslip.svg          月給30万円の手取りと保険料（10章）
- dilution.svg         出資で持ち分が減る（12章）
- overseas-forms.svg   海外に出る4つの形（15章）
- calendar.svg         6月決算の会社の1年（16章）
数字は本文の例の会社（架空）と同じ。
"""
import json
from pathlib import Path

from make_cow_figures import GRID, MUTED, S1, S2, S3, S4, TEXT, TEXT2, svg, t
from make_study_figures import box

OUT = Path(__file__).resolve().parent.parent / "books" / "company" / "images"
LIGHT = "#d9d8d3"
NATIVE_EN = "<!-- native-en -->\n"   # この印で始まる images/en/ の図は、translate_figures.py が上書きしない


def rect(x, y, w, h, color, opacity=1.0, rx=4, stroke=None):
    s = f' stroke="{stroke}" stroke-width="1.2"' if stroke else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{color}" opacity="{opacity}"{s}/>'


def line(x1, y1, x2, y2, color=TEXT2, width=1.6, head=True, dash=None):
    me = ' marker-end="url(#ah)"' if head else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{me}{da}/>'


def path(d, color=TEXT2, width=1.6, head=True):
    me = ' marker-end="url(#ah)"' if head else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{me}/>'


def text_width(s, size=12):
    """文字の幅のおおよそ（日本語は1文字 size、英数字は 0.58 × size）"""
    return sum(size if ord(c) > 0x2000 else size * 0.58 for c in s)


# ---------------------------------------------------------------------------
# 3章
def fig_setup_flow():
    steps = [("1. 基本を決める", "名前・目的・資本金"), ("2. 名前を調べる", "法人番号サイト"),
             ("3. 印鑑を作る", "1〜3万円"), ("4. 定款を作る", "電子定款は印紙0円"),
             ("5. 定款の認証", "公証役場 1.5〜5万円"),
             ("6. 資本金を払い込む", "発起人の口座へ"), ("7. 登記を申請", "15万円・この日が設立日"),
             ("8. 登記が終わる", "1〜2週間後"), ("9. 役所に届ける", "税務署・年金事務所など"),
             ("10. 口座を作る", "審査 1〜3週間")]
    b = []
    w, h, gap = 146, 60, 18
    for i, (label, sub) in enumerate(steps):
        row, col = divmod(i, 5)
        x = 16 + col * (w + gap)
        y = 40 + row * 140
        color = S2 if i == 6 else (S3 if i >= 7 else S1)
        b += box(x, y, w, h, label, color, sub, size=12.5)
        if col < 4:
            b.append(line(x + w + 2, y + h / 2, x + w + gap - 2, y + h / 2))
    # 1段目の終わりから2段目のはじめへ
    x5 = 16 + 4 * (w + gap) + w / 2
    x6 = 16 + w / 2
    b.append(path(f"M{x5} {40 + h + 2} V{40 + h + 38} H{x6} V{180 - 3}"))
    b.append(t(16 + 4 * (w + gap) + w / 2, 30, "合同会社はいらない", 11, "middle", MUTED))
    return svg(830, 256, b)


# 4章
def fig_shares_vote():
    b = []
    x0, x1, y = 40, 790, 110
    W = x1 - x0
    X = lambda p: x0 + W * p / 100
    b.append(rect(x0, y, W, 34, LIGHT, 0.6, 6))
    b.append(rect(X(100 / 3), y, X(50) - X(100 / 3), 34, S4, 0.35, 0))
    b.append(rect(X(50), y, X(200 / 3) - X(50), 34, S1, 0.30, 0))
    b.append(rect(X(200 / 3), y, X(100) - X(200 / 3), 34, S3, 0.40, 0))
    for p, lab in [(0, "0%"), (100 / 3, "3分の1"), (50, "50%"), (200 / 3, "3分の2"), (100, "100%")]:
        b.append(line(X(p), y - 6, X(p), y + 40, TEXT2, 1.2, False))
        b.append(t(X(p), y + 58, lab, 12, "middle", TEXT, 700))
    marks = [(100 / 3, 62, "3分の1を超える", "特別決議を止められる", S4),
             (50, 36, "50%を超える", "1人で役員を選べる（普通決議）", S1),
             (200 / 3, 88, "3分の2以上", "1人で定款を変えられる（特別決議）", S3)]
    for p, ty, lab, sub, c in marks:
        b.append(t(X(p) + 8, ty - 14, lab, 12.5, "start", c, 700))
        b.append(t(X(p) + 8, ty + 2, sub, 11.5, "start", TEXT2))
    # 50:50 の例
    yy = 200
    b.append(t(x0, yy - 8, "2人で50%ずつ持つと", 12, "start", TEXT, 700))
    b.append(rect(x0, yy, W / 2 - 1, 26, S1, 0.25, 4, S1))
    b.append(rect(x0 + W / 2 + 1, yy, W / 2 - 1, 26, S2, 0.25, 4, S2))
    b.append(t(x0 + W / 4, yy + 18, "青木さん 50%", 12, "middle", TEXT, 700))
    b.append(t(x0 + W * 3 / 4, yy + 18, "木村さん 50%", 12, "middle", TEXT, 700))
    b.append(t(x0, yy + 46, "どちらも50%を超えないので、意見が割れると何も決まらない（デッドロック）", 12, "start", TEXT2))
    return svg(830, 262, b)


# 6章
def fig_pl_steps():
    items = [("売上高", 800, "total"), ("売上原価", -400, "minus"), ("売上総利益", 400, "total"),
             ("販売費・一般管理費", -360, "minus"), ("営業利益", 40, "total"), ("営業外の収益と費用", 0, "minus"),
             ("経常利益", 40, "total"), ("法人税など", -15, "minus"), ("当期純利益", 25, "total")]
    b = []
    base, top = 300, 62
    k = (base - top) / 800
    n = len(items)
    colw = 86
    bw = 58
    level = 0
    for i, (lab, v, kind) in enumerate(items):
        cx = 30 + colw * i + colw / 2
        if kind == "total":
            level = v
            y, hgt, color, op = base - v * k, v * k, S1, 0.85
            val = f"{v}"
        else:
            y, hgt, color, op = base - level * k, -v * k, S2, 0.55
            level += v
            val = "±0" if v == 0 else f"−{-v}"
        if hgt < 2:
            hgt = 2
        b.append(rect(cx - bw / 2, y, bw, hgt, color, op, 3))
        b.append(t(cx, y - 6, val, 12.5, "middle", TEXT, 700))
        words = lab if len(lab) <= 6 else None
        if words:
            b.append(t(cx, base + 18, lab, 11.5, "middle", TEXT))
        else:
            mid = len(lab) // 2 if "・" not in lab else lab.index("・") + 1
            if lab.startswith("営業外"):
                mid = 3
            b.append(t(cx, base + 18, lab[:mid], 11.5, "middle", TEXT))
            b.append(t(cx, base + 33, lab[mid:], 11.5, "middle", TEXT))
        if i < n - 1:
            nx = 30 + colw * (i + 1) + colw / 2
            yl = base - level * k
            b.append(line(cx + bw / 2, yl, nx - bw / 2, yl, MUTED, 1, False, "3 3"))
    b.append(f'<path d="M24 {base} H{30 + colw * n}" stroke="{TEXT2}" stroke-width="1.2"/>')
    b.append(t(30, 24, "単位: 万円（例の会社の1年目）", 11.5, "start", MUTED))
    b.append(rect(560, 14, 12, 12, S1, 0.85, 2))
    b.append(t(578, 24, "利益", 11.5))
    b.append(rect(630, 14, 12, 12, S2, 0.55, 2))
    b.append(t(648, 24, "引く費用", 11.5))
    return svg(830, 354, b)


def fig_bs_boxes():
    b = []
    top, k = 50, 0.42
    lx, rx, w = 40, 450, 230

    def stack(x, parts, color_of):
        y = top
        out = []
        for lab, v, c in parts:
            hgt = v * k
            out.append(rect(x, y, w, hgt, c, 0.30, 0, c))
            if hgt >= 22:
                out.append(t(x + w / 2, y + hgt / 2 + 5, f"{lab} {v}", 12.5, "middle", TEXT, 700))
            else:
                out.append(t(x + w + 10, y + hgt / 2 + 4, f"{lab} {v}", 11.5, "start", TEXT2))
            y += hgt
        return out

    left = [("現金・預金", 405, S1), ("売掛金", 150, S1), ("在庫", 100, S1), ("機械・工具", 80, S1)]
    right = [("買掛金", 80, S2), ("未払金など", 30, S2), ("借入金", 400, S2),
             ("資本金", 200, S3), ("利益剰余金", 25, S3)]
    b += stack(lx, left, None)
    b += stack(rx, right, None)
    b.append(t(lx + w / 2, top - 14, "資産 735", 14, "middle", S1, 700))
    b.append(t(lx + w / 2, top - 30, "持っているもの", 11.5, "middle", TEXT2))
    b.append(t(rx + w / 2, top - 14, "負債 510 ＋ 純資産 225 ＝ 735", 14, "middle", TEXT, 700))
    b.append(t(rx + w / 2, top - 30, "お金をどこから持ってきたか", 11.5, "middle", TEXT2))
    # 負債と純資産のかっこ
    y1 = top
    y2 = top + 510 * k
    y3 = top + 735 * k
    for ya, yb, lab, c in [(y1, y2, "負債（返す）", S2), (y2, y3, "純資産（株主のもの）", S3)]:
        bx = rx - 14
        b.append(path(f"M{bx + 6} {ya + 2} H{bx} V{yb - 2} H{bx + 6}", c, 1.4, False))
        b.append(t(bx - 6, (ya + yb) / 2 + 4, lab, 12, "end", c, 700))
    b.append(t(lx, top + 735 * k + 26, "単位: 万円（例の会社の1年目の終わり）", 11.5, "start", MUTED))
    return svg(830, int(top + 735 * k + 40), b)


def fig_three():
    b = []
    bx, by, bw, bh = 290, 40, 270, 250
    b.append(rect(bx, by, bw, bh, S3, 0.12, 8, S3))
    b.append(t(bx + bw / 2, by + 28, "貸借対照表（B/S）", 14, "middle", TEXT, 700))
    b.append(t(bx + bw / 2, by + 46, "年の終わりの姿", 11.5, "middle", TEXT2))
    cl, cr = bx + 70, bx + 200
    rows = [("資産", "負債・純資産"), ("現金・預金 405", "買掛金など 110"), ("売掛金 150", "借入金 400"),
            ("在庫 100", "資本金 200"), ("機械・工具 80", "利益剰余金 25")]
    b.append(rect(bx + 10, by + 98, 120, 26, S4, 0.30, 5))
    b.append(rect(bx + 140, by + 188, 120, 26, S1, 0.25, 5))
    for i, (a, c) in enumerate(rows):
        yy = by + 86 + i * 30
        b.append(t(cl, yy, a, 12, "middle", TEXT, 700 if i == 0 else None))
        b.append(t(cr, yy, c, 12, "middle", TEXT, 700 if i == 0 else None))
    b.append(line(bx + bw / 2, by + 70, bx + bw / 2, by + bh - 16, "#b8b7b1", 1.2, False))
    b += box(20, 96, 200, 92, "キャッシュフロー計算書", S4, "1年の現金の動き", size=13.5)
    b.append(t(120, 176, "現金の増え 405", 12.5, "middle", "#a06c00", 700))
    b.append(path("M222 142 C250 142 262 151 296 151", "#a06c00", 1.8))
    b += box(610, 176, 200, 92, "損益計算書（P/L）", S1, "1年のもうけ", size=13.5)
    b.append(t(710, 256, "当期純利益 25", 12.5, "middle", S1, 700))
    b.append(path("M608 222 C585 222 578 241 556 241", S1, 1.8))
    b.append(t(120, 222, "→ 年の終わりの現金・預金", 11.5, "middle", "#a06c00"))
    b.append(t(710, 300, "→ 利益剰余金に積み上がる", 11.5, "middle", S1))
    b.append(t(20, 322, "単位: 万円（例の会社の1年目）", 11.5, "start", MUTED))
    return svg(830, 334, b)


# 10章
def fig_payslip():
    b = []
    x0, x1 = 150, 800
    k = (x1 - x0) / 347175
    rows = [("本人の給料", 300000, [("手取り 約24.95万円", 249535, S1, 0.75), ("社会保険・雇用保険 4.41万", 44145, S2, 0.6),
                                ("所得税 0.63万", 6320, S4, 0.8)]),
            ("会社が払う", 347175, [("給料 30万円", 300000, LIGHT, 0.9), ("会社の保険料 4.72万", 47175, S3, 0.7)])]
    for i, (lab, total, parts) in enumerate(rows):
        y = 60 + i * 96
        b.append(t(x0 - 12, y + 25, lab, 13, "end", TEXT, 700))
        x = x0
        for j, (pl, v, c, op) in enumerate(parts):
            w = v * k
            b.append(rect(x, y, w, 38, c, op, 0))
            if w > 140:
                b.append(t(x + w / 2, y + 24, pl, 12, "middle", TEXT, 700))
            else:
                ly = y + 58 if j % 2 == 0 else y - 8
                b.append(t(x + w / 2, ly, pl, 11.5, "middle", TEXT2))
            x += w
    b.append(t(x0, 30, "月給30万円・40歳未満・扶養なし・協会けんぽの平均の料率（2026年度）", 11.5, "start", MUTED))
    return svg(830, 236, b)


# 12章
def fig_dilution():
    b = []
    x0, x1 = 170, 800
    W = x1 - x0
    rows = [("会社を作ったとき", [("青木さん", 50, S1), ("木村さん", 50, S2)]),
            ("1回目の出資のあと", [("青木さん", 40, S1), ("木村さん", 40, S2), ("投資家A", 20, S3)]),
            ("2回目の出資のあと", [("青木さん", 32, S1), ("木村さん", 32, S2), ("投資家A", 16, S3), ("投資家B", 20, S4)])]
    for i, (lab, parts) in enumerate(rows):
        y = 30 + i * 62
        b.append(t(x0 - 12, y + 23, lab, 12.5, "end", TEXT, 700))
        x = x0
        for name, p, c in parts:
            w = W * p / 100
            b.append(rect(x + 1, y, w - 2, 36, c, 0.35, 3, c))
            b.append(t(x + w / 2, y + 23, f"{name} {p}%", 12, "middle", TEXT, 700))
            x += w
    b.append(t(x0, 30 + 3 * 62 + 4, "出資のたびに株が増え、2人の割合が減る（どちらも全体の20%分の新しい株を出した例）", 11.5, "start", TEXT2))
    return svg(830, 232, b)


# 15章
def fig_overseas():
    b = []
    forms = [("代理店・販売店", "相手の会社が売る", "責任は契約の範囲"), ("駐在員事務所", "調べもの・連絡だけ", "売ることはできない"),
             ("支店", "日本の会社の一部", "失敗は日本の会社が全部負う"), ("現地法人", "現地の別の会社", "責任は出資の分まで")]
    w, gap = 180, 20
    for i, (lab, sub, risk) in enumerate(forms):
        x = 15 + i * (w + gap)
        color = [MUTED, S4, S2, S1][i]
        b += box(x, 70, w, 64, lab, color, sub, size=14)
        b.append(t(x + w / 2, 160, risk, 11.5, "middle", TEXT2))
        if i < 3:
            b.append(line(x + w + 2, 102, x + w + gap - 2, 102))
    b.append(rect(15, 26, 780, 14, S1, 0.15, 7))
    b.append(line(20, 33, 790, 33, S1, 2))
    b.append(t(15, 20, "右に行くほど、現地でできることが増え、費用・手間・リスクも増える", 12, "start", S1, 700))
    return svg(830, 178, b)


# 16章
def fig_calendar(en=None):
    """en に figures-en.json の訳を渡すと、英語の字の幅に合わせた英語の図を作る"""
    tr = (lambda s: en.get(s, s)) if en else (lambda s: s)
    cats = {"税": (S1, "税金"), "人": (S2, "人と保険"), "社": (S3, "会社")}
    months = [
        ("毎月", [("人", "給料"), ("税", "10日 源泉所得税・住民税（特例なし）"), ("人", "月末 社会保険料")]),
        ("7月", [("税", "源泉所得税 1〜6月分（10日）"), ("人", "算定基礎届（10日）"), ("人", "年度更新（10日）"), ("社", "決算整理")]),
        ("8月", [("社", "定時株主総会"), ("税", "法人税・消費税の申告と納税（31日）")]),
        ("9月", [("人", "標準報酬月額が変わる"), ("社", "決算公告"), ("社", "役員報酬を決める（30日）")]),
        ("10月", [("人", "最低賃金が変わる")]),
        ("11月", [("人", "年末調整の書類を集める")]),
        ("12月", [("人", "年末調整"), ("税", "住民税 6〜11月分（10日）"), ("税", "税制改正大綱")]),
        ("1月", [("税", "源泉所得税 7〜12月分（20日）"), ("税", "給与支払報告書・法定調書・償却資産（31日）")]),
        ("2月", [("税", "中間申告（月末）")]),
        ("3月", [("人", "健康保険の料率が変わる")]),
        ("4月", [("人", "雇用保険料率が変わる"), ("社", "補助金の公募")]),
        ("5月", [("人", "住民税の決定通知")]),
        ("6月", [("税", "住民税 12〜5月分（10日）"), ("人", "年度更新が始まる"), ("社", "決算日（30日）")]),
    ]
    b = []
    x = 20
    for key, (c, name) in cats.items():
        b.append(rect(x, 14, 14, 14, c, 0.45, 3, c))
        b.append(t(x + 20, 26, tr(name), 12, "start", TEXT, 700))
        x += max(110, text_width(tr(name), 12) + 44)
    b.append(t(810, 26, tr("6月決算・納期の特例の会社"), 11.5, "end", MUTED))
    lx = 66 if en else 52
    y = 44
    for i, (m, chips) in enumerate(months):
        placed, x, row = [], lx + 12, 0
        for cat, s in chips:
            s = tr(s)
            w = text_width(s, 11.5) + 18
            if x + w > 822:      # 入らないときは次の行へ（英語のとき）
                row, x = row + 1, lx + 12
            placed.append((cats[cat][0], s, x, row, w))
            x += w + 8
        if i % 2 == 0:
            b.append(rect(10, y - 3, 810, 34 + row * 30, "#f3f2ee", 1, 4))
        b.append(t(lx, y + 18, tr(m), 13, "end", TEXT, 700))
        for c, s, x, r, w in placed:
            yy = y + r * 30
            b.append(rect(x, yy + 2, w, 24, c, 0.18, 12, c))
            b.append(t(x + w / 2, yy + 18, s, 11.5, "middle", TEXT))
        y += 36 + row * 30
        if i == 0:
            b.append(line(10, y - 1, 820, y - 1, GRID, 1.2, False))
            y += 4
    return svg(830, y + 6, b)


FIGS = {
    "setup-flow": fig_setup_flow, "shares-vote": fig_shares_vote, "pl-steps": fig_pl_steps,
    "bs-boxes": fig_bs_boxes, "three-statements": fig_three, "payslip": fig_payslip,
    "dilution": fig_dilution, "overseas-forms": fig_overseas, "calendar": fig_calendar,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, f in FIGS.items():
        (OUT / f"{name}.svg").write_text(f(), encoding="utf-8")
        print("wrote", name)
    # 暦は英語の字が長く、枠の幅が合わないので、英語の図をここで作る（translate_figures.py はこの印のある図を上書きしない）
    en = json.loads((OUT.parent / "figures-en.json").read_text(encoding="utf-8"))
    (OUT / "en").mkdir(exist_ok=True)
    (OUT / "en" / "calendar.svg").write_text(NATIVE_EN + fig_calendar(en).replace("'Noto Sans JP', 'Hiragino Sans', ", ""), encoding="utf-8")
    print("wrote en/calendar")
