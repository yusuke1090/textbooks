#!/usr/bin/env python3
"""ピコの教科書の付録H（カラス撃退のシステムを作る）の動画を作る（使い方は tools/video.py）。

    .venv/bin/python tools/make_camera_videos.py [名前 …]                # 動画を作る
    .venv/bin/python tools/make_camera_videos.py --still フォルダ 名前 5 20   # その秒のコマを PNG にして見る

- servo-wiring   首振り（サーボ2つ）と 5V の配線と、A でサーボが回るまで
- pump-wiring    水（12V のポンプと電磁弁・MOSFET モジュール2つ）の配線と、f で水を出すまで
- sd-wiring      microSD の差し込み口と 5V を測る抵抗2本の配線と、つなぐたびに確かめるところ

ブレッドボードは make_breadboard_figures.py と同じ（ピコは USB を右にして 11〜30列）。
"""
import sys

from make_camera_figures import aim_layout, path_d, sd_layout
from video import Steps, clamp, frame, group, draw_path, render, text


def monitor(lines, x=470, y=66, w=316):
    """右上に出す、ピコの出力の窓。lines は [(字, 色), …]"""
    h = 32 + 21 * len(lines)
    b = [f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="8" fill="#000000" opacity=".15"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#1e2228"/>',
         text(x + 12, y + 19, "Serial Monitor", 11, "start", 700, "#9aa1ab")]
    for i, (s, color) in enumerate(lines):
        b.append(text(x + 12, y + 41 + 21 * i, s, 12.5, "start", 700, color).replace("<text ", '<text xml:space="preserve" ', 1))
    return b


# ---------------------------------------------------------------- 配線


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
                ("④ サーボ: オレンジ → 9番・10番、赤 → OUT+、茶 → OUT−", 7),
                ("アダプターを差して書き込み、A を送ると左右のサーボが 5度回る", 6.5)])
    last = 5
    press_A = st.starts[last] + 3.0                            # A を送った時刻

    def f(t):
        i = st.index(t)
        b = list(parts)
        b += group(water, opacity=0.25)                        # 水の部品は、あとでつなぐ
        b += group(drawn(wires, ("in",)), opacity=1 if i == last else DONE)   # 5V に合わせたときの線
        b += wires_at(st, t, wires, SERVO_STEP, last)
        if i >= 4:
            for (x, y), color, name in dots:
                if name == "servo":                           # 2つのサーボの赤どうし・茶どうしが合う所
                    b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" opacity="{st.p(t, 4, 0.3, 3.6):.2f}"/>')
        b += extras_at(st, t, extra, SERVO_EXTRA, last)
        turn = st.p(t, last, 0.6, 3.0) if i == last else 0.0   # A で 5度（見やすく大きめに回す）
        b += arm(*HORNS[0], -40 * turn) + arm(*HORNS[1], 0)
        body = group(b, extra=f" translate({AX} {AY}) scale({AS})")
        if i == last:
            lines = []
            if t >= st.starts[last] + 1.2:
                lines.append(("確かめる: a d・w s・f", "#e6edf3"))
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
                lines.append(("確かめる: a d・w s・f", "#e6edf3"))
            if t >= shot - 0.2:
                lines.append(("ねらい 左右 90 上下 90", "#ffb454"))
            if lines:
                body += monitor(lines, x=8, y=8, w=226)
        return frame(body, st.caption(t))
    return f, st.duration


# ---------------------------------------------------------------- microSD と 5V を測る線
SS, SX, SY = 0.9, 10, -50                # 配線図（make_camera_figures.sd_layout）を縮めて置く
SD_STEP = {"power": 2, "spi": 3, "adc": 5}


def sd_wiring():
    parts, wires, extra, dots = sd_layout()
    st = Steps([("microSD の差し込み口と、5V を測る抵抗2本をつなぐ。1つつないだら確かめる", 3.5),
                ("① USB を外し、AC アダプターをコンセントから抜いておく", 3),
                ("② 電気: 3V3（36番）→ ④ VDD、GND（23番）→ ⑥ VSS", 4.5),
                ("③ 信号: GP17 → ②、GP19 → ③、GP18 → ⑤、GP16 → ⑦", 6),
                ("カードを差して、ためしのプログラムを書き込む。「microSD に書いた」が出れば OK", 6.5),
                ("④ 10kΩ: GP27（32番）の列から − の列へ1本、＋ の列へ1本", 6),
                ("USB を差すと 0.00V。AC アダプターも差すと 5V の最低が 4.96V くらいになる", 7)])
    check, last = 4, 6
    plug = st.starts[last] + 3.5                               # AC アダプターを差した時刻

    def f(t):
        i = st.index(t)
        b = list(parts)
        for name, color, pts in wires:                         # 手順ごとに線を引く。抵抗をつなぐ間は、前の線を薄く
            step = SD_STEP[name]
            if i < step:
                continue
            k = sum(1 for n, *_ in wires[:wires.index((name, color, pts))] if n == name)
            q = st.p(t, step, 0.9, 0.55 * k)
            d = path_d(pts)
            w = draw_path(d, "#ffffff", q, 8) + draw_path(d, color, q, 3)
            b += group(w, opacity=DONE) if step < i == 5 else w
        for key, step in (("labels_power", 2), ("labels_spi", 3), ("resistors", 5)):
            if i >= step:
                q = st.p(t, step, 0.5, 2.0 if key == "resistors" else 0.6)
                b += group(extra[key], opacity=q * (DONE if step < i == 5 else 1))
        if i >= 5:
            for (x, y), color, _ in dots:
                b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" opacity="{st.p(t, 5, 0.3, 2.4):.2f}"/>')
        if i >= check:                                         # microSD カードを差し込み口に入れる
            q = st.p(t, check, 0.8, 0.2)
            y = 172 - 40 * (1 - q)
            b += group([f'<rect x="712" y="{y:.1f}" width="60" height="66" rx="5" fill="#2a3b8f"/>',
                        f'<rect x="712" y="{y:.1f}" width="60" height="14" rx="5" fill="#3f51b5"/>',
                        text(742, y + 44, "16GB", 12, "middle", 700, "#ffffff")], opacity=q)
        if t >= plug:                                          # アダプターを差した。＋ の列に 5V が来る
            b.append(f'<rect x="30" y="425" width="440" height="22" rx="4" fill="#e03131" opacity="{0.25 * clamp((t - plug) / 0.4):.2f}"/>')
        body = group(b, extra=f" translate({SX} {SY}) scale({SS})")
        lines = []
        if i == check and t >= st.starts[check] + 2.6:
            lines = [("ためし 1 回め 5V の最低 0.41V", "#e6edf3")]
            if t >= st.starts[check] + 3.2:
                lines.append(("  microSD に書いた", "#7ee787"))
        if i == last and t >= st.starts[last] + 1.2:
            lines = ([("ためし 10 回め 5V の最低 4.96V", "#ffb454")] if t >= plug + 0.8 else
                     [("ためし 9 回め 5V の最低 0.00V", "#e6edf3")])
            lines.append(("  microSD に書いた", "#7ee787"))
        if lines:
            body += monitor(lines, x=472, y=318, w=318)
        return frame(body, st.caption(t))
    return f, st.duration


VIDEOS = {"servo-wiring": servo_wiring, "pump-wiring": pump_wiring, "sd-wiring": sd_wiring}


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
