#!/usr/bin/env python3
"""ピコの教科書の付録I（牛の行動モニタリングセンサーを作る）の動画を作る（使い方は tools/video.py）。

    .venv/bin/python tools/make_collar_videos.py [名前 …]                 # 動画を作る
    .venv/bin/python tools/make_collar_videos.py --still フォルダ 名前 5 20   # その秒のコマを PNG にして見る

- imu-wiring     IMU の板（7本足）をブレッドボードのピコにオス-メスの線で: 3V3・GND → テスターで確かめる → SCL・SDA → CS・SDO → imucheck
- collar-wiring  首輪（第1段）: ＋・− の列 → GY-521 → 確かめる → microSD → 確かめる → 電池 → 記録を確かめる
- rak-wiring     RAK3172（第2段。首輪のピコも基地局の Pico 2 W も同じ）: アンテナ → 電源 → たすきの UART → RST → rak_check

配線図は make_collar_figures.py の collar_layout・rak_layout をそのまま縮めて使う。
"""
import sys

from make_camera_figures import path_d
from make_collar_figures import collar_layout, imu_layout, rak_layout
from video import Steps, frame, group, draw_path, render, text

DONE = 0.35                                    # 前の手順でつないだ物の濃さ
GREEN, WHITE, GRAY, ORANGE_T = "#7ee787", "#e6edf3", "#9aa1ab", "#ffb454"


def monitor(lines, x, y, w, size=11.5):
    """右に出す、ピコの出力の窓。lines は [(字, 色), …]"""
    h = 30 + 19 * len(lines)
    b = [f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="8" fill="#000000" opacity=".15"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#1e2228"/>',
         text(x + 12, y + 18, "Serial Monitor", 10.5, "start", 700, "#9aa1ab")]
    for i, (s, color) in enumerate(lines):
        b.append(text(x + 12, y + 38 + 19 * i, s, size, "start", 700, color).replace("<text ", '<text xml:space="preserve" ', 1))
    return b


def lines_at(st, t, i, timed):
    """timed = [(秒, 字, 色), …]。手順 i が始まって、その秒をすぎた行だけ"""
    return [(s, c) for d, s, c in timed if st.local(t, i) >= st.lead + d]


def usb(ux, x=30, y=200):
    """ピコの左に差す USB のケーブル。ux だけ左に離れる（0 で差さっている）"""
    x -= ux
    return [f'<rect x="{x - 26:.1f}" y="{y - 9}" width="26" height="18" rx="2" fill="#3a3f47"/>',
            f'<line x1="{x - 26:.1f}" y1="{y}" x2="{x - 300:.1f}" y2="{y}" stroke="#3a3f47" stroke-width="7"/>',
            text(x - 13, y - 14, "USB", 11, "middle", 700, "#3a3f47")]


def wires_at(st, t, wires, step_of, checks, gap=0.35):
    """step_of {線の名前: 手順}。その手順で1本ずつ引く。あとの手順（確かめる手順は除く）では薄くする"""
    i = st.index(t)
    b, count = [], {}
    for name, color, pts in wires:
        step = step_of.get(name)
        if step is None or i < step:
            continue
        k = count.get(name, 0)
        count[name] = k + 1
        q = st.p(t, step, 0.8, gap * k)
        d = pts if isinstance(pts, str) else path_d(pts)
        w = draw_path(d, "#ffffff", q, 8) + draw_path(d, color, q, 3)
        b += group(w, opacity=DONE) if step < i and i not in checks else w
    return b


def shown_at(st, t, items, step, checks, delay=0.0):
    """その手順で出てくる物（つなぎ目・部品）"""
    i = st.index(t)
    if i < step:
        return []
    q = st.p(t, step, 0.4, delay)
    return group(items, opacity=q * (DONE if step < i and i not in checks else 1))


def usb_state(st, t, checks):
    """USB は、線を差すときは外し、確かめるときに差す"""
    i = st.index(t)
    if i in checks:
        return 80 * (1 - st.p(t, i, 0.6))
    if i == 0:
        return 0
    if i - 1 in checks or i == 1:
        return 80 * st.p(t, i, 0.6)
    return 80


# ---------------------------------------------------------------- IMU の板だけ（7本足）
IS, IX, IY = 0.6, 14, 2                        # 図（760×660）を縮めて、左に置く


def usb_right(ux, x=702, y=260):
    """ピコの右に差す USB のケーブル。ux だけ右に離れる（0 で差さっている）"""
    x += 18 + ux
    return [f'<rect x="{x:.1f}" y="{y - 9}" width="26" height="18" rx="2" fill="#3a3f47"/>',
            f'<line x1="{x + 26:.1f}" y1="{y}" x2="{x + 300:.1f}" y2="{y}" stroke="#3a3f47" stroke-width="7"/>']


def imu_wiring():
    parts, wires, extra, ends = imu_layout()
    st = Steps([("IMU の板を、ブレッドボードのピコに線でつなぐ。1つつなぐたびに確かめる", 3.5),
                ("USB を外す。3V3 → 36番の列の i、GND → 38番の列の i", 5),
                ("USB をつなぎ、テスターで板の 3V3 と GND の間を測る。3.3V くらいなら成功", 6),
                ("USB を外す。SCL → 7番の列の a、SDA → 6番の列の a", 5.5),
                ("CS → 36番の列の j（I2C で話す）、SDO → 38番の列の j（住所が決まる）", 6),
                ("USB をつないで imucheck を書き込む。チップの名前が出て、z が 1.00 くらいなら成功", 7.5)])
    step_of = {"pwr": 1, "i2c": 3, "sel": 4}
    checks = {2, 5}
    out = [(0.6, "I2C をさがしています…", GRAY), (1.2, "  0x6A に返事あり", WHITE), (1.8, "  → LSM6DS3TR-C か LSM6DSL", GREEN),
           (3.0, "加速度 x=+0.01 y=-0.02 z=+1.00", WHITE), (3.8, "加速度 x=+0.02 y=-0.01 z=+1.00", WHITE)]

    def f(t):
        i = st.index(t)
        b = list(parts)
        b += wires_at(st, t, wires, step_of, checks)
        for (x, y), color, name in ends:
            b += shown_at(st, t, [f'<circle cx="{x}" cy="{y}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>'],
                          step_of[name], checks, 0.8)
        b += extra["note"]
        b += usb_right(usb_state(st, t, checks))
        body = group(b, IX, IY, extra=f" scale({IS})")
        if i == 5:
            ml = lines_at(st, t, i, out)
            if ml:
                body += monitor(ml, 556, 14, 236)
        return frame(body, st.caption(t))
    return f, st.duration


# ---------------------------------------------------------------- 首輪（第1段）
SC, TX, TY = 0.66, 34, -30                     # 配線図（800×650）を縮めて、左に置く


def collar_wiring():
    parts, wires, extra, dots = collar_layout()
    st = Steps([("首輪の部品を、1つつなぐたびに確かめながらつなぐ", 3.5),
                ("① USB を外す。36番（3V3）→ ＋ の列、38番（GND）→ − の列", 5),
                ("② GY-521: VCC → ＋、GND → −、SCL → 7番（GP5）、SDA → 6番（GP4）", 6),
                ("USB をつないで書き込む。「1秒で 25 回」と z が 1.00 くらいなら成功", 6.5),
                ("③ microSD: 3V3 → ＋、GND → −、MISO → 21番、CS → 22番、SCK → 24番、MOSI → 25番", 7.5),
                ("カードを入れて書き込む。「Succeeded」と moo が読み戻せれば成功", 6),
                ("④ 電池: ＋ → 1N5819（帯は VSYS の側）→ 39番、− → − の列", 6),
                ("⑤ 100kΩ 2本と 0.1µF で、電池の電圧の半分を 31番（GP26）へ", 6),
                ("記録のプログラムを書き込む。行が 250 ずつ増え、電池の電圧が出れば成功", 7)])
    step_of = {"bus": 1, "imu": 2, "sd": 4, "bat": 6, "adc": 7}
    checks = {3, 5, 8}
    out = {3: [(0.8, "MPU-6050 が見つかった", GREEN), (1.8, "1秒で 25 回", WHITE), (1.8, "加速度[g] x=+0.02 y=-0.01 z=+1.00", WHITE),
               (2.8, "1秒で 25 回", WHITE), (2.8, "加速度[g] x=+0.02 y=-0.02 z=+1.01", WHITE)],
           5: [(0.8, "f_mount: Succeeded", GREEN), (1.6, "TEST.TXT: moo 3012", WHITE), (2.4, "空き: 30436 MB", WHITE)],
           8: [(0.8, "記録を始めた: LOG001.CSV", GREEN), (2.0, "LOG001.CSV  250 行", WHITE), (2.0, "  電池 5.21V  あふれ 0 回", WHITE),
               (3.6, "LOG001.CSV  500 行", ORANGE_T), (3.6, "  電池 5.21V  あふれ 0 回", ORANGE_T)]}

    def f(t):
        i = st.index(t)
        b = list(parts)
        b += wires_at(st, t, wires, step_of, checks)
        for (x, y), color, name in dots:
            b += shown_at(st, t, [f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>'], step_of[name], checks, 0.8)
        b += shown_at(st, t, extra["rails"], 1, checks, 0.6)
        b += shown_at(st, t, extra["signs"] + extra["diode"], 6, checks, 0.3)
        b += shown_at(st, t, extra["parts_adc"], 7, checks, 0.3)
        b += usb(usb_state(st, t, checks), 30, 330)
        body = group(b, TX, TY, extra=f" scale({SC})")
        if i in out:
            ml = lines_at(st, t, i, out[i])
            if ml:
                body += monitor(ml, 560, 14, 232)
        return frame(body, st.caption(t))
    return f, st.duration


# ---------------------------------------------------------------- RAK3172（第2段）
RS, RX, RY = 0.68, 4, 80


def rak_wiring():
    parts, wires, extra, _ = rak_layout()
    st = Steps([("RAK3172 をつなぐ。基地局の Pico 2 W も、首輪のピコも同じ", 3.5),
                ("① USB を外し、先にアンテナを付ける（付けずに送ると傷める）", 4),
                ("② 3V3 → 36番、GND → 38番。RAK3172 は 3.6V まで（5V につながない）", 5),
                ("③ たすきに: 11番（GP8）→ UART2_RX、12番（GP9）→ UART2_TX", 5),
                ("④ RST → 14番（GP10）", 3.5),
                ("USB をつないで rak_check を書き込む。「P2P にする: OK」と同じ設定が出れば成功", 7.5)])
    step_of = {"pwr": 2, "uart": 3, "rst": 4}
    checks = {5}
    out = [(0.6, "> AT", GRAY), (0.6, "OK", WHITE), (1.2, "> AT+VER=?", GRAY), (1.2, "AT+VER=RUI_4.0.6_RAK3172-T", WHITE),
           (2.0, "P2P にする: OK", GREEN), (3.0, "> AT+P2P=?", GRAY), (3.0, "AT+P2P=924600000:7:125:0:8:13", GREEN), (3.0, "OK", WHITE)]

    def f(t):
        i = st.index(t)
        b = list(parts)
        b += shown_at(st, t, extra["ant"], 1, checks, 0.6) if i >= 1 else group(extra["ant"], opacity=0.15)
        b += wires_at(st, t, wires, step_of, checks, gap=0.6)
        if i >= 3:
            b += shown_at(st, t, extra["note"], 3, checks, 1.6)
        b += usb(usb_state(st, t, checks), 30, 190)
        body = group(b, RX, RY, extra=f" scale({RS})")
        if i in checks:
            ml = lines_at(st, t, i, out)
            if ml:
                body += monitor(ml, 556, 14, 236)
        return frame(body, st.caption(t))
    return f, st.duration


VIDEOS = {"imu-wiring": imu_wiring, "collar-wiring": collar_wiring, "rak-wiring": rak_wiring}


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
