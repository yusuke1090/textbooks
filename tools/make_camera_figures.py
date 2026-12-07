#!/usr/bin/env python3
"""ピコの教科書の付録H（カラス撃退のシステムを作る）の図を作る。

    python3 tools/make_camera_figures.py

- books/pico/images/camera-wiring.svg  OV7670（18ピン）とピコの配線
- books/pico/images/aim-wiring.svg     首振り（サーボ2つ）と水（12V のポンプと電磁弁）と電源の配線
- books/pico/images/ai-wiring.svg      AI カメラ（Grove Vision AI V2）とピコの配線
- books/pico/images/mount.svg          ベランダの手すりへの付け方（横から見た図）
作り直したら python3 tools/translate_figures.py pico で英語の図も作り直す。
"""
from make_xmas_figures import OUT, PICO, PIN, SUB, line, svg, text

POWER, GND, SCCB, SYNC, CLK, DATA = "#d93a3a", "#2b2f36", "#2e7d32", "#7b4fd6", "#e07b00", "#2f6fde"
# カメラの基板の印字（アリエクの 18ピンの基板）。図と動画は印字で書き、本当の名前は小さく添える
BOARD_NAME = {"GND": "DGND", "SIOC": "SCL", "SIOD": "SDA", "VSYNC": "VS", "HREF": "HS", "PCLK": "PLK",
              "XCLK": "XLK", "RESET": "RET"}

# (カメラのピン, ピコのピン, 色)。上から、カメラの基板の並びに近い順
ROWS = [("3.3V", "3V3（36番）", POWER), ("GND", "GND（38番）", GND),
        ("SIOC", "GP13（17番）", SCCB), ("SIOD", "GP12（16番）", SCCB),
        ("VSYNC", "GP2（4番）", SYNC), ("HREF", "GP3（5番）", SYNC), ("PCLK", "GP4（6番）", SYNC),
        ("XCLK", "GP5（7番）", CLK)] + \
       [(f"D{k}", f"GP{14 + k}（{p}番）", DATA) for k, p in enumerate([19, 20, 21, 22, 24, 25, 26, 27])]
GROUPS = [(0, "電源"), (2, "設定（I2C と同じ）"), (4, "合図"), (7, "時計"), (8, "データ 8本")]


def wiring():
    b = []
    y0, dy = 76, 24
    ys = [y0 + i * dy for i in range(len(ROWS) + 2)]   # 最後の2行は RESET と PWDN
    px, cx = 200, 560                                  # ピコの右の辺、カメラの左の辺
    b.append(f'<rect x="30" y="{y0 - 22}" width="{px - 30}" height="{ys[15] - y0 + 44}" rx="8" fill="{PICO}"/>')
    b.append(text(70, (y0 + ys[15]) / 2 + 6, "ピコ", 18, "middle", 700, "#ffffff"))
    b.append(f'<rect x="{cx}" y="{y0 - 22}" width="210" height="{ys[17] - y0 + 44}" rx="8" fill="#1d3557"/>')
    lens_y = (y0 + ys[17]) / 2
    b.append(f'<circle cx="{cx + 160}" cy="{lens_y}" r="30" fill="#0b1320" stroke="#8a8f98" stroke-width="4"/>')
    b.append(f'<circle cx="{cx + 160}" cy="{lens_y}" r="11" fill="#2a4a7a"/>')
    b.append(text(cx + 160, lens_y + 54, "OV7670", 13, "middle", 700, "#ffffff"))
    for (cam, pico, color), y in zip(ROWS, ys):
        b.append(text(px - 10, y + 4, pico, 12, "end", 700, "#ffffff"))
        b.append(f'<circle cx="{px}" cy="{y}" r="5" fill="{PIN}"/>')
        b.append(line(px + 6, y, cx - 6, y, color))
    for (cam, _, _), y in zip(ROWS + [("RESET", "", ""), ("PWDN", "", "")], ys):
        b.append(f'<circle cx="{cx}" cy="{y}" r="5" fill="{PIN}"/>')
        b.append(text(cx + 12, y + 4, BOARD_NAME.get(cam, cam), 12, "start", 700, "#ffffff"))   # 基板の印字
        if cam in BOARD_NAME:
            b.append(text(cx + 56, y + 4, cam, 10, "start", 400, "#9fb3cc"))                # 本当の名前
    # RESET は 3.3V へ、PWDN は GND へ
    for i, row, color, x in ((16, 0, POWER, 236), (17, 1, GND, 252)):
        b.append(line(cx - 6, ys[i], x, ys[i], color))
        b.append(line(x, ys[i], x, ys[row], color))
        b.append(f'<circle cx="{x}" cy="{ys[row]}" r="4" fill="{color}"/>')
    for i, label in GROUPS:
        b.append(text(400, ys[i] - 6, label, 11, "middle", 700, ROWS[i][2]))
    return svg(800, ys[17] + 40, "カメラ（OV7670・18ピン）とピコの配線", b)


# ---------------------------------------------------------------- 首振りと水
BOARD, TERM, WATER = "#2f5fa8", "#2e9e5b", "#bfe3f7"
V12, ORANGE, BROWN = "#e07b00", "#f08c00", "#8b5a2b"


def halo(d, color, w=3):
    """線の下に白いふちを描く（ほかの線の上を通るとき、どちらが上かわかるように）"""
    return [f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 5}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>']


def path_d(pts):
    return " ".join(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))


def polyline(pts, color, w=3):
    return f'<path d="{path_d(pts)}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'


def mosfet(x, y, w=160, h=190, flip=False, name=None, left=None, right=None, chips=None):
    """MOSFET モジュール（D4184 など）。左が信号と GND、右がネジの端子（flip なら上が OUT、下が VIN）。
    name は左下に2行で書く名前、left・right は端子の高さ、chips は MOSFET のチップ [(x, y, 幅, 高さ)]（どれも左上から）。
    （部品, 端子の場所 {名前: (x, y)}）を返す"""
    if right is None:
        right = {"OUT+": 35, "OUT−": 65, "VIN+": 120, "VIN−": 150} if flip else {"VIN+": 35, "VIN−": 65, "OUT+": 120, "OUT−": 150}
    left = left or {"信号": 60, "GND": 110}
    t = {k: (x, y + v) for k, v in left.items()} | {k: (x + w, y + v) for k, v in right.items()}
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BOARD}"/>']
    for cx, cy, cw, ch in chips or [(w / 2 - 26 + k * 30, 70, 22, 30) for k in range(2)]:     # MOSFET のチップ
        b.append(f'<rect x="{x + cx}" y="{y + cy}" width="{cw}" height="{ch}" rx="2" fill="#15181d"/>')
    for k, (tx, ty) in t.items():
        at_left = tx == x
        bx = tx if at_left else tx - 22
        b.append(f'<rect x="{bx}" y="{ty - 12}" width="22" height="24" fill="{TERM}"/>')
        b.append(f'<circle cx="{bx + 11}" cy="{ty}" r="6" fill="#c9ced6" stroke="#8a8f98" stroke-width="1.5"/>')
        b.append(text(tx + 28 if at_left else tx - 28, ty + 4, k, 12, "start" if at_left else "end", 700, "#ffffff"))
    if name or flip:      # 名前は左下に2行で
        n1, n2 = name or ("MOSFET", "モジュール")
        b += [text(x + 10, y + h - 30, n1, 12, "start", 700, "#ffffff"), text(x + 10, y + h - 14, n2, 12, "start", 700, "#ffffff")]
    else:
        b.append(text(x + w / 2, y + h - 14, "MOSFET モジュール", 12, "middle", 700, "#ffffff"))
    return b, t


def diode(x, y1, y2, color="#15181d"):
    """縦に置いたダイオード。足は y1（帯のある側）から y2"""
    my = (y1 + y2) / 2
    return [line(x, y1, x, y2, "#8a8f98", 2),
            f'<rect x="{x - 6}" y="{my - 11}" width="12" height="22" rx="3" fill="{color}"/>',
            f'<rect x="{x - 6}" y="{my - 11}" width="12" height="5" fill="#c9ced6"/>']


def diode_h(x1, x2, y, color="#15181d"):
    """横に置いたダイオード。帯は x1 の側"""
    mx = (x1 + x2) / 2
    return [line(x1, y, x2, y, "#8a8f98", 2),
            f'<rect x="{mx - 11}" y="{y - 6}" width="22" height="12" rx="3" fill="{color}"/>',
            f'<rect x="{mx - 11}" y="{y - 6}" width="5" height="12" fill="#c9ced6"/>']


def servo(x, y, name):
    """サーボ（MG90S）。上から信号（オレンジ）、下から赤と茶が出る。（部品, {色: 線の出口}）"""
    b = [f'<rect x="{x}" y="{y}" width="96" height="44" rx="5" fill="#1d3557"/>',
         f'<rect x="{x + 14}" y="{y - 8}" width="30" height="10" rx="3" fill="#1d3557"/>',
         f'<circle cx="{x + 29}" cy="{y - 10}" r="7" fill="#ffffff" stroke="#8a8f98" stroke-width="1.5"/>',
         text(x + 48, y + 27, name, 12, "middle", 700, "#ffffff")]
    return b, {"orange": (x + 70, y), "red": (x + 40, y + 44), "brown": (x + 56, y + 44)}


def lm2596(x, y, w=130, h=80):
    """降圧モジュール（LM2596）。左に OUT、右に IN（どちらも上が −、下が ＋）。（部品, 端子）"""
    t = {"OUT−": (x, y + 20), "OUT+": (x, y + 60), "IN−": (x + w, y + 20), "IN+": (x + w, y + 60)}
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BOARD}"/>',
         f'<circle cx="{x + 48}" cy="{y + 38}" r="17" fill="#2b2f36"/>',
         f'<rect x="{x + 76}" y="{y + 24}" width="18" height="24" rx="2" fill="#4a8fe0"/>',
         f'<circle cx="{x + 85}" cy="{y + 30}" r="4" fill="#e0c060"/>']
    for name, (tx, ty) in t.items():
        left = tx == x
        b.append(f'<circle cx="{tx}" cy="{ty}" r="5" fill="#c9ced6" stroke="#8a8f98" stroke-width="1.5"/>')
        b.append(text(tx + 10 if left else tx - 10, ty + 4, name, 11, "start" if left else "end", 700, "#ffffff"))
    b.append(text(x + w / 2, y + h + 16, "降圧モジュール（LM2596）", 12, "middle", 700))
    return b, t


def dcjack(x, y, plug_left=False):
    """DC ジャックのねじ端子。左のねじが −、右が ＋（上から線をつなぐ）。下から AC アダプターのプラグ。
    plug_left なら、プラグと名前を左に出す"""
    t = {"−": (x + 14, y), "+": (x + 46, y)}
    b = [f'<rect x="{x}" y="{y}" width="60" height="34" rx="4" fill="#2b2f36"/>',
         f'<rect x="{x + 22}" y="{y + 34}" width="16" height="14" fill="#3a3f47"/>']
    if plug_left:
        b += [f'<path d="M{x + 30} {y + 48} Q{x + 30} {y + 62} {x + 10} {y + 62} L{x - 20} {y + 62}" stroke="#3a3f47" stroke-width="5" fill="none"/>',
              text(x - 24, y + 66, "AC アダプター 12V", 12, "end", 700),
              text(x - 8, y + 22, "DC ジャック", 11, "end", 700)]
    else:
        b += [f'<path d="M{x + 30} {y + 48} Q{x + 30} {y + 62} {x + 50} {y + 62} L{x + 80} {y + 62}" stroke="#3a3f47" stroke-width="5" fill="none"/>',
              text(x + 84, y + 66, "AC アダプター 12V", 12, "start", 700),
              text(x + 64, y + 22, "DC ジャック", 11, "start", 700)]
    for k, (tx, ty) in t.items():
        b.append(f'<circle cx="{tx}" cy="{ty + 12}" r="6" fill="#c9ced6" stroke="#8a8f98" stroke-width="1.5"/>')
        b.append(text(tx, ty + 30, k, 13, "middle", 700, "#ffffff"))
    return b, {k: (tx, ty + 12) for k, (tx, ty) in t.items()}


def capacitor(x, y1, y2):
    """電解コンデンサ（縦）。上の足が ＋"""
    my = (y1 + y2) / 2
    return [line(x - 5, y1, x - 5, my - 10, "#8a8f98", 2), line(x + 5, my + 10, x + 5, y2, "#8a8f98", 2),
            f'<rect x="{x - 12}" y="{my - 12}" width="24" height="24" rx="5" fill="#26427a"/>',
            f'<rect x="{x + 4}" y="{my - 12}" width="6" height="24" fill="#c9ced6"/>']


def pump12(x, y):
    """12V のダイヤフラムポンプ。左に ＋ と − の線、右に2本の口（上が吸う口、下が出す口）"""
    b = [f'<rect x="{x}" y="{y}" width="70" height="54" rx="8" fill="#3a3f47"/>',
         f'<rect x="{x + 70}" y="{y + 10}" width="14" height="8" fill="#c9ced6"/>',
         f'<rect x="{x + 70}" y="{y + 36}" width="14" height="8" fill="#c9ced6"/>',
         text(x + 35, y + 31, "ポンプ", 12, "middle", 700, "#ffffff")]
    return b, {"+": (x, y + 15), "−": (x, y + 45), "in": (x + 84, y + 14), "out": (x + 84, y + 40)}


def valve(x, y):
    """12V の電磁弁（ふだんは閉じる）。左がコイル（＋ と − の端子）、右が真鍮の本体（上から入り、右下へ出る）"""
    b = [f'<rect x="{x}" y="{y}" width="50" height="50" rx="5" fill="#3a3f47"/>',
         text(x + 25, y + 30, "電磁弁", 11, "middle", 700, "#ffffff"),
         f'<rect x="{x + 50}" y="{y - 16}" width="22" height="82" rx="4" fill="#c9a227"/>',
         f'<rect x="{x + 56}" y="{y - 26}" width="10" height="10" fill="#c9ced6"/>',
         f'<rect x="{x + 72}" y="{y + 48}" width="10" height="10" fill="#c9ced6"/>',
         f'<path d="M{x + 61} {y - 8} L{x + 61} {y + 53} L{x + 66} {y + 53}" stroke="#ffffff" stroke-width="2" fill="none"/>',
         f'<path d="M{x + 64} {y + 49} L{x + 69} {y + 53} L{x + 64} {y + 57} Z" fill="#ffffff"/>']
    t = {"+": (x, y + 12), "−": (x, y + 38)}
    for tx, ty in t.values():
        b.append(f'<rect x="{tx - 6}" y="{ty - 5}" width="6" height="10" fill="#c9ced6"/>')
    return b, t | {"in": (x + 61, y - 26), "out": (x + 82, y + 53)}


def bottle(x, y):
    """2L のペットボトル（水入り）"""
    return [f'<path d="M{x + 14} {y} L{x + 30} {y} L{x + 30} {y + 12} Q{x + 44} {y + 22} {x + 44} {y + 40} L{x + 44} {y + 118} '
            f'Q{x + 44} {y + 124} {x + 38} {y + 124} L{x + 6} {y + 124} Q{x} {y + 124} {x} {y + 118} L{x} {y + 40} '
            f'Q{x} {y + 22} {x + 14} {y + 12} Z" fill="#ffffff" stroke="#8a8f98" stroke-width="2"/>',
            f'<path d="M{x + 2} {y + 50} L{x + 42} {y + 50} L{x + 42} {y + 118} Q{x + 42} {y + 122} {x + 38} {y + 122} '
            f'L{x + 6} {y + 122} Q{x + 2} {y + 122} {x + 2} {y + 118} Z" fill="{WATER}"/>']


def aim_layout():
    """首振りと水の配線の、部品と線。動画でも使う。
    返すもの: parts（首振りの部品）, water（水の部品: MOSFET モジュール2つ・ポンプ・電磁弁・ボトル）,
    wires（[(手順の名前, 色, 点の並び)]。"in" は 5V に合わせるときにつなぐ線）, extra（手順で現れる部品 {名前: [svg]}）,
    dots（[(場所, 色, 手順の名前)]）"""
    parts = []
    # ピコ（左に GP6・GP7、右に GP22・GND・GP26・VSYS・GND）
    px0, px1 = 260, 430
    parts += [f'<rect x="{px0}" y="52" width="{px1 - px0}" height="236" rx="8" fill="{PICO}"/>',
              text(306, 190, "ピコ", 18, "middle", 700, "#ffffff")]
    pins = {"GP6（9番）": (px0, 100), "GP7（10番）": (px0, 140), "GP22（29番）": (px1, 90), "GND（28番）": (px1, 140),
            "GP26（31番）": (px1, 214), "VSYS（39番）": (px1, 236), "GND（38番）": (px1, 268)}
    for name, (x, y) in pins.items():
        left = x == px0
        parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{PIN}"/>')
        parts.append(text(x + 9 if left else x - 9, y + 4, name, 11, "start" if left else "end", 700, "#ffffff"))
    # サーボ2つ（左下）
    s1, e1 = servo(40, 286, "左右のサーボ")
    s2, e2 = servo(170, 286, "上下のサーボ")
    parts += s1 + s2
    # ブレッドボードの下の − の列（GND）と ＋ の列（5V）
    gy, vy, rx0, rx1 = 384, 414, 24, 540
    parts += [f'<rect x="{rx0}" y="{gy - 7}" width="{rx1 - rx0}" height="14" rx="4" fill="#e6ebf5"/>',
              f'<rect x="{rx0}" y="{vy - 7}" width="{rx1 - rx0}" height="14" rx="4" fill="#fbe3e3"/>',
              text(372, gy - 11, "− の列（GND）", 11, "start", 700, GND),
              text(372, vy + 22, "＋ の列（5V）", 11, "start", 700, POWER)]
    # MOSFET モジュール2つ（ポンプは上が VIN・下が OUT、電磁弁は上が OUT・下が VIN）・ポンプ・電磁弁・ボトル
    m, mt = mosfet(480, 30, 140, 176, name=("ポンプの", "MOSFET"))
    m2, m2t = mosfet(540, 216, 140, 136, name=("電磁弁の", "MOSFET"), left={"信号": 36, "GND": 76},
                     right={"OUT+": 22, "OUT−": 48, "VIN+": 88, "VIN−": 114}, chips=[(58, 50, 20, 28)])
    pp, pe = pump12(700, 135)
    vv, ve = valve(730, 226)
    water = m + m2 + pp + vv + bottle(830, 112)
    # 降圧モジュールと DC ジャック（右下）
    lm, lt = lm2596(560, 364)
    parts += lm
    dj, dt = dcjack(906, 400, plug_left=True)
    parts += dj
    T = {**pins, **{f"M:{k}": v for k, v in mt.items()}, **{f"M2:{k}": v for k, v in m2t.items()},
         **{f"L:{k}": v for k, v in lt.items()}, **{f"J:{k}": v for k, v in dt.items()},
         **{f"P:{k}": v for k, v in pe.items()}, **{f"V:{k}": v for k, v in ve.items()}}
    xg, xv = T["J:−"][0], T["J:+"][0]            # 12V の − と ＋ が上る x

    def drop(p, y):
        return [p, (p[0], y)]

    wires = [  # (手順, 色, 点の並び)
        ("out", GND, [T["L:OUT−"], (rx1, gy)]),
        ("out", POWER, [T["L:OUT+"], (rx1, T["L:OUT+"][1]), (rx1, vy)]),
        ("pico", GND, [pins["GND（38番）"], (470, 268), (470, gy)]),
        ("pico", POWER, [(496, 236), (510, 236), (510, vy)]),
        ("servo", ORANGE, [pins["GP6（9番）"], (e1["orange"][0], 100), e1["orange"]]),
        ("servo", ORANGE, [pins["GP7（10番）"], (e2["orange"][0], 140), e2["orange"]]),
        ("servo", POWER, drop(e1["red"], vy)), ("servo", BROWN, drop(e1["brown"], gy)),
        ("servo", POWER, drop(e2["red"], vy)), ("servo", BROWN, drop(e2["brown"], gy)),
        ("mosfet", DATA, [pins["GP22（29番）"], T["M:信号"]]),
        ("mosfet", GND, [pins["GND（28番）"], T["M:GND"]]),
        ("mosfet", DATA, [pins["GP26（31番）"], (526, 214), (526, T["M2:信号"][1]), T["M2:信号"]]),
        ("mosfet", GND, [T["M2:GND"], (526, T["M2:GND"][1]), (526, gy)]),
        ("v12", V12, [T["J:+"], (xv, T["M:VIN+"][1]), T["M:VIN+"]]),
        ("v12", GND, [T["J:−"], (xg, T["M:VIN−"][1]), T["M:VIN−"]]),
        ("v12", V12, [T["M2:VIN+"], (xv, T["M2:VIN+"][1])]),
        ("v12", GND, [T["M2:VIN−"], (xg, T["M2:VIN−"][1])]),
        ("in", GND, [T["L:IN−"], (xg, T["L:IN−"][1]), T["J:−"]]),
        ("in", V12, [T["L:IN+"], (720, T["L:IN+"][1]), (720, 350), (xv, 350), T["J:+"]]),
        ("pump", POWER, [T["M:OUT+"], T["P:+"]]),
        ("pump", GND, [T["M:OUT−"], T["P:−"]]),
        ("pump", POWER, [T["M2:OUT+"], T["V:+"]]),
        ("pump", GND, [T["M2:OUT−"], T["V:−"]]),
    ]
    tube = 'stroke="#8fb8d8" stroke-width="7" fill="none" stroke-linecap="round"'
    (ix, iy), (ox, oy), (vix, viy), (vox, voy) = pe["in"], pe["out"], ve["in"], ve["out"]
    extra = {
        "cap": capacitor(300, gy, vy) + [text(316, gy + 19, "470µF", 11, "start", 700, SUB)],
        "diode": [line(px1 + 6, 236, 450, 236, POWER, 3)] + diode_h(450, 496, 236) +
                 [text(473, 256, "1N5819", 11, "middle", 700, SUB)],
        "pdiode": diode(660, T["M:OUT+"][1], T["M:OUT−"][1]) + [text(660, T["M:OUT−"][1] + 26, "1N4007", 11, "middle", 700, SUB)] +
                  diode(705, T["M2:OUT+"][1], T["M2:OUT−"][1]) + [text(705, T["M2:OUT−"][1] + 26, "1N4007", 11, "middle", 700, SUB)],
        "tube": [f'<path d="M{ix} {iy} C{ix + 40} {iy} 852 112 852 226" {tube}/>',               # ボトル → ポンプ
                 f'<path d="M{ox} {oy} C{ox + 24} {oy} {vix} {viy - 22} {vix} {viy}" {tube}/>',     # ポンプ → 電磁弁
                 f'<path d="M{vox} {voy} L{vox + 26} {voy}" {tube}/>',                                 # 電磁弁 → ノズル
                 f'<path d="M{vox + 30} {voy - 9} L{vox + 42} {voy} L{vox + 30} {voy + 9} Z" fill="#8fb8d8"/>',
                 text(vox + 48, voy + 5, "ノズルへ", 12, "start", 700),
                 text(852, 254, "水", 12, "middle", 700, "#2f6fae")],
    }
    dots = [((xg, T["L:IN−"][1]), GND, "in"), ((xv, 350), V12, "in"),
            ((xg, T["M2:VIN−"][1]), GND, "v12"), ((xv, T["M2:VIN+"][1]), V12, "v12")]
    return parts, water, wires, extra, dots


def aim_wiring():
    parts, water, wires, extra, dots = aim_layout()
    b = ['<g transform="translate(0 20)">'] + parts + water
    for _, color, pts in wires:
        b += halo(path_d(pts), color)
    for (x, y), color, _ in dots:
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
    for v in extra.values():
        b += v
    b.append("</g>")
    return svg(980, 500, "首振りと水の配線", b)


# ---------------------------------------------------------------- AI カメラ
def ai_wiring():
    b = []
    # ピコ
    b += [f'<rect x="30" y="60" width="170" height="210" rx="8" fill="{PICO}"/>', text(80, 172, "ピコ", 18, "middle", 700, "#ffffff")]
    rows = [("GP12（16番）", "D4（SDA）", SCCB, 110), ("GP13（17番）", "D5（SCL）", SYNC, 160), ("GND（38番）", "GND", GND, 220)]
    # AI カメラ（裏から見た図。XIAO 用の穴）
    ax = 460
    b += [f'<rect x="{ax}" y="50" width="240" height="250" rx="10" fill="#1f2a36"/>',
          text(ax + 120, 80, "AI カメラ（裏）", 13, "middle", 700, "#ffffff"),
          text(ax + 120, 98, "Grove Vision AI V2", 11, "middle", 400, "#c9ced6"),
          f'<rect x="{ax + 16}" y="96" width="28" height="140" rx="4" fill="#3d4b5c"/>',
          text(ax + 30, 254, "XIAO 用の穴", 11, "middle", 700, "#c9ced6")]
    for name, ai, color, y in rows:
        b.append(text(190, y + 4, name, 12, "end", 700, "#ffffff"))
        b.append(f'<circle cx="200" cy="{y}" r="5" fill="{PIN}"/>')
        b.append(line(206, y, ax + 30, y, color))
        b.append(f'<circle cx="{ax + 30}" cy="{y}" r="6" fill="{PIN}"/>')
        b.append(text(ax + 44, y + 4, ai, 12, "start", 700, "#ffffff"))
    # Grove の口（使わない）と USB-C
    b += [f'<rect x="{ax + 170}" y="130" width="54" height="40" rx="4" fill="#ffffff" stroke="#8a8f98" stroke-width="2"/>',
          text(ax + 197, 155, "Grove", 11, "middle", 700),
          text(ax + 197, 188, "使わない（5V）", 11, "middle", 700, "#ff8a80"),
          f'<rect x="{ax + 100}" y="292" width="40" height="16" rx="6" fill="#8a8f98"/>',
          f'<path d="M{ax + 120} 308 L{ax + 120} 340" stroke="#3a3f47" stroke-width="6"/>',
          text(ax + 132, 336, "USB-C（電源）", 12, "start", 700)]
    return svg(760, 360, "AI カメラとピコの配線", b)


# ---------------------------------------------------------------- 手すりへの付け方
def mount():
    b = ['<g transform="translate(40 80)">']
    # 手すり（断面）とその柱、ベランダの床
    b += ['<circle cx="69" cy="120" r="20" fill="#c9ced6" stroke="#8a8f98" stroke-width="2"/>',
          '<rect x="62" y="140" width="14" height="300" fill="#c9ced6"/>',
          text(69, 80, "手すり", 13, "middle", 700),
          '<rect x="-20" y="440" width="760" height="14" fill="#d6cfbd"/>',
          text(690, 434, "ベランダの床", 12, "end", 700, SUB),
          text(-20, 474, "← 外（下の階・道）", 12, "start", 700, "#c62828"),
          text(420, 474, "自分のベランダの中 →", 12, "middle", 700, "#2e7d32")]
    # スーパークランプ
    b += ['<rect x="40" y="96" width="58" height="12" rx="3" fill="#3a3f47"/>',
          '<rect x="40" y="132" width="58" height="12" rx="3" fill="#3a3f47"/>',
          '<rect x="92" y="96" width="12" height="48" rx="3" fill="#3a3f47"/>',
          '<rect x="104" y="114" width="26" height="12" rx="3" fill="#3a3f47"/>',
          text(90, 166, "スーパークランプ", 12, "start", 700)]
    # 自由雲台
    b += ['<rect x="130" y="110" width="22" height="20" rx="3" fill="#5a606a"/>',
          '<circle cx="164" cy="120" r="13" fill="#5a606a"/>',
          '<rect x="174" y="114" width="16" height="12" fill="#5a606a"/>',
          text(160, 96, "自由雲台", 12, "middle", 700)]
    # 箱（中にブレッドボードなど。前にカメラの窓）
    bx, by, bw, bh = 190, 70, 170, 100
    b += [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#eef1f5" stroke="#8a8f98" stroke-width="2"/>',
          f'<rect x="{bx + 14}" y="{by + 40}" width="90" height="44" rx="3" fill="#f2efe6" stroke="#d6cfbd" stroke-width="1.5"/>',
          f'<rect x="{bx + 30}" y="{by + 50}" width="58" height="22" rx="3" fill="{PICO}"/>',
          f'<rect x="{bx + bw - 6}" y="{by + 30}" width="8" height="30" fill="#bfe3f7"/>',
          f'<rect x="{bx + bw - 26}" y="{by + 33}" width="18" height="24" rx="3" fill="#1d3557"/>',
          text(bx + bw / 2, by + bh + 18, "箱（ふたが上）", 12, "middle", 700),
          text(bx + bw + 12, by + 50, "カメラの窓", 11, "start", 700, "#2f6fae")]
    # 首振りの台とノズル（ふたの上）
    b += [f'<rect x="{bx + 60}" y="{by - 34}" width="40" height="34" rx="4" fill="#1d3557"/>',
          f'<rect x="{bx + 64}" y="{by - 62}" width="32" height="28" rx="4" fill="#26427a"/>',
          f'<path d="M{bx + 96} {by - 50} L{bx + 150} {by - 58}" stroke="#8a8f98" stroke-width="6" stroke-linecap="round"/>',
          text(bx + 106, by - 12, "首振りの台", 12, "start", 700),
          text(bx + 156, by - 66, "ノズル", 12, "start", 700)]
    # 水の出る向き（ベランダの中へ）
    for i in range(10):
        s = i / 10
        x = bx + 156 + 260 * s
        y = by - 58 - 50 * s + 200 * s * s
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.5 - 1.2 * s:.1f}" fill="#4aa3df"/>')
    # 落下防止ワイヤー（手すりの柱と箱）
    b.append(f'<path d="M76 210 C 120 250 {bx + 10} 240 {bx + 20} {by + bh}" stroke="#c62828" stroke-width="2" stroke-dasharray="5 4" fill="none"/>')
    b.append(text(150, 262, "落下防止ワイヤー", 11, "middle", 700, "#c62828"))
    # ポンプとボトル（床）とチューブ
    b += bottle(560, 316)
    b += ['<rect x="470" y="396" width="60" height="44" rx="6" fill="#3a3f47"/>', text(500, 422, "ポンプ", 11, "middle", 700, "#ffffff"),
          '<path d="M530 426 C 560 426 560 430 582 430" stroke="#8fb8d8" stroke-width="5" fill="none"/>',
          '<path d="M470 406 C 420 396 420 300 84 300 L84 150" stroke="#8fb8d8" stroke-width="5" fill="none"/>',
          f'<path d="M84 150 C 84 40 {bx + 100} 0 {bx + 100} {by - 50}" stroke="#8fb8d8" stroke-width="5" fill="none"/>',
          text(300, 292, "チューブ（手すりに結束バンドで止める）", 11, "middle", 700, "#2f6fae")]
    b.append("</g>")
    return svg(800, 580, "手すりへの付け方（横から見た図）", b)


def main():
    figs = {"camera-wiring": wiring, "aim-wiring": aim_wiring, "ai-wiring": ai_wiring, "mount": mount}
    for name, make in figs.items():
        (OUT / f"{name}.svg").write_text(make())
    print("・".join(f"{n}.svg" for n in figs), "を作りました")


if __name__ == "__main__":
    main()
