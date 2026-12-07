#!/usr/bin/env python3
"""ピコの教科書の付録H（カラス撃退のシステムを作る）の動画を作る（使い方は tools/video.py）。

    .venv/bin/python tools/make_camera_videos.py [名前 …]                # 動画を作る
    .venv/bin/python tools/make_camera_videos.py --still フォルダ 名前 5 20   # その秒のコマを PNG にして見る

- camera-wiring  カメラ（OV7670・18ピン）とピコを、4回に分けて1回ごとに確かめながらつなぐ
- servo-wiring   首振り（サーボ2つ）と 5V の配線と、A でサーボが回るまで
- pump-wiring    水（12V のポンプと電磁弁・MOSFET モジュール2つ）の配線と、f で水を出すまで

ブレッドボードは make_breadboard_figures.py と同じ（ピコは USB を右にして 11〜30列）。
"""
import sys

from make_breadboard_figures import X, ROW, MARK, board, pico, col_of
from make_xmas_figures import PIN
from make_camera_figures import BOARD_NAME, aim_layout, path_d
from video import Steps, frame, group, draw_path, render, text, INK

S, OX, OY = 0.7, 281, 27                 # ブレッドボードの図を縮めて、右に置く


def at(x, y):
    """ブレッドボードの図の座標 → 画面の座標"""
    return OX + S * x, OY + S * y


def hole(col, row):
    return at(X(col), ROW[row])


POWER, GND, SCCB, SYNC, CLK, DATA = "#d93a3a", "#2b2f36", "#2e7d32", "#7b4fd6", "#e07b00", "#2f6fde"

# カメラのピンの並び（2列×9本。左の列, 右の列）
HEADER = [("3.3V", "GND"), ("SIOC", "SIOD"), ("VSYNC", "HREF"), ("PCLK", "XCLK"), ("D7", "D6"),
          ("D5", "D4"), ("D3", "D2"), ("D1", "D0"), ("RESET", "PWDN")]
# カメラのピン → (ピコの物理ピン, ブレッドボードの段, 色)
DEST = {"3.3V": (36, "j", POWER), "GND": (38, "j", GND), "SIOC": (17, "a", SCCB), "SIOD": (16, "a", SCCB),
        "VSYNC": (4, "a", SYNC), "HREF": (5, "a", SYNC), "PCLK": (6, "a", SYNC), "XCLK": (7, "a", CLK),
        "D0": (19, "a", DATA), "D1": (20, "a", DATA), "D2": (21, "j", DATA), "D3": (22, "j", DATA),
        "D4": (24, "j", DATA), "D5": (25, "j", DATA), "D6": (26, "j", DATA), "D7": (27, "j", DATA),
        "RESET": (36, "i", POWER), "PWDN": (38, "i", GND)}

CAM_X, CAM_Y, CAM_W, CAM_H = 14, 66, 240, 262
PX_L, PX_R = 170, 196                    # ピンの列の x
ROW0, ROW_DY = 92, 27                    # 1段目のピンの y と間隔
LENS = (76, 168)

# 線の通り道。カメラを出たら、縦の位置 XV で上か下へ曲がり、ブレッドボードの上（TOP）か下（BOTTOM）の道を通って穴へ。
# 上の道は外側から、下の道も外側から並べる（右の穴へ行く線ほど外側。穴の近くで交わらない）
TOP = ["VSYNC", "HREF", "PCLK", "XCLK", "SIOD", "SIOC", "D0", "D1"]
BOTTOM = ["PWDN", "GND", "RESET", "3.3V", "D7", "D6", "D5", "D4", "D3", "D2"]
LANE = {n: 12 + 6 * k for k, n in enumerate(TOP)} | {n: 396 - 5.6 * k for k, n in enumerate(BOTTOM)}
# 縦の位置の順番（左から）。交わる数が少なくなるように選んだ
XV = {n: 266 + 11 * k for k, n in enumerate(["RESET", "PWDN", "VSYNC", "HREF", "SIOD", "SIOC", "PCLK", "XCLK", "D0",
                                             "D3", "D7", "D5", "D4", "D6", "GND", "D2", "D1", "3.3V"])}


def cam_pin(name):
    for r, pair in enumerate(HEADER):
        if name in pair:
            return (PX_L if pair[0] == name else PX_R), ROW0 + r * ROW_DY
    raise KeyError(name)


def camera(active=()):
    """カメラの基板（レンズは左、ピンは右に2列×9本）。active は目立たせるピンの名前"""
    b = [f'<rect x="{CAM_X}" y="{CAM_Y}" width="{CAM_W}" height="{CAM_H}" rx="10" fill="#1d3557"/>',
         f'<circle cx="{LENS[0]}" cy="{LENS[1]}" r="44" fill="#2b2f36"/>',
         f'<circle cx="{LENS[0]}" cy="{LENS[1]}" r="32" fill="#0b1320" stroke="#8a8f98" stroke-width="4"/>',
         f'<circle cx="{LENS[0]}" cy="{LENS[1]}" r="12" fill="#2a4a7a"/>',
         f'<circle cx="{LENS[0] - 8}" cy="{LENS[1] - 9}" r="4" fill="#ffffff" opacity=".5"/>',
         text(LENS[0], LENS[1] + 70, "OV7670", 14, "middle", 700, "#ffffff")]
    for r, (left, right) in enumerate(HEADER):
        y = ROW0 + r * ROW_DY
        for name, x in ((left, PX_L), (right, PX_R)):
            if name in active:
                b.append(f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{MARK}" stroke-width="3"/>')
            b.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{PIN}"/>')
        for name, x, anchor in ((left, PX_L - 13, "end"), (right, PX_R + 13, "start")):
            on = name in active
            b.append(text(x, y + 4.5, BOARD_NAME.get(name, name), 12.5 if on else 11, anchor, 700, MARK if on else "#c9d6e8"))
    return b


def housing(name):
    """ワイヤーのメス（カメラのピンにかぶせる黒い四角）"""
    x, y = cam_pin(name)
    return f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" rx="2" fill="#111418" stroke="#4a515c" stroke-width="1"/>'


def rounded(pts, r=7):
    """折れ線の角を丸くした path"""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
        l1, l2 = max(abs(x1 - x0), abs(y1 - y0)), max(abs(x2 - x1), abs(y2 - y1))
        k = min(r, l1 / 2, l2 / 2)
        ax, ay = x1 - (x1 - x0) / l1 * k, y1 - (y1 - y0) / l1 * k
        bx, by = x1 + (x2 - x1) / l2 * k, y1 + (y2 - y1) / l2 * k
        d += f" L{ax:.1f} {ay:.1f} Q{x1:.1f} {y1:.1f} {bx:.1f} {by:.1f}"
    return d + f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"


def wire_points(name):
    x1, y1 = cam_pin(name)
    pin, row, _ = DEST[name]
    x2, y2 = hole(col_of(pin), row)
    gap = 17 if x1 == PX_L else 10               # ピンの段の間を通って、右へ出る（左の列は右の列のピンの下を通る）
    pts = [(x1, y1), (x1 + 8, y1 + gap), (XV[name], y1 + gap), (XV[name], LANE[name])]
    if row == "i":                                # i の段は、j の穴の線と重ならないように左から入る
        return pts + [(x2 - 7, LANE[name]), (x2 - 7, y2), (x2, y2)]
    return pts + [(x2, LANE[name]), (x2, y2)]


def wire(name, p, dim=False):
    """カメラのピンからブレッドボードの穴まで、p（0〜1）だけ描く。返すのは（線, 両はし）"""
    if p <= 0:
        return [], []
    color = DEST[name][2]
    pin, row, _ = DEST[name]
    x2, y2 = hole(col_of(pin), row)
    lines = draw_path(rounded(wire_points(name)), color, p, 3)
    ends = [housing(name)]
    if p >= 1:
        ends.append(f'<rect x="{x2 - 3.5:.1f}" y="{y2 - 3.5:.1f}" width="7" height="7" rx="1.5" fill="{color}" stroke="#ffffff" stroke-width="1"/>')
    if dim:
        lines = group(lines, opacity=0.3)
    return lines, ends


def pin_numbers(pins):
    """ピコの上に、いま使うピンの番号を出す"""
    b = []
    for pin in pins:
        x, _ = at(X(col_of(pin)), 0)
        if pin <= 20:
            y = at(0, ROW["c"])[1] + 17
        else:
            y = at(0, ROW["h"])[1] - 9
        b.append(text(x, y, str(pin), 10, "middle", 700, "#ffffff"))
    return b


def usb_plug(ux):
    """ピコの USB に差すケーブル。ux だけ右に離れる（0 で差さっている）"""
    x, y = at(X(30) + 30, (ROW["c"] + ROW["h"]) / 2)
    x += ux
    return [f'<rect x="{x:.1f}" y="{y - 8:.1f}" width="26" height="16" rx="2" fill="#3a3f47"/>',
            f'<line x1="{x + 26:.1f}" y1="{y:.1f}" x2="{x + 300:.1f}" y2="{y:.1f}" stroke="#3a3f47" stroke-width="6"/>']


def monitor(lines, x=470, y=66, w=316):
    """右上に出す、ピコの出力の窓。lines は [(字, 色), …]"""
    h = 32 + 21 * len(lines)
    b = [f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="8" fill="#000000" opacity=".15"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#1e2228"/>',
         text(x + 12, y + 19, "Serial Monitor", 11, "start", 700, "#9aa1ab")]
    for i, (s, color) in enumerate(lines):
        b.append(text(x + 12, y + 41 + 21 * i, s, 12.5, "start", 700, color).replace("<text ", '<text xml:space="preserve" ', 1))
    return b


def hand(p):
    """レンズをふさぐ手。p=0 で左下に離れている、p=1 でレンズの上"""
    dx, dy = -(1 - p) * 200, (1 - p) * 140
    skin, edge = "#f1c7a5", "#d9a77f"
    x, y = LENS[0] - 6 + dx, LENS[1] + dy
    b = [f'<rect x="{x - 26 + 18 * k}" y="{y - 70 + abs(k - 1.5) * 9}" width="16" height="64" rx="8" fill="{skin}" stroke="{edge}" stroke-width="1.5"/>'
         for k in range(4)]
    b.append(f'<ellipse cx="{x + 4}" cy="{y + 10}" rx="44" ry="40" fill="{skin}" stroke="{edge}" stroke-width="1.5"/>')
    b.append(f'<rect x="{x - 26}" y="{y + 30}" width="58" height="120" rx="20" fill="{skin}" stroke="{edge}" stroke-width="1.5"/>')
    return group(b, opacity=min(1.0, p * 3))


# ---------------------------------------------------------------- 配線
# 4回に分けてつなぎ、1回ごとに確かめる。(手順の番号, 線の名前, 次の線を始めるまでの秒)
WIRE_STEPS = [(1, ["3.3V", "GND", "RESET", "PWDN"], 0.9), (2, ["XCLK", "PCLK"], 0.9), (4, ["SIOC", "SIOD"], 0.9),
              (6, ["VSYNC", "HREF"], 0.9), (8, ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"], 0.55)]
CHECKS = {3, 5, 7, 9}                             # USB をつないで確かめる手順
GREEN, WHITE, ORANGE_T, GRAY = "#7ee787", "#e6edf3", "#ffb454", "#9aa1ab"


def camera_wiring():
    st = Steps([("カメラとピコを、4回に分けて、1回ごとに確かめながらつなぐ", 3.5),
                ("① 電源: 3.3V・RET → 36番の列、DGND・PWDN → 38番の列（USB は外す）", 5.5),
                ("① 時計: XLK → 7番（GP5）、PLK → 6番（GP4）", 3.5),
                ("USB をつなぎ、PLK が動くか数えるプログラムで確かめる", 5.5),
                ("② SCL → 17番（GP13）、SDA → 16番（GP12）", 4),
                ("カメラを探すプログラムを書き込む。「カメラ: OV7670」と出れば成功", 5.5),
                ("③ VS → 4番（GP2）、HS → 5番（GP3）", 4),
                ("USB を差し直すと、写真が撮れる（データの線がまだないので明るさ 0）", 5),
                ("④ データ: D0〜D7 → 19・20・21・22・24・25・26・27番（GP14〜GP21）", 7),
                ("レンズを手でふさいで、明るさの数が小さくなれば成功", 6)])

    def f(t):
        i = st.index(t)
        lines, ends, cols, active, nums = [], [], [], [], []
        for step, names, gap in WIRE_STEPS:
            for k, name in enumerate(names):
                p = st.p(t, step, 1.0, k * gap) if i >= step else 0.0
                ln, en = wire(name, p, dim=step < i and i not in CHECKS)
                lines += ln
                ends += en
                if i == step:
                    pin, row, _ = DEST[name]
                    cols.append((col_of(pin), "top" if row in "ab" else "bottom"))
                    active.append(name)
                    nums.append(pin)
        b = []
        b += group(board(cols) + pico([], name_dx=60, name_dy=6), extra=f" translate({OX} {OY}) scale({S})")
        b += pin_numbers(sorted(set(nums)))
        # USB: 線を差すときは外し、確かめるときに差す
        if i in CHECKS:
            ux = 60 * (1 - st.p(t, i, 0.8))
        elif i == 0:
            ux = 0
        else:
            ux = 60 if i - 1 not in CHECKS and i != 1 else 60 * st.p(t, i, 0.8)
        b += usb_plug(ux)
        b += camera(active)
        b += lines + ends
        if i == 1:                                # 最初の線のときだけ、メスとオスの説明
            q = st.p(t, 1, 0.5, 1.2)
            x2, y2 = hole(col_of(36), "j")
            halo = '<text stroke="#ffffff" stroke-width="5" paint-order="stroke" '     # 線の上でも読めるように白いふち
            b += group([text(CAM_X + CAM_W, CAM_Y - 12, "メス → カメラのピン", 13, "end", 700, INK),
                        text(x2 - 24, y2 + 4, "オス → 同じ縦の列の穴", 13, "end", 700, INK).replace("<text ", halo, 1)], opacity=q)
        if i in CHECKS:
            def at(d):
                return st.p(t, i, 0.3, d) > 0
            ml = []
            if i == 3:
                if at(1.6):
                    ml.append(("PLK が変わった回数 66670", WHITE))
                if at(2.4):
                    ml.append(("→ カメラに電気と時計が届いている", GREEN))
            elif i == 5:
                if at(1.6):
                    ml.append(("カメラ: OV7670", GREEN))
                if at(2.6):
                    ml.append(("撮れなかった", GRAY))
            elif i == 7:
                if at(1.4):
                    ml.append(("カメラ: OV7670", GREEN))
                if at(2.4):
                    ml.append(("320×240 の写真 153600 バイト  明るさ 0", WHITE))
            else:
                if at(1.4):
                    ml.append(("カメラ: OV7670", GREEN))
                if at(2.2):
                    ml.append(("320×240 の写真 153600 バイト  明るさ 93", WHITE))
                if at(3.6):
                    ml.append(("320×240 の写真 153600 バイト  明るさ 6", ORANGE_T))
            if ml:
                b += monitor(ml)
        if i == 9:
            b += hand(st.p(t, 9, 1.0, 2.4))
        return frame(b, st.caption(t))
    return f, st.duration


# ---------------------------------------------------------------- 首振りと水の配線
AS, AX, AY = 0.8, 8, 10                  # 配線図（make_camera_figures.aim_layout）を縮めて置く
DONE = 0.35                              # 前の手順でつないだ物の濃さ
SERVO_STEP = {"out": 2, "pico": 3, "servo": 4}
SERVO_EXTRA = {"cap": 2, "diode": 3}
PUMP_STEP = {"mosfet": 2, "v12": 3, "pump": 4}
PUMP_EXTRA = {"pdiode": 4, "tube": 5}
HORNS = ((69, 276), (199, 276))          # サーボの軸（make_camera_figures.servo の白い丸）


def arm(cx, cy, deg):
    """サーボの軸に付いた白い腕。deg は真上から右回りの角度"""
    import math
    r = math.radians(deg)
    x, y = cx + 22 * math.sin(r), cy - 22 * math.cos(r)
    return [f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
            f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#8a8f98" stroke-width="1.5" stroke-linecap="round"/>',
            f'<circle cx="{cx}" cy="{cy}" r="3" fill="#8a8f98"/>']


def wires_at(st, t, wires, step_of, faded_until):
    """step_of にある線を、その手順で引く。faded_until より前の手順で引いた線は薄くする"""
    i = st.index(t)
    b, count = [], {}
    for name, color, pts in wires:
        if name not in step_of:
            continue
        step = step_of[name]
        k = count.get(name, 0)
        count[name] = k + 1
        if i < step:
            continue
        q = st.p(t, step, 0.9, 0.55 * k)
        d = path_d(pts)
        w = draw_path(d, "#ffffff", q, 8) + draw_path(d, color, q, 3)
        b += group(w, opacity=DONE) if step < i < faded_until else w
    return b


def extras_at(st, t, extra, extra_at, faded_until):
    i = st.index(t)
    b = []
    for name, step in extra_at.items():
        if i < step:
            continue
        q = st.p(t, step, 0.5, 1.6 if name in ("cap", "diode", "pdiode") else 0.2)
        b += group(extra[name], opacity=q * (DONE if step < i < faded_until else 1))
    return b


def drawn(wires, names):
    """前の動画でつなぎ終わった線（薄く描く）"""
    b = []
    for name, color, pts in wires:
        if name in names:
            d = path_d(pts)
            b += draw_path(d, "#ffffff", 1, 8) + draw_path(d, color, 1, 3)
    return b


def servo_wiring():
    parts, water, wires, extra, dots = aim_layout()
    st = Steps([("首振りのサーボ2つをつなぐ。水（ポンプと電磁弁）は、サーボが回るのを確かめてから", 3.5),
                ("① USB を外し、AC アダプターをコンセントから抜いておく", 3),
                ("② 降圧モジュール: OUT− → − の列、OUT+ → ＋ の列。コンデンサも", 5),
                ("③ − の列 → 38番（GND）。1N5819 は帯を 39番（VSYS）の側に", 5),
                ("④ サーボ: オレンジ → 9番・10番、赤 → ＋ の列、茶 → − の列", 7),
                ("アダプターを差して書き込み、A を送ると左右のサーボが 5度回る", 6.5)])
    last = 5
    press_A = st.starts[last] + 3.0                            # A を送った時刻

    def f(t):
        i = st.index(t)
        b = list(parts)
        b += group(water, opacity=0.25)                        # 水の部品は、あとでつなぐ
        b += group(drawn(wires, ("in",)), opacity=1 if i == last else DONE)   # 5V に合わせたときの線
        b += wires_at(st, t, wires, SERVO_STEP, last)
        b += extras_at(st, t, extra, SERVO_EXTRA, last)
        turn = st.p(t, last, 0.6, 3.0) if i == last else 0.0   # A で 5度（見やすく大きめに回す）
        b += arm(*HORNS[0], -40 * turn) + arm(*HORNS[1], 0)
        body = group(b, extra=f" translate({AX} {AY}) scale({AS})")
        if i == last:
            lines = []
            if t >= st.starts[last] + 1.2:
                lines.append(("合わせる: a d・w s・f・g", "#e6edf3"))
            if t >= press_A:
                lines.append(("ねらい 左右 95 上下 90", "#ffb454"))
            if lines:
                body += monitor(lines, x=8, y=8, w=226)
        return frame(body, st.caption(t))
    return f, st.duration


def pump_wiring():
    parts, water, wires, extra, dots = aim_layout()
    st = Steps([("サーボが回ったら、水（ポンプと電磁弁）をつなぐ", 3),
                ("① USB を外し、AC アダプターをコンセントから抜いておく", 3),
                ("② MOSFET モジュール2つ: 信号 → 29番・31番、GND → 28番・− の列", 5.5),
                ("③ DC ジャック → ポンプの MOSFET の VIN → 電磁弁の MOSFET の VIN", 6),
                ("④ ポンプと電磁弁 → OUT+・OUT−。1N4007 は帯を OUT+ に", 6),
                ("⑤ チューブを ボトル → ポンプ → 電磁弁 → ノズル の順に", 4.5),
                ("アダプターを差して f を送ると、ポンプが回り、0.3秒たって電磁弁が開く", 7)])
    last = 6
    shot = st.starts[last] + 3.4                               # f を送った時刻
    vx, vy = 812, 279                                          # 電磁弁の出口（make_camera_figures.valve の "out"）

    def f(t):
        i = st.index(t)
        b = list(parts) + water
        done = drawn(wires, ("in", "out", "pico", "servo")) + extra["cap"] + extra["diode"] + arm(*HORNS[0], 0) + arm(*HORNS[1], 0)
        b += group(done, opacity=1 if i == last else DONE)     # 首振りは、前の動画でつないだ
        b += wires_at(st, t, wires, PUMP_STEP, last)
        if i >= 3:
            for (x, y), color, _ in dots:
                b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" opacity="{st.p(t, 3, 0.3, 2.5):.2f}"/>')
        b += extras_at(st, t, extra, PUMP_EXTRA, last)
        k = t - shot
        if 0 <= k < 0.6:                                       # ポンプの MOSFET の LED（ポンプが回る）
            b.append('<circle cx="500" cy="46" r="5" fill="#ff3b3b"/>')
        if 0.3 <= k < 0.6:                                     # 電磁弁の MOSFET の LED（弁が開く）
            b.append('<circle cx="578" cy="228" r="5" fill="#ff3b3b"/>')
        if 0.3 <= k <= 0.9:                                    # 弁から出た水が、ノズルへ流れる
            for j in range(5):
                u = (k - 0.3) * 3 - j * 0.22
                if 0 <= u <= 1 and k - 0.3 - u / 3 <= 0.3:
                    b.append(f'<circle cx="{vx + 4 + 34 * u:.1f}" cy="{vy}" r="3.5" fill="#2f8fd8"/>')
        body = group(b, extra=f" translate({AX} {AY}) scale({AS})")
        if i == last:
            lines = []
            if t >= st.starts[last] + 1.0:
                lines.append(("合わせる: a d・w s・f・g", "#e6edf3"))
            if t >= shot - 0.2:
                lines.append(("ねらい 左右 90 上下 90", "#ffb454"))
            if lines:
                body += monitor(lines, x=8, y=8, w=226)
        return frame(body, st.caption(t))
    return f, st.duration


VIDEOS = {"camera-wiring": camera_wiring, "servo-wiring": servo_wiring, "pump-wiring": pump_wiring}


def still(out, name, times):
    """動画 name の決めた秒のコマを、フォルダ out に PNG で出す（見た目を確かめる用）"""
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    from video import fit_caption, PX_W, PX_H
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    f, _ = VIDEOS[name]()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": PX_W, "height": PX_H})
        for t in times:
            page.set_content(f"<html><body style='margin:0;overflow:hidden'>{fit_caption(f(t))}</body></html>")
            page.screenshot(path=str(out / f"{name}-{t:05.1f}.png"))
            print(out / f"{name}-{t:05.1f}.png")
        browser.close()


def main():
    args = sys.argv[1:]
    if args[:1] == ["--still"]:
        still(args[1], args[2], [float(a) for a in args[3:]])
        return
    for name in args or VIDEOS:
        f, duration = VIDEOS[name]()
        render("pico", name, f, duration)


if __name__ == "__main__":
    main()
