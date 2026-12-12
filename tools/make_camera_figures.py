#!/usr/bin/env python3
"""ピコの教科書の付録H（カラス撃退のシステムを作る）の図を作る。

    python3 tools/make_camera_figures.py

- books/pico/images/aim-wiring.svg     首振り（サーボ2つ）と水（12V のポンプと電磁弁）と電源の配線
- books/pico/images/ai-wiring.svg      AI カメラ（Grove Vision AI V2）とピコの配線
- books/pico/images/mount.svg          ベランダの手すりへの付け方（横から見た図）
- books/pico/images/crow-size.svg      遠いカラスは、AI カメラの写真に何ドットで写るか
- books/pico/images/watt-wiring.svg    電気の量を測るときの、DC 電力計のつなぎ方
- books/pico/images/sd-wiring.svg      記録の microSD の差し込み口と、5V を測る線の配線
作り直したら python3 tools/translate_figures.py pico で英語の図も作り直す。
"""
import math

from make_xmas_figures import OUT, PICO, PIN, SUB, line, svg, text

POWER, GND, SCCB, SYNC, CLK, DATA = "#d93a3a", "#2b2f36", "#2e7d32", "#7b4fd6", "#e07b00", "#2f6fde"
ADC = "#e07b00"


# ---------------------------------------------------------------- 首振りと水
BOARD, TERM, WATER = "#2f5fa8", "#2e9e5b", "#bfe3f7"
V12, ORANGE, BROWN = "#e07b00", "#f08c00", "#8b5a2b"


def halo(d, color, w=3):
    """線の下に白いふちを描く（ほかの線の上を通るとき、どちらが上かわかるように）"""
    return [f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 5}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>']


def path_d(pts):
    return " ".join(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))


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
    """サーボ（DS3218）。上から信号（オレンジ）、下から赤と茶が出る。（部品, {色: 線の出口}）"""
    b = [f'<rect x="{x}" y="{y}" width="96" height="44" rx="5" fill="#1d3557"/>',
         f'<rect x="{x + 14}" y="{y - 8}" width="30" height="10" rx="3" fill="#1d3557"/>',
         f'<circle cx="{x + 29}" cy="{y - 10}" r="7" fill="#ffffff" stroke="#8a8f98" stroke-width="1.5"/>',
         text(x + 48, y + 27, name, 12, "middle", 700, "#ffffff")]
    return b, {"orange": (x + 70, y), "red": (x + 40, y + 44), "brown": (x + 56, y + 44)}


def buck(x, y, w=130, h=80):
    """降圧モジュール（5A）。左に OUT、右に IN（どちらも上が −、下が ＋）。（部品, 端子）"""
    t = {"OUT−": (x, y + 20), "OUT+": (x, y + 60), "IN−": (x + w, y + 20), "IN+": (x + w, y + 60)}
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BOARD}"/>',
         f'<circle cx="{x + 48}" cy="{y + 38}" r="17" fill="#2b2f36"/>',
         f'<rect x="{x + 76}" y="{y + 24}" width="18" height="24" rx="2" fill="#4a8fe0"/>',
         f'<circle cx="{x + 85}" cy="{y + 30}" r="4" fill="#e0c060"/>']
    for name, (tx, ty) in t.items():
        left = tx == x
        b.append(f'<circle cx="{tx}" cy="{ty}" r="5" fill="#c9ced6" stroke="#8a8f98" stroke-width="1.5"/>')
        b.append(text(tx + 10 if left else tx - 10, ty + 4, name, 11, "start" if left else "end", 700, "#ffffff"))
    b.append(text(x + w / 2, y + h + 16, "降圧モジュール（5A）", 12, "middle", 700))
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
    gy, vy, rx0, rx1 = 384, 414, 256, 540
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
    lm, lt = buck(560, 364)
    parts += lm
    dj, dt = dcjack(906, 400, plug_left=True)
    parts += dj
    T = {**pins, **{f"M:{k}": v for k, v in mt.items()}, **{f"M2:{k}": v for k, v in m2t.items()},
         **{f"L:{k}": v for k, v in lt.items()}, **{f"J:{k}": v for k, v in dt.items()},
         **{f"P:{k}": v for k, v in pe.items()}, **{f"V:{k}": v for k, v in ve.items()}}
    xg, xv = T["J:−"][0], T["J:+"][0]            # 12V の − と ＋ が上る x

    gb, vb = 358, 448      # サーボの茶と赤を、降圧モジュールの端子まで通す高さ（ブレッドボードの列は通さない）

    def to_buck(p, y, end):
        return [p, (p[0], y), (548, y), end]

    wires = [  # (手順, 色, 点の並び)
        ("out", GND, [T["L:OUT−"], (rx1, gy)]),
        ("out", POWER, [T["L:OUT+"], (rx1, T["L:OUT+"][1]), (rx1, vy)]),
        ("pico", GND, [pins["GND（38番）"], (470, 268), (470, gy)]),
        ("pico", POWER, [(496, 236), (510, 236), (510, vy)]),
        ("servo", ORANGE, [pins["GP6（9番）"], (e1["orange"][0], 100), e1["orange"]]),
        ("servo", ORANGE, [pins["GP7（10番）"], (e2["orange"][0], 140), e2["orange"]]),
        ("servo", POWER, to_buck(e1["red"], vb, T["L:OUT+"])), ("servo", BROWN, to_buck(e1["brown"], gb, T["L:OUT−"])),
        ("servo", POWER, [e2["red"], (e2["red"][0], vb)]), ("servo", BROWN, [e2["brown"], (e2["brown"][0], gb)]),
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
            ((xg, T["M2:VIN−"][1]), GND, "v12"), ((xv, T["M2:VIN+"][1]), V12, "v12"),
            ((e2["red"][0], vb), POWER, "servo"), ((e2["brown"][0], gb), BROWN, "servo")]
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
    # ピコと、ブレッドボードの下の列（− と ＋）
    b += [f'<rect x="30" y="50" width="170" height="130" rx="8" fill="{PICO}"/>', text(84, 122, "ピコ", 18, "middle", 700, "#ffffff"),
          '<rect x="30" y="206" width="180" height="22" rx="4" fill="#e6ebf5"/>', text(40, 221, "下の − の列（GND）", 12, "start", 700, GND),
          '<rect x="30" y="250" width="180" height="22" rx="4" fill="#fbe3e3"/>', text(40, 265, "下の ＋ の列（5V）", 12, "start", 700, POWER)]
    rows = [("GP12（16番）", "D4（SDA）", "#ffffff", "白", 90), ("GP13（17番）", "D5（SCL）", SCCB, "緑", 140),
            (None, "GND", GND, "黒", 217), (None, "5V", POWER, "赤", 261)]
    # AI カメラ（裏から見た図。XIAO 用の穴）
    ax = 500
    b += [f'<rect x="{ax}" y="40" width="240" height="262" rx="10" fill="#1f2a36"/>',
          f'<rect x="{ax + 16}" y="72" width="28" height="206" rx="4" fill="#3d4b5c"/>',
          text(ax + 16, 62, "XIAO 用の穴", 11, "start", 700, "#c9ced6"),
          text(ax + 165, 240, "AI カメラ（裏）", 13, "middle", 700, "#ffffff"),
          text(ax + 165, 258, "Grove Vision AI V2", 11, "middle", 400, "#c9ced6")]
    for name, ai, color, cname, y in rows:
        x0 = 206 if name else 200
        if name:
            b.append(text(190, y + 4, name, 12, "end", 700, "#ffffff"))
            b.append(f'<circle cx="200" cy="{y}" r="5" fill="{PIN}"/>')
        if color == "#ffffff":                     # 白い線は、ふちを付けて見えるように
            b.append(line(x0, y, ax + 30, y, "#8a8f98", 5))
        b.append(line(x0, y, ax + 30, y, color, 3))
        b.append(text(238, y - 8, cname, 12, "start", 700, SUB))
        b.append(f'<circle cx="{ax + 30}" cy="{y}" r="6" fill="{PIN}"/>')
        b.append(text(ax + 52, y + 4, ai, 12, "start", 700, "#ffffff"))
    # 4本は、1本の丸いケーブルの中
    b += ['<rect x="280" y="72" width="150" height="206" rx="16" fill="#3a3f47"/>',
          text(355, 170, "4芯のケーブル", 13, "middle", 700, "#ffffff"), text(355, 190, "（箱のグランドを通す）", 11, "middle", 400, "#c9ced6")]
    # Grove の口（使わない）と USB-C
    b += [f'<rect x="{ax + 170}" y="140" width="54" height="40" rx="4" fill="#ffffff" stroke="#8a8f98" stroke-width="2"/>',
          text(ax + 197, 165, "Grove", 11, "middle", 700),
          text(ax + 197, 198, "使わない（5V）", 11, "middle", 700, "#ff8a80"),
          f'<rect x="{ax + 140}" y="294" width="40" height="16" rx="6" fill="#8a8f98"/>',
          text(ax + 160, 328, "USB-C（PC とつなぐときだけ）", 12, "middle", 700)]
    return svg(780, 350, "AI カメラとピコの配線", b)


# ---------------------------------------------------------------- 手すりへの付け方
def gland(x, y, side=-1):
    """横の面のケーブルグランド。side は −1 で左の面・1 で右の面（x は面の場所）"""
    return [f'<rect x="{x - 12 if side < 0 else x}" y="{y - 7}" width="12" height="14" rx="3" fill="#15181d"/>',
            f'<rect x="{x - 17 if side < 0 else x + 12}" y="{y - 5}" width="5" height="10" rx="2" fill="#3a3f47"/>']


def gland_up(x, y):
    """箱の底のケーブルグランド（線は下から入る）。y は底"""
    return [f'<rect x="{x - 7}" y="{y}" width="14" height="12" rx="3" fill="#15181d"/>',
            f'<rect x="{x - 5}" y="{y + 12}" width="10" height="5" rx="2" fill="#3a3f47"/>']


def mount():
    tube, cable, metal, dark = "#8fb8d8", "#3a3f47", "#c9ced6", "#3a3f47"
    b = ['<g transform="translate(60 266)">']
    # 手すり（断面）とその柱、ベランダの床、部屋
    b += [f'<circle cx="69" cy="120" r="20" fill="{metal}" stroke="#8a8f98" stroke-width="2"/>',
          f'<rect x="62" y="140" width="14" height="300" fill="{metal}"/>',
          text(44, 92, "手すり", 13, "end", 700),
          '<rect x="-40" y="440" width="820" height="14" fill="#d6cfbd"/>',
          text(-40, 474, "← 外（下の階・道）", 12, "start", 700, "#c62828"),
          text(330, 474, "自分のベランダの中 →", 12, "middle", 700, "#2e7d32"),
          '<rect x="664" y="200" width="10" height="240" fill="#b9a98c"/>', text(690, 216, "部屋の中", 12, "start", 700, SUB)]
    # 保護管（PF管）: 手すりの柱とパイプに沿って、水の箱からピコの箱のすぐ下まで
    wx, wy, ww, wh = 180, 340, 190, 94
    bx, by, bw, bh = 152, -176, 190, 80       # ピコの箱
    under = by + bh
    pipe = f"M{wx} {wy + 30} L128 {wy + 30} Q104 {wy + 30} 104 {wy + 4} L104 -40"
    b += [f'<path d="{pipe}" stroke="#4b525c" stroke-width="20" fill="none" stroke-linejoin="round"/>',
          f'<path d="{pipe}" stroke="#9aa3ae" stroke-width="16" fill="none" stroke-dasharray="4 2"/>',
          '<path d="M104 -40 L104 -52" stroke="#15181d" stroke-width="20"/>']
    for y in (222, 270, 318):
        b.append(f'<rect x="58" y="{y}" width="60" height="5" rx="2" fill="#15181d"/>')
    b += [text(130, 262, "保護管（PF管）1本", 12, "start", 700),
          text(130, 279, "中に チューブ・12V・ポンプと電磁弁の線", 11, "start", 400, SUB)]
    # パイプ（上の端を、箱のうしろの面にサドルバンド2つで止める）とダブルクランプ
    b += [f'<rect x="128" y="{by + 6}" width="18" height="{176 - by - 6}" rx="3" fill="#e3e6ea" stroke="#8a8f98" stroke-width="1.5"/>']
    for y in (by + 18, by + 54):
        b += [f'<rect x="124" y="{y}" width="28" height="12" rx="3" fill="#8a8f98"/>', f'<rect x="{bx}" y="{y + 3}" width="12" height="6" fill="#5a606a"/>']
    b += [f'<rect x="94" y="-20" width="56" height="5" rx="2" fill="#15181d"/>',
          f'<rect x="40" y="96" width="58" height="12" rx="3" fill="{dark}"/>',
          f'<rect x="40" y="132" width="58" height="12" rx="3" fill="{dark}"/>',
          f'<rect x="90" y="96" width="64" height="48" rx="6" fill="{dark}"/>',
          '<circle cx="104" cy="120" r="7" fill="#5a606a"/>',
          '<rect x="154" y="113" width="22" height="14" rx="4" fill="#5a606a"/>',
          text(184, 118, "ダブルクランプ", 12, "start", 700),
          text(184, 134, "片方で手すり、片方でパイプを挟む", 11, "start", 400, SUB),
          text(116, by + 40, "サドルバンド2つ", 12, "end", 700),
          text(154, 172, "パイプ", 12, "start", 700)]
    # ピコの箱（中にブレッドボードなど）。ふたは上、線は底のグランドから。箱が首振りの屋根になる
    b += [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#eef1f5" stroke="#8a8f98" stroke-width="2"/>',
          f'<rect x="{bx - 4}" y="{by - 8}" width="{bw + 8}" height="14" rx="4" fill="#d5dae2" stroke="#8a8f98" stroke-width="1.5"/>',
          f'<rect x="{bx + 58}" y="{by + 44}" width="112" height="28" rx="3" fill="#f2efe6" stroke="#d6cfbd" stroke-width="1.5"/>',
          f'<rect x="{bx + 76}" y="{by + 50}" width="66" height="14" rx="3" fill="{PICO}"/>',
          text(bx + bw + 16, by + 30, "ピコの箱（防水）", 13, "start", 700), text(bx + bw + 16, by + 48, "下の首振りの屋根になる", 12, "start", 400, SUB)]
    # 雨（上からの雨は箱に当たる）
    for k in range(9):
        x = bx - 26 + k * 30
        b.append(f'<path d="M{x} {by - 38} L{x - 7} {by - 18}" stroke="#7fb2dc" stroke-width="2.5" stroke-linecap="round"/>')
    # 首振り（防水サーボ2つ）を逆さに吊るす。下に、ゴムのかたまり → AI カメラの箱 → ノズル
    cx = bx + bw / 2
    b += [f'<rect x="{cx - 34}" y="{under}" width="68" height="7" rx="2" fill="{metal}" stroke="#8a8f98" stroke-width="1.5"/>',
          f'<rect x="{cx - 26}" y="{under + 7}" width="52" height="28" rx="4" fill="#1d3557"/>',
          f'<rect x="{cx - 22}" y="{under + 35}" width="44" height="28" rx="4" fill="#26427a"/>',
          f'<rect x="{cx - 26}" y="{under + 63}" width="52" height="6" rx="2" fill="{metal}" stroke="#8a8f98" stroke-width="1.2"/>',
          f'<rect x="{cx - 14}" y="{under + 69}" width="30" height="12" fill="#2a2e34"/>']
    hy = under + 81                              # カメラの箱の上の面
    b += [f'<rect x="{cx - 22}" y="{hy}" width="46" height="54" rx="4" fill="#eef1f5" stroke="#8a8f98" stroke-width="2"/>',
          f'<rect x="{cx + 24}" y="{hy}" width="8" height="54" rx="2" fill="#bfe3f7" stroke="#8a8f98" stroke-width="1.5"/>',
          f'<rect x="{cx + 12}" y="{hy + 20}" width="12" height="14" rx="2" fill="#15181d"/>',
          f'<path d="M{cx + 24} {hy - 2} L{cx + 50} {hy + 2}" stroke="#3a3f47" stroke-width="4" stroke-linecap="round"/>',
          f'<path d="M{cx - 18} {hy + 61} L{cx + 46} {hy + 61}" stroke="#8a8f98" stroke-width="9" stroke-linecap="round"/>',
          f'<path d="M{cx + 46} {hy + 61} L{cx + 58} {hy + 61}" stroke="#8a8f98" stroke-width="5" stroke-linecap="round"/>']
    for x in (cx - 12, cx + 8):                   # 長い結束バンド
        b.append(f'<rect x="{x}" y="{hy - 20}" width="4" height="88" rx="2" fill="#15181d"/>')
    b += [text(cx + 44, under + 40, "首振り（防水サーボ2つ）を逆さに吊るす", 12, "start", 700),
          text(cx + 60, hy + 24, "AI カメラ（透明なふたの防水の箱）", 12, "start", 700, "#2f6fae"),
          text(cx + 2, hy + 86, "ノズル", 12, "middle", 700)]
    b += gland(cx - 22, hy + 40)
    # 水の出る向き（ベランダの中へ）
    for i in range(10):
        s = i / 10
        b.append(f'<circle cx="{cx + 72 + 300 * s:.1f}" cy="{hy + 61 - 14 * s + 150 * s * s:.1f}" r="{3.5 - 1.2 * s:.1f}" fill="#4aa3df"/>')
    # 水の箱（床。ポンプと電磁弁）とボトル
    b += [f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="6" fill="#eef1f5" stroke="#8a8f98" stroke-width="2"/>',
          f'<rect x="{wx - 4}" y="{wy - 6}" width="{ww + 8}" height="12" rx="4" fill="#d5dae2" stroke="#8a8f98" stroke-width="1.5"/>',
          f'<rect x="{wx + 104}" y="{wy + 40}" width="60" height="40" rx="6" fill="#3a3f47"/>', text(wx + 134, wy + 64, "ポンプ", 11, "middle", 700, "#ffffff"),
          f'<rect x="{wx + 34}" y="{wy + 46}" width="52" height="34" rx="5" fill="#c9a227"/>', text(wx + 60, wy + 67, "電磁弁", 11, "middle", 700),
          f'<rect x="{wx + 14}" y="{wy + wh - 4}" width="10" height="6" fill="#ffffff" stroke="#8a8f98" stroke-width="1"/>',
          text(wx + 98, wy - 14, "水の箱（防水）", 12, "middle", 700)]
    b += gland(wx + ww, wy + 34, 1) + gland(wx + ww, wy + 66, 1)
    b += bottle(450, 316)
    # 底のグランドへ下から入る線と、首振りの頭へ行くチューブ・ケーブル（首が動く分のゆるい輪）
    gx = bx + 24
    b += gland_up(gx, under)
    b += [f'<path d="M108 -52 C 112 -80 {gx} -40 {gx} {under + 17}" stroke="{cable}" stroke-width="5" fill="none"/>',
          f'<path d="M100 -52 C 100 -96 190 -70 180 10 C 178 40 196 {hy + 61} {cx - 18} {hy + 61}" stroke="{tube}" stroke-width="6" fill="none"/>',
          f'<path d="M{gx + 2} {under + 17} C {gx + 2} -30 190 {hy + 40} {cx - 39} {hy + 40}" stroke="{cable}" stroke-width="3.5" fill="none"/>',
          f'<path d="M{wx + ww + 17} {wy + 66} C 414 400 402 286 440 286 C 472 286 472 300 472 424" stroke="{tube}" stroke-width="6" fill="none"/>',
          f'<path d="M{wx + ww + 17} {wy + 34} C 402 374 390 262 460 262 C 570 262 600 410 720 410" stroke="{cable}" stroke-width="4" fill="none"/>',
          f'<rect x="706" y="398" width="54" height="26" rx="5" fill="#15181d"/>',
          text(734, 390, "AC アダプター", 11, "middle", 700), text(528, 276, "外へ出すのは 12V だけ", 12, "start", 700)]
    # 落下防止ワイヤー2本（手すりと箱のサドルバンド、箱の底と首振りの頭）
    wire = 'stroke="#c62828" stroke-width="2" stroke-dasharray="5 4" fill="none"'
    b += [f'<path d="M58 102 C 20 40 70 {by + 110} 126 {by + 62}" {wire}/>',
          f'<path d="M{cx + 30} {under + 8} C {cx + 46} {under + 20} {cx + 40} {under + 60} {cx + 24} {under + 66}" {wire}/>',
          text(34, -20, "落下防止", 11, "end", 700, "#c62828"), text(34, -6, "ワイヤー", 11, "end", 700, "#c62828")]
    b.append("</g>")
    return svg(860, 760, "手すりへの付け方（横から見た図）", b)


# ---------------------------------------------------------------- 遠さと写る大きさ
CROW_BODY = [(0, .23), (.10, .16), (.15, .09), (.22, .07), (.30, .11), (.38, .17), (.55, .20), (.75, .28), (1, .42), (.98, .47),
             (.74, .42), (.60, .46), (.45, .47), (.32, .42), (.22, .32), (.13, .25)]          # くちばしの先から尾の先までを 1 とする
CROW_LEGS = [[(.42, .44), (.45, .44), (.45, .60), (.42, .60)], [(.52, .44), (.55, .44), (.55, .60), (.52, .60)]]
CROW_CM, DEG_PER_DOT = 57, 0.225      # カラスの長さと、写真の1ドットの角度（62度のレンズ・192×192 の見積もり）


def inside(px, py, poly):
    hit = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def crow_dots(n):
    """長さ n ドットのカラスを、ます目 (列, 行, 濃さ 0〜1) にする"""
    out, k = [], 4
    for r in range(int(n * .62) + 1):
        for c in range(n):
            hit = sum(any(inside((c + (i + .5) / k) / n, (r + (j + .5) / k) / n, q) for q in [CROW_BODY, *CROW_LEGS])
                      for i in range(k) for j in range(k))
            if hit:
                out.append((c, r, hit / k / k))
    return out


def crow_size():
    b, sky = [], (214, 226, 236)
    def cell(x, y, a, size):
        rgb = [round(v + (28 - v) * a) for v in sky]
        return f'<rect x="{x:.2f}" y="{y:.2f}" width="{size + .15:.2f}" height="{size + .15:.2f}" fill="rgb({rgb[0]},{rgb[1]},{rgb[2]})"/>'
    for i, m in enumerate((3, 5, 7, 10)):
        n = round(2 * math.degrees(math.atan(CROW_CM / 200 / m)) / DEG_PER_DOT)
        dots, x = crow_dots(n), 22 + i * 208
        b += [text(x + 96, 62, f"{m}m 先", 15, "middle", 700),
              f'<rect x="{x}" y="74" width="192" height="192" fill="rgb{sky}"/>']
        b += [cell(x + 96 - n / 2 + c, 170 - n * .3 + r, a, 1) for c, r, a in dots]
        b.append(f'<rect x="{x}" y="74" width="192" height="192" fill="none" stroke="#8a8f98" stroke-width="1.5"/>')
        z = 160 / n                   # 下は、カラスが同じ大きさになるまで広げたところ
        b.append(f'<rect x="{x}" y="304" width="192" height="130" fill="rgb{sky}"/>')
        b += [cell(x + 16 + c * z, 320 + r * z, a, z) for c, r, a in dots]
        b.append(f'<rect x="{x}" y="304" width="192" height="130" fill="none" stroke="#8a8f98" stroke-width="1.5"/>')
        b.append(text(x + 96, 458, f"長さ 約{n}ドット", 14, "middle", 700, "#d93a3a" if n <= 16 else "#1f2328"))
    b += [text(22, 292, "下は、カラスの所を広げたもの", 13)]
    return svg(860, 476, "AI カメラが見る写真（192×192 ドット）に写るカラス", b)


def watt_wiring():
    """AC アダプター → 新しい DC ジャック → DC 電力計 → DC プラグ → 装置の DC ジャック"""
    y1, y2, red, black = 150, 190, "#d93a3a", "#2b2f36"          # ＋ と − の線の高さ
    def term(x, name, sub):                                       # ねじ端子の付いたジャック・プラグ
        return [f'<rect x="{x}" y="128" width="58" height="84" rx="5" fill="#2b2f36"/>',
                *[f'<circle cx="{x + 29}" cy="{y}" r="10" fill="#c9ced6" stroke="#8a8f98" stroke-width="1.5"/>' for y in (y1, y2)],
                text(x + 29, y1 + 5, "+", 15, "middle", 700), text(x + 29, y2 + 5, "−", 15, "middle", 700),
                text(x + 29, 234, name, 13, "middle", 700), text(x + 29, 252, sub, 11, "middle", 400, SUB)]
    b = ['<rect x="24" y="128" width="84" height="84" rx="8" fill="#3a3f47"/>', text(66, 166, "AC", 14, "middle", 700, "#ffffff"),
         text(66, 186, "12V 5A", 12, "middle", 700, "#ffffff"), text(66, 234, "AC アダプター", 13, "middle", 700),
         line(108, 170, 168, 170, "#3a3f47", 6), '<rect x="150" y="160" width="24" height="20" rx="3" fill="#15181d"/>']
    b += [line(203, y1, 318, y1, red, 5), line(203, y2, 318, y2, black, 5),
          line(542, y1, 657, y1, red, 5), line(542, y2, 657, y2, black, 5)]
    b += term(174, "DC ジャック", "新しく足す") + term(628, "DC プラグ", "新しく足す")
    b += ['<rect x="318" y="96" width="224" height="148" rx="12" fill="#2f5fa8"/>',
          '<rect x="346" y="122" width="168" height="72" rx="5" fill="#c9d6a3" stroke="#8a9a6a" stroke-width="1.5"/>',
          text(358, 152, "0.17A", 17, "start", 700), text(502, 152, "12.03V", 17, "end", 700),
          text(358, 182, "2.0W", 17, "start", 700), text(502, 182, "6.0Wh", 17, "end", 700, "#d93a3a"),
          f'<rect x="440" y="164" width="70" height="25" rx="4" fill="none" stroke="#d93a3a" stroke-width="2"/>',
          text(430, 224, "DC 電力計", 14, "middle", 700, "#ffffff"),
          text(260, 136, "SOURCE", 13, "middle", 700), text(600, 136, "LOAD", 13, "middle", 700),
          text(430, 84, "3時間たったら、Wh を読む", 13, "middle", 700, "#d93a3a")]
    b += ['<rect x="686" y="160" width="20" height="20" rx="3" fill="#8a8f98"/>', line(706, 170, 734, 170, "#8a8f98", 2),
          '<path d="M728 163 L740 170 L728 177 z" fill="#8a8f98"/>',
          '<rect x="744" y="128" width="92" height="84" rx="8" fill="#e8ebef" stroke="#8a8f98" stroke-width="1.5"/>',
          text(790, 166, "装置の", 13, "middle", 700), text(790, 184, "DC ジャック", 13, "middle", 700)]
    return svg(860, 276, "電力計を、AC アダプターと装置の間にはさむ", b)


# ---------------------------------------------------------------- 記録（microSD と 5V を測る線）
def sd_layout():
    """microSD の差し込み口と、5V を測る抵抗の配線図の部品と線。動画（make_camera_videos.py）でも使う。
    (部品, 線 [(手順の名前, 色, 点の並び)], 足す物 {名前: [svg]}, つなぎ目 [((x, y), 色, 手順の名前)]) を返す。
    手順の名前: power（3V3・GND）、spi（信号4本）、adc（10kΩ 2本と GP27）"""
    px, mx = 230, 580                    # ピコの右の辺、差し込み口の足の x
    y_of = {k: 92 + 28 * (k - 1) for k in range(1, 11)}      # 差し込み口の ①〜⑩ の高さ
    marks = "①②③④⑤⑥⑦⑧⑨⑩"
    # (ピコのピン, 差し込み口の番号, 差し込み口の名前, 色, 線の上の字, 手順)
    rows = [("GP17（22番）", 2, "CD/DAT3", DATA, "CS", "spi"), ("GP19（25番）", 3, "CMD", DATA, "MOSI", "spi"),
            ("3V3（36番）", 4, "VDD", POWER, "3.3V", "power"), ("GP18（24番）", 5, "CLK", DATA, "SCK", "spi"),
            ("GND（23番）", 6, "VSS", GND, "GND", "power"), ("GP16（21番）", 7, "DAT0", DATA, "MISO", "spi")]
    y27, yg, yv = 330, 404, 436           # GP27、下の − の列、下の ＋ の列
    parts = [f'<rect x="30" y="64" width="{px - 30}" height="300" rx="8" fill="{PICO}"/>',
             text(84, 226, "ピコ", 18, "middle", 700, "#ffffff"),
             f'<rect x="{mx - 20}" y="64" width="250" height="306" rx="10" fill="#1d3557"/>',
             f'<rect x="{mx + 110}" y="150" width="104" height="124" rx="6" fill="#c9ced6"/>',
             f'<rect x="{mx + 124}" y="162" width="76" height="84" rx="3" fill="#3a3f47"/>',
             text(mx + 162, 294, "microSD の", 12, "middle", 700, "#ffffff"),
             text(mx + 162, 310, "差し込み口", 12, "middle", 700, "#ffffff"),
             text(mx + 162, 328, "AE-MICRO-SD-DIP", 10, "middle", 400, "#c9d3e0"),
             text(mx + 105, 390, "①⑧⑨⑩ はつながない", 12, "middle", 700, SUB)]
    used = {k for _, k, *_ in rows}
    names = {1: "DAT2", 8: "DAT1", 9: "検出", 10: "検出"}
    for k, y in y_of.items():
        on = k in used
        parts += [f'<circle cx="{mx}" cy="{y}" r="{5 if on else 4}" fill="{PIN if on else "#5a6b80"}"/>',
                  text(mx + 12, y + 4, f"{marks[k - 1]} " + (next(n for _, kk, n, *_ in rows if kk == k) if on else names[k]),
                       12, "start", 700 if on else 400, "#ffffff" if on else "#8a9bb0")]
    wires, dots = [], []
    for pin, k, _, color, label, step in rows:
        y = y_of[k]
        parts += [text(px - 10, y + 4, pin, 12, "end", 700, "#ffffff"), f'<circle cx="{px}" cy="{y}" r="5" fill="{PIN}"/>']
        wires.append((step, color, [(px + 6, y), (mx - 6, y)]))
    labels = {"power": [], "spi": []}
    for _, k, _, color, label, step in rows:
        labels[step].append(text(400, y_of[k] - 7, label, 11, "middle", 700, SUB))
    # 5V を 10kΩ 2本で半分にして GP27 へ（＋ の列 → R → GP27 → R → − の列）
    parts += [text(px - 10, y27 + 4, "GP27（32番）", 12, "end", 700, "#ffffff"), f'<circle cx="{px}" cy="{y27}" r="5" fill="{PIN}"/>',
              f'<rect x="30" y="{yg - 11}" width="440" height="22" rx="4" fill="#e6ebf5"/>',
              text(40, yg + 5, "下の − の列（GND）", 12, "start", 700, GND),
              f'<rect x="30" y="{yv - 11}" width="440" height="22" rx="4" fill="#fbe3e3"/>',
              text(40, yv + 5, "下の ＋ の列（5V）", 12, "start", 700, POWER)]
    xa, xb = 330, 400                     # 2本の抵抗の x（GND へ・5V へ）
    wires += [("adc", ADC, [(px + 6, y27), (xb, y27)]),
              ("adc", ADC, [(xa, y27), (xa, y27 + 14)]), ("adc", GND, [(xa, yg - 22), (xa, yg)]),
              ("adc", ADC, [(xb, y27), (xb, y27 + 14)]), ("adc", POWER, [(xb, yv - 40), (xb, yv)])]
    dots += [((xa, y27), ADC, "adc"), ((xa, yg), GND, "adc"), ((xb, yv), POWER, "adc")]

    def resistor(x, y1, y2):              # 縦の 10kΩ（茶・黒・橙）
        return ([f'<rect x="{x - 7}" y="{y1}" width="14" height="{y2 - y1}" rx="6" fill="#e9d8b4" stroke="#b9a37a"/>'] +
                [f'<rect x="{x - 7}" y="{y1 + 8 + j * 7}" width="14" height="3" fill="{c}"/>'
                 for j, c in enumerate(("#8b4513", "#222222", "#f08c00"))])
    extra = {"labels_power": labels["power"], "labels_spi": labels["spi"],
             "resistors": resistor(xa, y27 + 14, yg - 22) + resistor(xb, y27 + 14, yv - 40) +
                          [text(xa - 12, y27 + 36, "10kΩ", 11, "end", 700), text(xb + 12, y27 + 36, "10kΩ", 11, "start", 700),
                           text(xb + 14, yv - 50, "− の列をまたぐ", 10, "start", 400, SUB)]}
    return parts, wires, extra, dots


def sd_wiring():
    parts, wires, extra, dots = sd_layout()
    b = list(parts)
    for _, color, pts in wires:
        b += halo(path_d(pts), color)
    for (x, y), color, _ in dots:
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
    for v in extra.values():
        b += v
    return svg(840, 470, "microSD と、5V を測る線の配線", b)


def main():
    figs = {"aim-wiring": aim_wiring, "ai-wiring": ai_wiring, "mount": mount, "crow-size": crow_size, "watt-wiring": watt_wiring,
            "sd-wiring": sd_wiring}
    for name, make in figs.items():
        (OUT / f"{name}.svg").write_text(make())
    print("・".join(f"{n}.svg" for n in figs), "を作りました")


if __name__ == "__main__":
    main()
