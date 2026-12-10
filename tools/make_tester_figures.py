#!/usr/bin/env python3
"""ピコの教科書の2章（開発器具と使い方）の、ジャンパーワイヤーとテスターの図を作る。

    python3 tools/make_tester_figures.py

- books/pico/images/jumper-types.svg   ジャンパーワイヤーのオス・メスと、3つの種類のつなぐ先
- books/pico/images/tester-parts.svg   テスター（デジタルマルチメーター）の各部の名前
- books/pico/images/tester-ut33b.svg   写真のテスター（UNI-T UT33B）のダイヤル・ボタン・端子
作り直したら python3 tools/translate_figures.py pico で英語の図も作り直す。
テスターの絵（meter・ut33b・probe）は、動画（make_pico_videos.py の tester-basics・tester-checks）でも使う。
UT33B の目盛りは、写真（images/multimeter.jpg）と説明書（UT33B/C/D Operating Manual）で確かめた。
"""
import math

from make_xmas_figures import OUT, INK, SUB, PICO, PIN, SIG, GND, VSYS, text, line, svg

CASE, CASE_LINE, FACE = "#f08a24", "#c96a10", "#2f343c"
LCD, LCD_INK = "#c9d6a3", "#1e2a16"
METAL = "#c9ced6"
HOUSING = "#2b2f36"
WHITE = "#ffffff"
MONO = "ui-monospace, Menlo, Consolas, 'DejaVu Sans Mono', monospace"

# ダイヤルの位置: 名前 → (角度（上が 0、時計回り）, 目盛りの字)
DIAL = {"OFF": (0, "OFF"),
        "V200m": (30, "200m"), "V2000m": (48, "2000m"), "V20": (66, "20"), "V200": (84, "200"), "V600": (102, "600"),
        "ACV": (125, "600"),
        "A20m": (150, "20m"), "A200m": (168, "200m"),
        "CONT": (-125, ""),
        "R200": (-30, "200"), "R2000": (-48, "2000"), "R20k": (-66, "20k"), "R200k": (-84, "200k"), "R2M": (-102, "2M")}
DIAL_C, DIAL_R = (0, 188), 80
TERM = {"10A": (-66, 318), "COM": (0, 318), "VΩmA": (66, 318)}   # 端子（テスターの中の座標）
METER_H = 360


def polar(angle, r, c=DIAL_C):
    a = math.radians(angle)
    return c[0] + r * math.sin(a), c[1] - r * math.cos(a)


def dc(x, y, letter, size=13, color=WHITE):
    """直流の記号（V や A の横に、直線と点線）。x は字の左はし"""
    w = size * 0.62
    return [text(x, y, letter, size, "start", 700, color),
            line(x + w + 2, y - size * 0.62, x + w + 14, y - size * 0.62, color, 1.6),
            f'<line x1="{x + w + 2:.1f}" y1="{y - size * 0.32:.1f}" x2="{x + w + 14:.1f}" y2="{y - size * 0.32:.1f}" '
            f'stroke="{color}" stroke-width="1.6" stroke-dasharray="3 2"/>']


def meter(pos="V20", shown="3.30"):
    """テスター。上の真ん中が (0, 0)。pos はダイヤルの位置（DIAL の名前か角度）、shown は画面の字（"" で何も出ない）"""
    b = [f'<rect x="-120" y="0" width="240" height="{METER_H}" rx="24" fill="{CASE}" stroke="{CASE_LINE}" stroke-width="2"/>',
         f'<rect x="-108" y="12" width="216" height="{METER_H - 24}" rx="16" fill="{FACE}"/>',
         f'<rect x="-84" y="26" width="168" height="60" rx="6" fill="{LCD}" stroke="#8a9a6a" stroke-width="1.5"/>']
    if shown:
        b.append(f'<text x="72" y="72" font-size="36" text-anchor="end" font-weight="700" fill="{LCD_INK}" '
                 f'font-family="{MONO}">{shown}</text>')
    # 目盛り
    for key, (ang, s) in DIAL.items():
        x, y = polar(ang, DIAL_R)
        if key == "CONT":
            b.append(text(x, y + 4, "·)))", 12, "middle", 700, WHITE))
            b.append(f'<path d="M{x - 9:.1f} {y + 8:.1f} l7 4.5 l-7 4.5 z M{x - 2:.1f} {y + 8:.1f} v9" stroke="{WHITE}" '
                     f'stroke-width="1.2" fill="{WHITE}"/>')
        else:
            tick = polar(ang, DIAL_R - 16)
            b.append(line(tick[0], tick[1], *polar(ang, DIAL_R - 22), "#8a8f98", 1.5))
            b.append(text(x, y + 3.5, s, 9.5, "middle", 700, "#ffcf8a" if key == "OFF" else WHITE))
    # まとまりの記号
    x, y = polar(66, 104)
    b += dc(x - 8, y + 5, "V")
    x, y = polar(125, 102)
    b.append(text(x - 2, y + 5, "V~", 13, "middle", 700, WHITE))
    x, y = polar(159, 104)
    b += dc(x - 8, y + 5, "A")
    x, y = polar(-66, 102)
    b.append(text(x, y + 5, "Ω", 15, "middle", 700, WHITE))
    # つまみ
    ang = DIAL[pos][0] if isinstance(pos, str) else pos
    cx, cy = DIAL_C
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#22262c" stroke="#5a6170" stroke-width="2"/>')
    tx, ty = polar(ang, 46)
    b.append(line(*polar(ang, -14), tx, ty, WHITE, 6))
    b.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="{CASE}"/>')
    # 端子
    for name, (x, y) in TERM.items():
        ring = "#d93a3a" if name != "COM" else "#8a8f98"
        b.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#111111" stroke="{ring}" stroke-width="3"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#5a6170"/>')
        b.append(text(x, y - 18, name, 10, "middle", 700, WHITE))
    return b


def probe(tx, ty, angle, color):
    """テスターの棒。先が (tx, ty)。angle=0 で先が上、90 で先が右（体は左へのびる）。後ろのはしの座標も返す"""
    body = [line(0, 0, 0, 26, METAL, 3),
            f'<rect x="-9" y="26" width="18" height="6" rx="2" fill="{color}"/>',
            f'<rect x="-6" y="32" width="12" height="80" rx="5" fill="{color}"/>',
            f'<rect x="-3" y="40" width="6" height="60" rx="3" fill="#ffffff" opacity=".15"/>']
    a = math.radians(angle)
    back = (tx - 112 * math.sin(a), ty + 112 * math.cos(a))
    return [f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({angle:.1f})">', *body, "</g>"], back


def cable(x1, y1, x2, y2, color, sag=70):
    return (f'<path d="M{x1:.1f} {y1:.1f} C{x1:.1f} {y1 + sag:.1f} {x2:.1f} {y2 + sag:.1f} {x2:.1f} {y2:.1f}" '
            f'stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round"/>')


def plug(x, y, color):
    """端子に差したプラグ"""
    return [f'<rect x="{x - 7:.1f}" y="{y - 4:.1f}" width="14" height="22" rx="3" fill="{color}"/>']


# ---------------------------------------------------------------- ジャンパーワイヤー
def male_end(x, y, direction, color):
    """オスのはし。(x, y) は線とのつなぎ目、direction は -1 で左向き・1 で右向き"""
    h0, h1 = sorted((x, x + direction * 34))
    p0, p1 = sorted((x + direction * 34, x + direction * 52))
    return [f'<rect x="{h0}" y="{y - 7}" width="{h1 - h0}" height="14" rx="2" fill="{HOUSING}"/>',
            f'<rect x="{p0}" y="{y - 2}" width="{p1 - p0}" height="4" fill="{METAL}"/>']


def female_end(x, y, direction, color):
    """メスのはし（中の穴を点線で見せる）"""
    h0, h1 = sorted((x, x + direction * 46))
    hole0, hole1 = sorted((x + direction * 16, x + direction * 46))
    return [f'<rect x="{h0}" y="{y - 8}" width="{h1 - h0}" height="16" rx="2" fill="{HOUSING}"/>',
            f'<rect x="{hole0}" y="{y - 3}" width="{hole1 - hole0}" height="6" fill="#5a6170" stroke="{METAL}" '
            f'stroke-width="1" stroke-dasharray="2 2"/>']


def breadboard_icon(x, y):
    b = [f'<rect x="{x}" y="{y - 26}" width="92" height="52" rx="5" fill="#f2efe6" stroke="#d6cfbd" stroke-width="2"/>']
    for i in range(4):
        for j in range(3):
            b.append(f'<rect x="{x + 14 + i * 20}" y="{y - 16 + j * 14}" width="4" height="4" fill="#9a927e"/>')
    return b


def module_icon(x, y, name, fill, side):
    """ピンが1本出た基板。side は、ピンが出る向き（-1 で左、1 で右）"""
    b = [f'<rect x="{x}" y="{y - 26}" width="92" height="52" rx="5" fill="{fill}"/>',
         text(x + 46, y + 4, name, 12, "middle", 700, WHITE)]
    px = x if side < 0 else x + 92
    p0, p1 = sorted((px, px + side * 30))
    b.append(f'<rect x="{p0}" y="{y - 2}" width="{p1 - p0}" height="4" fill="{METAL}"/>')
    b.append(f'<rect x="{min(px, px + side * 8)}" y="{y - 6}" width="8" height="12" fill="#222222"/>')
    return b


def jumper_types():
    b = []
    # オスとメスの拡大
    y = 78
    b.append(line(60, y, 140, y, VSYS, 4))
    b += male_end(140, y, 1, VSYS)
    b.append(text(70, y + 36, "オス", 15, "start", 700))
    b.append(text(70, y + 56, "先にピンが出ている。穴に差す", 12, "start", 400, SUB))
    b.append(line(420, y, 500, y, SIG, 4))
    b += female_end(500, y, 1, SIG)
    b.append(text(430, y + 36, "メス", 15, "start", 700))
    b.append(text(430, y + 56, "先が穴。ピンにかぶせる", 12, "start", 400, SUB))
    b.append(line(30, 150, 730, 150, "#e2dccb", 1.5))

    # 3つの種類
    rows = [("オス-オス", "male", "male", ("bb", None), ("bb", None), "ブレッドボードの穴どうし", "いちばんよく使う（7章の LED）"),
            ("オス-メス", "male", "female", ("bb", None), ("mod", "モジュール"), "ブレッドボードとモジュール", "付録H の AI カメラ"),
            ("メス-メス", "female", "female", ("mod", "ピコ"), ("mod", "モジュール"), "ピンどうしを直接", "ブレッドボードを使わない")]
    for k, (name, left, right, dev_l, dev_r, s1, s2) in enumerate(rows):
        y = 214 + k * 86
        b.append(text(30, y - 36, name, 13, "start", 700))
        # 左の先（オスはピンを穴に差し、メスはピンにかぶせる）
        x1, x2 = 150, 330
        if dev_l[0] == "bb":
            b += breadboard_icon(30, y)
        else:
            b += module_icon(x1 - 136, y, dev_l[1], PICO, 1)
        # 線
        color = (VSYS, SIG, "#2e7d32")[k]
        b.append(line(x1, y, x2, y, color, 4))
        b += (male_end if left == "male" else female_end)(x1, y, -1, color)
        b += (male_end if right == "male" else female_end)(x2, y, 1, color)
        # 右の先
        if dev_r[0] == "bb":
            b += breadboard_icon(360, y)
        else:
            b += module_icon(x2 + 50, y, dev_r[1], "#2f5fa8", -1)
        b.append(text(500, y - 2, s1, 12, "start", 700))
        b.append(text(500, y + 16, s2, 11, "start", 400, SUB))
    return svg(760, 430, "ジャンパーワイヤーの種類", b)


# ---------------------------------------------------------------- テスターの各部
def callout(x1, y1, x2, y2, title, sub):
    return [line(x1, y1, x2, y2, SUB, 1.2), f'<circle cx="{x1}" cy="{y1}" r="3" fill="{SUB}"/>',
            text(x2 + 8, y2 - 2, title, 13, "start", 700), text(x2 + 8, y2 + 15, sub, 11, "start", 400, SUB)]


def tester_parts():
    mx, my = 300, 46
    b = [f'<g transform="translate({mx} {my})">', *meter("V20", "3.30"), "</g>"]
    # 棒とコード（左に立てて置く。コードはテスターの下を回る）
    for name, color, tx, sag in (("COM", "#2b2f36", 70, 120), ("VΩmA", "#d93a3a", 118, 150)):
        tx_, ty_ = TERM[name]
        px, py = mx + tx_, my + ty_
        pr, back = probe(tx, 150, 0, color)
        b.append(cable(px, py, back[0], back[1], color, sag))
        b += plug(px, py, color)
        b += pr
    b.append(text(94, 132, "棒（テストリード）", 13, "middle", 700))
    # 名前
    b += callout(mx + 84, my + 56, 470, my + 56, "画面", "測った値が出る")
    ax, ay = mx + 42, my + 169                     # つまみの先（目盛りの字の間を通す）
    b += [line(ax, ay, mx + 136, ay, SUB, 1.2), f'<circle cx="{ax}" cy="{ay}" r="3" fill="{SUB}"/>']
    b += callout(mx + 136, ay, 470, ay, "ダイヤル", "測るもの（記号）と目盛りを選ぶ")[2:]
    b.append(line(mx + 136, ay, 470, ay, SUB, 1.2))
    b.append(text(478, my + 262, "端子（下の3つの穴）", 13, "start", 700))
    for k, (name, s) in enumerate((("COM", "黒い棒を差す（いつもここ）"), ("VΩmA", "赤い棒を差す（電圧・抵抗・導通）"),
                                   ("10A", "大きな電流用。この本では使わない"))):
        b.append(text(478, my + 288 + k * 22, name, 12, "start", 700))
        b.append(text(530, my + 288 + k * 22, s, 11, "start", 400, SUB))
    b.append(text(380, 492, "ダイヤルは、直流の電圧（V）の 20。ピコの 3.3V を測ったところ", 12, "middle", 400, SUB))
    return svg(760, 510, "テスター（デジタルマルチメーター）の各部", b)


# ---------------------------------------------------------------- 写真のテスター（UT33B）
U_CASE, U_CASE_LINE, U_FACE = "#d9412e", "#a8301f", "#2a303b"
U_LCD, U_LCD_LIT = "#c9d6a3", "#dcef7a"
U_W, U_H = 260, 400
U_C = (0, 214)                      # ダイヤルの中心（テスターの中の座標）
U_DOT, U_LABEL = 64, 82             # 点と目盛りの字の半径
# 位置: 名前 → (角度（上が 0、時計回り）, 目盛りの字, まとまり)。20 か所が 18° ずつ並ぶ
U_POS = {n: (k * 18, s, g) for k, (n, s, g) in enumerate([
    ("OFF", "OFF", ""), ("V200m", "200m", "V"), ("V2000m", "2000m", "V"), ("V20", "20", "V"), ("V200", "200", "V"),
    ("V500", "500", "V"), ("ACV500", "500", "ACV"), ("ACV200", "200", "ACV"),
    ("B1.5", "1.5V", "BAT"), ("B9", "9V", "BAT"), ("B12", "12V", "BAT"), ("DIODE", "", "DIODE"),
    ("A10", "10", "A"), ("A200m", "200m", "A"), ("A200u", "200µ", "A"),
    ("R200", "200", "R"), ("R2000", "2000", "R"), ("R20k", "20k", "R"), ("R200k", "200k", "R"), ("R20M", "20M", "R")])}
U_GROUP = {"V": "#f5b82e", "ACV": "#9aa0a6", "BAT": "#4cbf6a", "DIODE": "#ff8a5c", "A": "#5aa9f0", "R": "#c58af0"}
U_TERM = {"10A": (-74, 364), "VΩmA": (0, 364), "COM": (74, 364)}   # 写真の UT33B の並び（左から）


def arc(a1, a2, r, color, w, c=U_C):
    (x1, y1), (x2, y2) = polar(a1, r, c), polar(a2, r, c)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    return (f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def diode_mark(x, y, color=WHITE, s=1.0):
    """ダイオードの記号（▶|）。(x, y) が真ん中"""
    return [f'<path d="M{x - 7 * s:.1f} {y - 5 * s:.1f} L{x + 3 * s:.1f} {y:.1f} L{x - 7 * s:.1f} {y + 5 * s:.1f} Z" fill="{color}"/>',
            line(x + 3 * s, y - 6 * s, x + 3 * s, y + 6 * s, color, 1.8),
            line(x - 12 * s, y, x + 9 * s, y, color, 1.2)]


def battery_mark(x, y, color=WHITE):
    """電池の記号（長い線が ＋、短く太い線が −）"""
    return [line(x - 12, y, x - 3, y, color, 1.4), line(x - 3, y - 8, x - 3, y + 8, color, 1.6),
            line(x + 3, y - 4.5, x + 3, y + 4.5, color, 3.2), line(x + 3, y, x + 12, y, color, 1.4)]


def ut33b(pos="V20", shown="0.00", hold=False, lit=False, groups=True):
    """写真のテスター（UT33B）。上の真ん中が (0, 0)。pos は位置の名前か角度、shown は画面の字（"" で何も出ない）"""
    hw = U_W / 2
    b = [f'<rect x="{-hw}" y="0" width="{U_W}" height="{U_H}" rx="28" fill="{U_CASE}" stroke="{U_CASE_LINE}" stroke-width="2"/>',
         f'<rect x="{-hw + 12}" y="12" width="{U_W - 24}" height="{U_H - 24}" rx="20" fill="{U_FACE}"/>',
         f'<rect x="-90" y="24" width="180" height="72" rx="8" fill="#3a4150"/>',
         text(82, 36, "UT33B", 9, "end", 700, "#e8ebef"),
         f'<rect x="-82" y="41" width="164" height="48" rx="4" fill="{U_LCD_LIT if lit else U_LCD}"/>']
    if shown:                       # はみ出したときの "1" は左はしに出る
        x, anchor = (-70, "start") if shown == "1" else (74, "end")
        b.append(f'<text x="{x}" y="80" font-size="34" text-anchor="{anchor}" font-weight="700" fill="{LCD_INK}" '
                 f'font-family="{MONO}">{shown}</text>')
    if hold and shown:
        b.append(text(-74, 56, "H", 11, "start", 700, LCD_INK))
    # ボタン（左が HOLD、右がライト）
    b += [f'<rect x="-110" y="106" width="50" height="24" rx="12" fill="#f5a623"/>',
          text(-85, 122, "HOLD", 10, "middle", 700, WHITE),
          f'<rect x="60" y="106" width="50" height="24" rx="12" fill="#3f8fd8"/>',
          f'<circle cx="85" cy="118" r="4" fill="{WHITE}"/>']
    for k in range(8):
        a = k * 45
        b.append(line(*polar(a, 6.5, (85, 118)), *polar(a, 9.5, (85, 118)), WHITE, 1.4))
    # まとまりの色の帯
    if groups:
        span = {"V": (18, 90), "ACV": (108, 126), "BAT": (144, 180), "DIODE": (198, 198), "A": (216, 252), "R": (270, 342)}
        for g, (a1, a2) in span.items():
            b.append(arc(a1 - 6, a2 + 6, U_DOT, U_GROUP[g], 6))
    # 目盛り
    for key, (ang, s, g) in U_POS.items():
        x, y = polar(ang, U_DOT, U_C)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="{WHITE}"/>')
        lx, ly = polar(ang, U_LABEL, U_C)
        if key == "DIODE":
            b += diode_mark(lx, ly)
        else:
            b.append(text(lx, ly + 3.5, s, 10, "middle", 700, "#ffcf8a" if key == "OFF" else WHITE))
    # まとまりの記号
    x, y = polar(62, 104, U_C)
    b += dc(x - 6, y + 5, "V")
    x, y = polar(120, 106, U_C)
    b.append(text(x + 4, y + 5, "V~", 13, "middle", 700, WHITE))
    x, y = polar(165, 104, U_C)
    b += battery_mark(x + 8, y)
    x, y = polar(240, 108, U_C)
    b += dc(x - 14, y + 9, "A")
    x, y = polar(296, 104, U_C)
    b.append(text(x - 2, y + 5, "Ω", 15, "middle", 700, WHITE))
    # つまみ
    ang = U_POS[pos][0] if isinstance(pos, str) else pos
    cx, cy = U_C
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#1d2129" stroke="#4a5260" stroke-width="2"/>')
    b.append(line(*polar(ang, -34, U_C), *polar(ang, 44, U_C), "#3d4452", 18))
    b.append(line(*polar(ang, 6, U_C), *polar(ang, 46, U_C), WHITE, 3))
    # 端子
    for name, (x, y) in U_TERM.items():
        ring = "#8a8f98" if name == "COM" else "#d93a3a"
        b.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#111111" stroke="{ring}" stroke-width="3"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#5a6170"/>')
        b.append(text(x, y - 19, name, 10, "middle", 700, WHITE))
    return b


def tester_ut33b():
    mx, my, ms = 196, 46, 1.08
    b = [f'<g transform="translate({mx} {my}) scale({ms})">', *ut33b("V20", "0.00"), "</g>"]
    rows = [("V", "直流の電圧（V⎓）", "電池・ピコの 3.3V。ふだんは 20"),
            ("ACV", "交流の電圧（V~）", "この本では使わない"),
            ("BAT", "電池チェック（1.5V・9V・12V）", "電池の残り。単3は 1.5V"),
            ("DIODE", "ダイオード（▶|）", "LED の向き。ピーと鳴るブザーはない"),
            ("A", "直流の電流（A⎓）", "電池で何日動くかを調べる。10 は使わない"),
            ("R", "抵抗（Ω）", "抵抗の値。導通とショートは 200")]
    x0, y0 = 400, 74
    for k, (g, name, sub) in enumerate(rows):
        y = y0 + k * 46
        b.append(f'<rect x="{x0}" y="{y - 11}" width="16" height="16" rx="3" fill="{U_GROUP[g]}"/>')
        b.append(text(x0 + 26, y + 2, name, 13, "start", 700))
        b.append(text(x0 + 26, y + 20, sub, 11, "start", 400, SUB))
    y = y0 + 6 * 46 + 8
    b.append(line(x0, y - 22, 740, y - 22, "#e2dccb", 1.2))
    for k, (fill, name, sub) in enumerate((("#f5a623", "HOLD", "押すと数字が止まる（H が出る）。もう一度で戻る"),
                                           ("#3f8fd8", "ライト", "画面が明るくなる。もう一度で消える"))):
        yy = y + k * 46
        b.append(f'<rect x="{x0}" y="{yy - 11}" width="16" height="16" rx="8" fill="{fill}"/>')
        b.append(text(x0 + 26, yy + 2, name, 13, "start", 700))
        b.append(text(x0 + 26, yy + 20, sub, 11, "start", 400, SUB))
    yy = y + 2 * 46
    b.append(f'<circle cx="{x0 + 8}" cy="{yy - 3}" r="8" fill="#111111" stroke="#d93a3a" stroke-width="2.5"/>')
    b.append(text(x0 + 26, yy + 2, "端子（左から 10A・VΩmA・COM）", 13, "start", 700))
    b.append(text(x0 + 26, yy + 20, "赤い棒は真ん中の VΩmA、黒い棒は右の COM", 11, "start", 400, SUB))
    return svg(760, 500, "写真のテスター（UT33B）のダイヤルとボタン", b)


def main():
    (OUT / "jumper-types.svg").write_text(jumper_types())
    (OUT / "tester-parts.svg").write_text(tester_parts())
    (OUT / "tester-ut33b.svg").write_text(tester_ut33b())
    print("jumper-types.svg・tester-parts.svg・tester-ut33b.svg を作りました")


if __name__ == "__main__":
    main()
