#!/usr/bin/env python3
"""ピコの教科書の付録I（牛の行動モニタリングセンサーを作る）の図を作る。

    python3 tools/make_collar_figures.py

- books/pico/images/imu-wiring.svg     IMU の板（7本足）だけを、裏返したピコにメス-メスの線でつなぐ
- books/pico/images/collar-wiring.svg  首輪（第1段）: MPU-6050・microSD・電池とピコの配線
- books/pico/images/collar-sch.svg     その回路図
- books/pico/images/collar-case.svg    ケースの中の並び（上から・横から、寸法つき）
- books/pico/images/rak-wiring.svg     RAK3172 とピコ（首輪）・Pico 2 W（基地局）の配線
- books/pico/images/rak-sch.svg        その回路図
作り直したら python3 tools/translate_figures.py pico で英語の図も作り直す。
"""
from make_xmas_figures import OUT, PICO, PIN, SUB, INK, line, svg, text
from make_camera_figures import halo, path_d
from make_circuit_figures import box
from make_schematic_figures import W, wire, dot, ic, res, cap, gnd, pwr, diode_h

POWER, GND, I2C, SPI, UART, ADC = "#d93a3a", "#2b2f36", "#2e7d32", "#2f6fde", "#7b4fd6", "#e07b00"
MOD = "#1d3557"


def pin_dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="5" fill="{PIN}"/>'


def module(x, y, w, h, title, sub, color=MOD):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{color}"/>',
            text(x + w - 12, y + 22, title, 13, "end", 700, "#ffffff"),
            text(x + w - 12, y + 38, sub, 11, "end", 400, "#c9d3e0")]


def resistor_v(x, y1, y2, label):
    """縦に置いた抵抗（100kΩ: 茶・黒・黄）"""
    my = (y1 + y2) / 2
    return [f'<rect x="{x - 7}" y="{my - 17}" width="14" height="34" rx="6" fill="#e9d8b4" stroke="#b9a37a"/>',
            *[f'<rect x="{x - 7}" y="{my - 11 + k * 7}" width="14" height="3" fill="{c}"/>' for k, c in enumerate(("#8b4513", "#222222", "#e8c200"))],
            text(x + 14, my + 4, label, 11, "start", 700)]


def collar_layout():
    """首輪（第1段）の配線図の部品と線。動画（make_collar_videos.py）でも使う。
    (部品, 線 [(名前, 色, 点の並び)], 足す物 {名前: 図}, つなぎ目 [((x, y), 色, 名前)]) を返す。
    名前: bus（ピコ → ＋・− の列）、imu、sd、bat（電池）、adc（電池の電圧を測る）"""
    parts = []
    px, mx = 200, 560                       # ピコの右の辺、部品の左の辺
    bus_v, bus_g = 250, 272                 # ＋ の列（3.3V）と − の列（GND）
    imu = [("VCC", 150, "3v3"), ("GND", 176, "gnd"), ("SCL", 202, "GP5（7番）"), ("SDA", 228, "GP4（6番）")]
    sd = [("3V3", 290, "3v3"), ("GND", 316, "gnd"), ("MISO", 342, "GP16（21番）"), ("CS", 368, "GP17（22番）"),
          ("SCK", 394, "GP18（24番）"), ("MOSI", 420, "GP19（25番）")]
    y_v, y_g, y_vsys, y_adc = 80, 106, 488, 548
    y_end = 640
    # ピコ
    parts += [f'<rect x="30" y="56" width="{px - 30}" height="{y_end - 56 - 20}" rx="8" fill="{PICO}"/>',
              text(76, 330, "ピコ", 18, "middle", 700, "#ffffff")]
    # 部品
    parts += module(mx, 130, 210, 122, "GY-521", "MPU-6050")
    parts += [f'<rect x="{mx + 120}" y="186" width="34" height="34" rx="3" fill="#15181d"/>']
    parts += [line(mx + 136, 236, mx + 186, 236, "#ffffff", 2), f'<path d="M{mx + 186} 231 L{mx + 194} 236 L{mx + 186} 241 Z" fill="#ffffff"/>',
              text(mx + 196, 228, "x", 11, "start", 700, "#ffffff")]
    parts += module(mx, 270, 210, 170, "microSD", "3.3V 用・SPI")
    parts += [f'<rect x="{mx + 130}" y="330" width="62" height="70" rx="4" fill="#c9ced6"/>',
              f'<rect x="{mx + 138}" y="340" width="46" height="52" rx="2" fill="#3a3f47"/>']
    bx, by = 600, 470                       # 電池ボックス（右下）
    parts += [f'<rect x="{bx}" y="{by}" width="170" height="54" rx="6" fill="#3a3f47"/>']
    for i in range(3):
        parts.append(f'<rect x="{bx + 10 + i * 46}" y="{by + 10}" width="40" height="34" rx="5" fill="#c9ced6"/>')
    parts += [text(bx + 85, by + 74, "単3 リチウム×3（スイッチ付き）", 12, "middle", 700)]
    for label, y in (("3V3（36番）", y_v), ("GND（38番）", y_g), ("VSYS（39番）", y_vsys), ("GP26（31番）", y_adc)):
        parts += [text(px - 10, y + 4, label, 12, "end", 700, "#ffffff"), pin_dot(px, y)]

    wires, extra, dots = [], {}, []
    # ピコの 3.3V と GND を、ブレッドボードの ＋ と − の列へ（部品の VCC・GND はその列に差す）
    wires.append(("bus", POWER, [(px + 6, y_v), (bus_v, y_v), (bus_v, sd[0][1])]))
    wires.append(("bus", GND, [(px + 6, y_g), (bus_g, y_g), (bus_g, y_end - 30)]))
    extra["rails"] = [text(bus_v - 5, 68, "＋の列", 11, "end", 700, POWER), text(bus_g + 5, 96, "−の列", 11, "start", 700, GND)]
    for group_name, rows, color in (("imu", imu, I2C), ("sd", sd, SPI)):
        for name, y, to in rows:
            parts += [pin_dot(mx, y), text(mx + 12, y + 4, name, 12, "start", 700, "#ffffff")]
            if to == "3v3":
                wires.append((group_name, POWER, [(bus_v, y), (mx - 6, y)]))
                dots.append(((bus_v, y), POWER, group_name))
            elif to == "gnd":
                wires.append((group_name, GND, [(bus_g, y), (mx - 6, y)]))
                dots.append(((bus_g, y), GND, group_name))
            else:
                parts += [text(px - 10, y + 4, to, 12, "end", 700, "#ffffff"), pin_dot(px, y)]
                wires.append((group_name, color, [(px + 6, y), (mx - 6, y)]))
    # 電池の ＋ → 1N5819 → VSYS、電池の − → − の列
    xn, xc = 470, 410                       # 抵抗とコンデンサの縦の線
    wires.append(("bat", POWER, [(bx - 4, by + 18), (xn, by + 18), (xn, y_vsys), (px + 6, y_vsys)]))
    wires.append(("bat", GND, [(bx - 4, by + 40), (520, by + 40), (520, y_end - 30), (bus_g, y_end - 30)]))
    dx = 330                                # ダイオード（帯は VSYS の側＝左）
    extra["diode"] = [f'<rect x="{dx - 18}" y="{y_vsys - 8}" width="36" height="16" rx="4" fill="#15181d"/>',
                      f'<rect x="{dx - 18}" y="{y_vsys - 8}" width="7" height="16" fill="#c9ced6"/>',
                      text(dx, y_vsys - 14, "1N5819", 11, "middle", 700)]
    extra["signs"] = [text(bx - 10, by + 14, "＋", 13, "end", 700, POWER), text(bx - 10, by + 52, "−", 13, "end", 700)]
    # 100kΩ 2本で半分にして GP26 へ。0.1µF も GP26 と GND の間
    wires.append(("adc", POWER, [(xn, y_vsys), (xn, y_vsys + 10)]))
    wires.append(("adc", ADC, [(xn, y_vsys + 10), (xn, y_adc)]))
    wires.append(("adc", ADC, [(xn, y_adc), (px + 6, y_adc)]))
    wires.append(("adc", GND, [(xn, y_adc), (xn, y_end - 30)]))
    wires.append(("adc", ADC, [(xc, y_adc), (xc, y_adc + 20)]))
    wires.append(("adc", GND, [(xc, y_adc + 36), (xc, y_end - 30)]))
    dots += [((xn, y_vsys), POWER, "adc"), ((xn, y_adc), ADC, "adc"), ((xn, y_end - 30), GND, "adc"),
             ((xc, y_adc), ADC, "adc"), ((xc, y_end - 30), GND, "adc")]
    extra["parts_adc"] = (resistor_v(xn, y_vsys, y_adc, "100kΩ") + resistor_v(xn, y_adc, y_end - 30, "100kΩ") +
                          [f'<rect x="{xc - 9}" y="{y_adc + 18}" width="18" height="20" rx="4" fill="#e8a33d"/>',
                           text(xc - 14, y_adc + 32, "0.1µF", 11, "end", 700)])
    return parts, wires, extra, dots

# ---------------------------------------------------------------- IMU の板だけ（7本足）
IMU_BOARD = "#14532d"
SCL_C = "#2f6fde"                           # SCL は青（SDA の緑と見分ける）
CS_C = "#e07b00"                            # CS は橙（GP6 からプログラムで 3.3V を出す）
IMU_W, IMU_H = 760, 510


def back_pin(pin):
    """裏返したピコ（USB を右）の足の場所。上の列は 21〜40番、下の列は 20〜1番（どちらも左から）"""
    return (300 + 20 * (pin - 21), 110) if pin > 20 else (300 + 20 * (20 - pin), 250)


def imu_layout():
    """IMU の板（7本足・字の面）を、裏返したピコ（足が上）にメス-メスの線で直接つなぐ図の部品と線（動画でも使う）。
    線は (名前, 色, path の d)。名前: pwr（3V3・GND）、i2c（SDA・SCL）、sel（SDO・CS）"""
    top, bot = back_pin(40)[1], back_pin(1)[1]
    parts = [f'<rect x="288" y="{top - 14}" width="404" height="{bot - top + 28}" rx="6" fill="{PICO}"/>',
             f'<rect x="692" y="{(top + bot) / 2 - 12}" width="18" height="24" rx="2" fill="#b8bec7"/>',
             text(714, (top + bot) / 2 + 4, "USB", 11, "start", 700, SUB),
             text(380, (top + bot) / 2 + 6, "ピコ（裏）", 18, "middle", 700, "#ffffff")]
    for pin in range(1, 41):
        x, y = back_pin(pin)
        parts.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{PIN}"/>')
    for pin, s, level, anchor in ((36, "3V3(OUT)（36番）", 0, "end"), (38, "GND（38番）", 1, "end"),
                                  (9, "GP6（9番）", 0, "end"), (8, "GND（8番）", 1, "end"),
                                  (7, "GP5（7番）", 1, "start"), (6, "GP4（6番）", 0, "start")):
        x, y = back_pin(pin)
        dx = 6 if anchor == "start" else -6
        if pin > 20:
            y1 = y + 18 + level * 24
            parts += [line(x, y + 6, x, y1, "#ffffff", 1.2), text(x + dx, y1 + 8, s, 11, anchor, 700, "#ffffff")]
        else:
            y1 = y - 18 - level * 24
            parts += [line(x, y - 6, x, y1, "#ffffff", 1.2), text(x + dx, y1 - 4, s, 11, anchor, 700, "#ffffff")]
    bx, by, bw, bh = 60, 330, 170, 132          # IMU の板
    rows = [by + 28 + 26 * k for k in range(4)]
    xl, xr = bx + 20, bx + bw - 20
    parts += [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="{IMU_BOARD}"/>',
              text(bx + bw / 2, by + bh + 20, "IMU の板（字の面）", 12, "middle", 700)]
    pins = {}
    for name, y in zip(("3V3", "GND", "INT1"), rows):
        parts += [pin_dot(xl, y), text(xl + 12, y + 4, name, 11, "start", 700, "#ffffff")]
        pins[name] = (xl, y)
    for name, y in zip(("CS", "SCL", "SDA", "SDO"), rows):
        parts += [pin_dot(xr, y), text(xr - 12, y + 4, name, 11, "end", 700, "#ffffff")]
        pins[name] = (xr, y)
    to = {"3V3": 36, "GND": 38, "SDA": 6, "SCL": 7, "SDO": 8, "CS": 9}
    pico_at = {k: back_pin(p) for k, p in to.items()}

    def up(a, b, reach):
        """板の右の足 a から右へ出て、下からピコの足 b へ"""
        return f"M{a[0]} {a[1]} C{a[0] + reach} {a[1]} {b[0]} {a[1] - 30} {b[0]} {b[1]}"

    def around(a, b, x, y):
        """板の左の足 a から左へ出て、x を上り、y を右へ通って、上からピコの足 b へ"""
        return (f"M{a[0]} {a[1]} C{x + 10} {a[1]} {x} {a[1] - 10} {x} {a[1] - 30} L{x} {y + 20} "
                f"C{x} {y + 6} {x + 6} {y} {x + 20} {y} L{b[0] - 20} {y} C{b[0] - 6} {y} {b[0]} {y + 6} {b[0]} {b[1]}")
    wires = [("pwr", POWER, around(pins["3V3"], pico_at["3V3"], 44, 62)),
             ("pwr", GND, around(pins["GND"], pico_at["GND"], 26, 44)),
             ("i2c", I2C, up(pins["SDA"], pico_at["SDA"], 160)),
             ("i2c", SCL_C, up(pins["SCL"], pico_at["SCL"], 140)),
             ("sel", GND, up(pins["SDO"], pico_at["SDO"], 150)),
             ("sel", CS_C, up(pins["CS"], pico_at["CS"], 120))]
    note = text(260, by + bh + 20, "メス-メスの線で、板の足とピコの足を直接つなぐ。INT1 はつながない", 11, "start", 400, SUB)
    color = {"3V3": POWER, "GND": GND, "SDA": I2C, "SCL": SCL_C, "SDO": GND, "CS": CS_C}
    group_of = {"3V3": "pwr", "GND": "pwr", "SDA": "i2c", "SCL": "i2c", "SDO": "sel", "CS": "sel"}
    ends = [(pins[k], color[k], group_of[k]) for k in to] + [(pico_at[k], color[k], group_of[k]) for k in to]
    return parts, wires, {"note": [note]}, ends


def imu_wiring():
    parts, wires, extra, ends = imu_layout()
    b = list(parts)
    for _, color, d in wires:
        b += halo(d, color)
    b += [f'<circle cx="{x}" cy="{y}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>' for (x, y), color, _ in ends]
    b += extra["note"]
    return svg(IMU_W, IMU_H, "IMU の板（7本足）のつなぎ方", b)


def collar_wiring():
    parts, wires, extra, dots = collar_layout()
    b = list(parts)
    for _, color, pts in wires:
        b += halo(path_d(pts), color)
    for (x, y), color, _ in dots:
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
    for v in extra.values():
        b += v
    return svg(800, 650, "首輪の配線（第1段）", b)


def collar_sch():
    b = []
    rows_r = [(0, "21", "GP16"), (1, "22", "GP17"), (2, "24", "GP18"), (3, "25", "GP19"), (5, "36", "3V3(OUT)"),
              (6, "38", "GND"), (8, "39", "VSYS"), (10, "31", "GP26")]
    rows_l = [(0, "6", "GP4"), (1, "7", "GP5")]
    pitch = 30
    rp, pin, h = box(330, 70, 110, 1, rows_r, 11, pitch, "ピコ")
    lp, lpin, _ = box(330, 70, 110, -1, rows_l, 11, pitch, "ピコ")
    b += rp + [x for x in lp if not x.startswith('<rect')]
    pin |= lpin
    # U2 MPU-6050（左）
    up, upin, _ = ic(90, 70, 90, [], [("", "SDA"), ("", "SCL"), ("", "VCC"), ("", "GND")], "U2", "MPU-6050（GY-521）", pitch=pitch)
    b += up
    b += [wire(upin["SDA"], pin["GP4"]), wire(upin["SCL"], pin["GP5"])]
    xv, yv = upin["VCC"]
    b += [wire((xv, yv), (xv + 24, yv))] + pwr(xv + 24, yv, "3V3", POWER)
    xg, yg = upin["GND"]
    b += [wire((xg, yg), (xg + 24, yg))] + gnd(xg + 24, yg)
    # U3 microSD（右）
    sp, spin, _ = ic(610, 70, 90, [("", "MISO"), ("", "CS"), ("", "SCK"), ("", "MOSI")], [("", "3V3"), ("", "GND")], "U3",
                     "microSD のモジュール", pitch=pitch)
    b += sp
    for a, z in (("GP16", "MISO"), ("GP17", "CS"), ("GP18", "SCK"), ("GP19", "MOSI")):
        b.append(wire(pin[a], spin[z]))
    xv, yv = spin["3V3"]
    b += [wire((xv, yv), (xv + 20, yv))] + pwr(xv + 20, yv, "3V3", POWER)
    xg, yg = spin["GND"]
    b += [wire((xg, yg), (xg + 20, yg))] + gnd(xg + 20, yg)
    # ピコの 3V3(OUT) と GND
    x3, y3 = pin["3V3(OUT)"]
    b += [wire((x3, y3), (x3 + 30, y3))] + pwr(x3 + 30, y3, "3V3", POWER)
    xg, yg = pin["GND"]
    b += [wire((xg, yg), (xg + 30, yg))] + gnd(xg + 30, yg)
    # VSYS ← D1 ← 電池の ＋（B）。B から R1 → GP26 → R2・C1 → GND
    xs, ys = pin["VSYS"]
    cx = xs + 45
    b += [f'<g transform="translate({2 * cx} 0) scale(-1 1)">', *diode_h(xs, xs + 90, ys), "</g>"]
    b += [text(cx, ys - 16, "D1", 12, "middle", 700), text(cx, ys + 26, "1N5819", 11, "middle", 400, SUB)]
    xb = xs + 150
    b += [wire((xs + 90, ys), (xb + 90, ys)), dot(xb, ys)]
    # 電池（縦、上が ＋）
    xbat = xb + 90
    cy = ys + 60
    b += [wire((xbat, ys), (xbat, cy - 15)), wire((xbat, cy + 15), (xbat, ys + 120))]
    for dy in (-15, 5):
        b += [line(xbat - 14, cy + dy, xbat + 14, cy + dy, INK, W), line(xbat - 7, cy + dy + 10, xbat + 7, cy + dy + 10, INK, W + 2)]
    b += [text(xbat - 18, cy - 12, "+", 13, "end", 700), text(xbat + 22, cy - 2, "BT1", 12, "start", 700),
          text(xbat + 22, cy + 14, "単3 リチウム×3", 11, "start", 400, SUB)] + gnd(xbat, ys + 120)
    xa, ya = pin["GP26"]
    b += res(xb, ys, xb, ya, "R1", "100kΩ")
    b += [wire((xa, ya), (xb, ya)), dot(xb, ya)]
    b += res(xb, ya, xb, ya + 70, "R2", "100kΩ") + gnd(xb, ya + 70)
    xc = xa + 60
    b += [dot(xc, ya)] + cap(xc, ya, ya + 70, "C1", "0.1µF", right=False) + gnd(xc, ya + 70)
    b.append(text(420, ya + 128, "同じ名前の記号（3V3・GND）どうしは、つながっている", 12, "middle", 400, SUB))
    return svg(840, ya + 148, "首輪の回路図（第1段）", b)


# ---------------------------------------------------------------- ケースの中の並び
def dim_h(x1, x2, y, label, ext=0):
    """横の寸法線（両はしに矢印）"""
    return [line(x1, y, x2, y, SUB, 1.2),
            f'<path d="M{x1} {y} l8 -4 v8 Z M{x2} {y} l-8 -4 v8 Z" fill="{SUB}"/>',
            line(x1, y - 6 - ext, x1, y + 6, SUB, 1), line(x2, y - 6 - ext, x2, y + 6, SUB, 1),
            text((x1 + x2) / 2, y - 6, label, 12, "middle", 700, SUB)]


def dim_v(x, y1, y2, label):
    return [line(x, y1, x, y2, SUB, 1.2),
            f'<path d="M{x} {y1} l-4 8 h8 Z M{x} {y2} l-4 -8 h8 Z" fill="{SUB}"/>',
            line(x - 6, y1, x + 6, y1, SUB, 1), line(x - 6, y2, x + 6, y2, SUB, 1),
            text(x - 8, (y1 + y2) / 2 + 4, label, 12, "end", 700, SUB)]


def collar_case():
    b = []
    k = 3.6                                     # 1mm = 3.6px
    # ---- 上から（ふたを外した所）
    ox, oy = 90, 100
    W_, D_ = 100 * k, 68 * k
    b.append(text(ox, oy - 40, "上から（ふたを外した所）", 13, "start", 700))
    b.append(f'<rect x="{ox}" y="{oy}" width="{W_}" height="{D_}" rx="{6 * k}" fill="#eef3f6" stroke="{INK}" stroke-width="2"/>')
    for cx, cy in ((ox + 6 * k, oy + 6 * k), (ox + W_ - 6 * k, oy + 6 * k), (ox + 6 * k, oy + D_ - 6 * k), (ox + W_ - 6 * k, oy + D_ - 6 * k)):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{2.5 * k}" fill="#ffffff" stroke="{SUB}" stroke-width="1.5"/>')   # ふたのねじ穴
    # 電池ボックス（基板の下。点線）
    b.append(f'<rect x="{ox + 21 * k}" y="{oy + 10.5 * k}" width="{58 * k}" height="{47 * k}" rx="6" fill="none" stroke="{SUB}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    # 乾燥剤 60×50（電池と基板の間。はしが基板の外に出る）
    b += [f'<rect x="{ox + 25 * k}" y="{oy + 4 * k}" width="{50 * k}" height="{60 * k}" rx="6" fill="#ffffff" stroke="{SUB}" stroke-width="1.5"/>',
          text(ox + 34 * k, oy + 8.6 * k, "乾燥剤", 10, "middle", 700, SUB)]
    # 基板（72×47.5）
    bx0, by0 = ox + 14 * k, oy + 10.25 * k
    b.append(f'<rect x="{bx0}" y="{by0}" width="{72 * k}" height="{47.5 * k}" rx="4" fill="#d9c08a" fill-opacity="0.85" stroke="#9c8350"/>')
    for sx, sy in ((3.5, 3.5), (68.5, 3.5), (3.5, 44), (68.5, 44)):
        b.append(f'<circle cx="{bx0 + sx * k}" cy="{by0 + sy * k}" r="{1.7 * k}" fill="#8a8f98"/>')            # スペーサー
    # ピコ（51×21）
    b += [f'<rect x="{bx0 + 10 * k}" y="{by0 + 3 * k}" width="{51 * k}" height="{21 * k}" rx="4" fill="{PICO}"/>',
          text(bx0 + 35.5 * k, by0 + 15 * k, "ピコ", 13, "middle", 700, "#ffffff")]
    # GY-521（21×16）と軸
    gx, gy = bx0 + 6 * k, by0 + 28 * k
    b += [f'<rect x="{gx}" y="{gy}" width="{21 * k}" height="{16 * k}" rx="3" fill="#2f5fa8"/>',
          text(gx + 10.5 * k, gy + 7 * k, "GY-521", 11, "middle", 700, "#ffffff")]
    ax0, ay0 = gx + 6 * k, gy + 12 * k
    b += [line(ax0, ay0, ax0 + 11 * k, ay0, "#ffffff", 2), f'<path d="M{ax0 + 11 * k} {ay0 - 4} l8 4 l-8 4 Z" fill="#ffffff"/>',
          text(ax0 + 12 * k, ay0 - 5, "x", 11, "start", 700, "#ffffff")]
    # microSD（18×20）
    b += [f'<rect x="{bx0 + 30 * k}" y="{by0 + 27 * k}" width="{18 * k}" height="{18 * k}" rx="3" fill="{MOD}"/>',
          text(bx0 + 39 * k, by0 + 37.5 * k, "SD", 11, "middle", 700, "#ffffff")]
    # RAK3172（第2段、点線）
    b += [f'<rect x="{bx0 + 51 * k}" y="{by0 + 27 * k}" width="{18 * k}" height="{18 * k}" rx="3" fill="#ffffff" stroke="#7b4fd6" stroke-width="2" stroke-dasharray="5 3"/>',
          text(bx0 + 60 * k, by0 + 35 * k, "RAK", 11, "middle", 700, "#7b4fd6"), text(bx0 + 60 * k, by0 + 41 * k, "3172", 11, "middle", 700, "#7b4fd6")]
    # 通気ベント（下向きの面＝図の手前の辺）
    b += [f'<rect x="{ox + 70 * k}" y="{oy + D_ - 2}" width="{12 * k}" height="{4 * k}" rx="3" fill="#8a8f98"/>',
          text(ox + 76 * k, oy + D_ + 4 * k + 16, "通気ベント（M12）", 11, "middle", 700)]
    for bz in (5, 63):                           # 首輪に止めるボルトの頭
        b.append(f'<circle cx="{ox + 50 * k}" cy="{oy + bz * k}" r="{3.5 * k}" fill="#b8bec4" stroke="{SUB}"/>')
    b.append(text(ox + 50 * k, oy + D_ + 4 * k + 16, "ボルト", 11, "middle", 700, SUB))
    # 前の矢印
    b += [line(ox + W_ + 20, oy + D_ / 2, ox + W_ + 70, oy + D_ / 2, "#e8590c", 3),
          f'<path d="M{ox + W_ + 70} {oy + D_ / 2 - 7} l12 7 l-12 7 Z" fill="#e8590c"/>',
          text(ox + W_ + 52, oy + D_ / 2 - 12, "前（牛の頭の方）", 12, "middle", 700, "#e8590c")]
    b += dim_h(ox, ox + W_, oy - 14, "100")
    b += dim_v(ox - 16, oy, oy + D_, "68")
    # ---- 横から
    sy = oy + D_ + 110
    H_ = 50 * k
    b.append(text(ox, sy - 22, "横から（切った所）", 13, "start", 700))
    lid = 9 * k
    b += [f'<rect x="{ox}" y="{sy}" width="{W_}" height="{lid}" rx="6" fill="#dfeaf2" fill-opacity="0.7" stroke="{INK}" stroke-width="2"/>',
          f'<rect x="{ox}" y="{sy + lid}" width="{W_}" height="{H_ - lid}" rx="6" fill="#eef3f6" stroke="{INK}" stroke-width="2"/>',
          f'<rect x="{ox + 3 * k}" y="{sy + lid - 3}" width="{W_ - 6 * k}" height="6" rx="3" fill="#e8590c"/>']                     # パッキン
    b.append(text(ox + W_ + 12, sy + lid + 4, "パッキン", 11, "start", 700, "#e8590c"))
    # アンテナ（ふたの裏）
    b += [f'<rect x="{ox + 20 * k}" y="{sy + 2 * k}" width="{40 * k}" height="{1.5 * k}" rx="2" fill="#7b4fd6"/>',
          text(ox + W_ + 12, sy + 3 * k + 4, "アンテナ（第2段・ふたの裏）", 11, "start", 700, "#7b4fd6")]
    floor = sy + H_ - 2.5 * k
    # 首輪とボルト
    belt_y = sy + H_ + 4
    b += [f'<rect x="{ox + 25 * k}" y="{belt_y}" width="{50 * k}" height="{2.4 * k}" rx="3" fill="#355e3b"/>',
          text(ox + 77 * k, belt_y + 2.4 * k + 16, "首輪（50mm 幅。紙の奥へ首を回る）", 11, "start", 700, "#355e3b")]
    for bx in (ox + 50 * k,):                    # 2本（手前と奥）。電池ボックスの外
        b += [f'<rect x="{bx - 2 * k}" y="{floor - 1.5 * k}" width="{4 * k}" height="{1.5 * k}" fill="#8a8f98"/>',
              f'<rect x="{bx - 0.9 * k}" y="{floor - 1.5 * k}" width="{1.8 * k}" height="{belt_y + 2.4 * k + 4 * k - floor + 1.5 * k}" fill="#8a8f98"/>',
              f'<rect x="{bx - 3.5 * k}" y="{belt_y + 2.4 * k}" width="{7 * k}" height="{1 * k}" fill="#b8bec4"/>',
              f'<rect x="{bx - 2.5 * k}" y="{belt_y + 3.4 * k}" width="{5 * k}" height="{2.6 * k}" rx="2" fill="#6c7279"/>']
    b.append(text(ox - 46, belt_y + 3 * k + 22, "ステンレスのボルト M4（手前と奥に2本）", 11, "start", 700, SUB))
    # 電池ボックス（底）
    b += [f'<rect x="{ox + 21 * k}" y="{floor - 16 * k}" width="{58 * k}" height="{16 * k}" rx="4" fill="#3a3f47"/>',
          text(ox + 50 * k, floor - 6 * k, "電池ボックス", 11, "middle", 700, "#ffffff")]
    # 乾燥剤（電池ボックスの上 16mm と基板の下 20mm の間）
    b += [f'<rect x="{ox + 25 * k}" y="{floor - 19.3 * k}" width="{50 * k}" height="{2.6 * k}" rx="4" fill="#ffffff" stroke="{SUB}" stroke-width="1.5"/>',
          line(ox + 75 * k, floor - 18 * k, ox + W_ + 8, floor - 7 * k, SUB, 1),
          text(ox + W_ + 12, floor - 7 * k + 4, "乾燥剤 5g（電池と基板の間）", 11, "start", 700, SUB)]
    # スペーサーと基板
    board_y = floor - 21.6 * k                  # スペーサー 20mm ＋ 基板 1.6mm
    for sx in (17.5, 82.5):
        b.append(f'<rect x="{ox + sx * k - 1.5 * k}" y="{board_y + 1.6 * k}" width="{3 * k}" height="{floor - board_y - 1.6 * k}" fill="#8a8f98"/>')
    b += [f'<rect x="{ox + 14 * k}" y="{board_y}" width="{72 * k}" height="{1.6 * k}" fill="#d9c08a" stroke="#9c8350"/>',
          f'<rect x="{ox + 24 * k}" y="{board_y - 9 * k}" width="{51 * k}" height="{1.2 * k}" fill="{PICO}"/>',
          f'<rect x="{ox + 26 * k}" y="{board_y - 8 * k}" width="{2 * k}" height="{8 * k}" fill="#15181d"/>',
          f'<rect x="{ox + 71 * k}" y="{board_y - 8 * k}" width="{2 * k}" height="{8 * k}" fill="#15181d"/>',
          f'<rect x="{ox + 20 * k}" y="{board_y - 2 * k}" width="{21 * k}" height="{2 * k}" fill="#2f5fa8"/>']
    b.append(text(ox + W_ + 12, board_y + 4, "基板（ピコ・GY-521・SD）", 11, "start", 700))
    b.append(text(ox + W_ + 12, board_y + 22, "スペーサー 20mm で底に止める", 11, "start", 400, SUB))
    b += dim_v(ox - 16, sy, sy + H_, "50")
    return svg(780, belt_y + 3 * k + 50, "ケースの中の並び（単位 mm）", b)


# ---------------------------------------------------------------- RAK3172
RAK_ROWS = [("3V3（36番）", "3V3", "J4-9・足24", POWER), ("GND（38番）", "GND", "J4-4・足23", GND),
            ("GP8（11番）", "UART2_RX", "J4-8・足1", UART), ("GP9（12番）", "UART2_TX", "J4-7・足2", UART),
            ("GP10（14番）", "RST", "J4-3・足22", "#8a8f98")]


def rak_layout():
    """RAK3172 の配線図の部品と線（動画でも使う）。名前: pwr（3V3・GND）、uart（RX・TX）、rst"""
    parts, wires = [], []
    px, rx = 200, 520
    ys = [96 + i * 44 for i in range(5)]
    parts += [f'<rect x="30" y="60" width="{px - 30}" height="{ys[-1] - 60 + 36}" rx="8" fill="{PICO}"/>',
              text(70, (60 + ys[-1] + 36) / 2 - 4, "ピコ", 16, "middle", 700, "#ffffff"),
              text(70, (60 + ys[-1] + 36) / 2 + 16, "Pico 2 W", 12, "middle", 700, "#d8f0de")]
    parts += [f'<rect x="{rx}" y="60" width="240" height="{ys[-1] - 60 + 36}" rx="8" fill="#20304f"/>',
              f'<rect x="{rx + 130}" y="110" width="80" height="80" rx="4" fill="#c9ced6"/>',
              text(rx + 170, 146, "RAK3172", 12, "middle", 700),
              text(rx + 170, 216, "RAK3272S", 12, "middle", 700, "#ffffff"),
              f'<circle cx="{rx + 200}" cy="120" r="7" fill="#e0a800"/>']
    ant = [f'<path d="M{rx + 200} 120 C {rx + 230} 110, {rx + 250} 80, {rx + 262} 64" stroke="#3a3f47" stroke-width="3" fill="none"/>',
           f'<rect x="{rx + 256}" y="20" width="12" height="46" rx="5" fill="#2b2f36"/>',
           text(rx + 252, 32, "アンテナ", 12, "end", 700)]
    names = ["pwr", "pwr", "uart", "uart", "rst"]
    for (pico, rak, where, color), y, name in zip(RAK_ROWS, ys, names):
        parts += [text(px - 10, y + 4, pico, 12, "end", 700, "#ffffff"), pin_dot(px, y),
                  pin_dot(rx, y), text(rx + 12, y + 4, rak, 12, "start", 700, "#ffffff"), text(rx - 10, y - 8, where, 10, "end", 400, SUB)]
        wires.append((name, color, [(px + 6, y), (rx - 6, y)]))
    note = text(360, ys[-1] + 70, "TX と RX はたすきに（ピコの TX → RAK3172 の RX）。RAK3172 は 3.6V まで", 12, "middle", 400, SUB)
    return parts, wires, {"ant": ant, "note": [note]}, ys[-1]


def rak_wiring():
    parts, wires, extra, y_last = rak_layout()
    b = list(parts) + extra["ant"]
    for _, color, pts in wires:
        b += halo(path_d(pts), color)
    b += extra["note"]
    return svg(800, y_last + 92, "RAK3172 の配線（首輪のピコも、基地局の Pico 2 W も同じ）", b)


def rak_sch():
    pitch = 34
    b, pp, h = box(170, 70, 100, 1, [(0, "11", "GP8"), (1, "12", "GP9"), (2, "14", "GP10"), (3, "36", "3V3(OUT)"), (4, "38", "GND")],
                   5, pitch, "ピコ（Pico 2 W）")
    c, cp, _ = box(500, 70, 110, -1, [(0, "1", "UART2_RX"), (1, "2", "UART2_TX"), (2, "22", "RST"), (3, "24", "VDD"), (4, "23", "GND")],
                   5, pitch, "U4", "RAK3172")
    b += c
    for a, z in (("GP8", "UART2_RX"), ("GP9", "UART2_TX"), ("GP10", "RST"), ("3V3(OUT)", "VDD"), ("GND", "GND")):
        b.append(wire(pp[a], cp[z]))
    b += [text(380, pp["GP8"][1] - 6, "TX → RX", 11, "middle", 400, SUB), text(380, pp["GP9"][1] - 6, "RX ← TX", 11, "middle", 400, SUB)]
    # アンテナの記号
    ax, ay = 610, 70 + 14
    b += [wire((ax, ay), (ax + 40, ay), (ax + 40, ay - 30)),
          f'<path d="M{ax + 28} {ay - 50} L{ax + 52} {ay - 50} L{ax + 40} {ay - 30} Z" fill="none" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>',
          text(ax + 60, ay - 36, "ANT", 12, "start", 700)]
    b.append(text(380, 70 + h + 50, "足の番号は RAK3172（部品だけ）のもの。RAK3272S では J4 のピンにつなぐ", 12, "middle", 400, SUB))
    return svg(760, 70 + h + 70, "RAK3172 の回路図", b)


def main():
    figs = {"imu-wiring": imu_wiring, "collar-wiring": collar_wiring, "collar-sch": collar_sch, "collar-case": collar_case,
            "rak-wiring": rak_wiring, "rak-sch": rak_sch}
    for name, make in figs.items():
        (OUT / f"{name}.svg").write_text(make())
    print("・".join(f"{n}.svg" for n in figs), "を作りました")


if __name__ == "__main__":
    main()
