# Appendix I. Building a cow behaviour sensor

![A cow wearing a collar (New Zealand)](images/h-collar.jpg)

We build a collar whose acceleration sensor (IMU) on the cow's neck tells resting, eating, ruminating and walking apart. Every 5 minutes it sends the result by LoRa radio to a base station in the barn. There is one base station per free-stall barn: it receives the hundreds of cows in that barn and gathers them on one PC over the barn's Wi-Fi. We also cover how to protect the sensor inside from rain, manure, knocks against the fences and curious cows.

We build it in two stages.

| Stage | What the collar does | Base station |
| --- | --- | --- |
| Stage 1 | Logs raw acceleration and rotation to a microSD card. You match it with video, label it, and build the model | Not needed |
| Stage 2 | Classifies the behaviour every 2 s and sends the 5-minute totals by LoRa (RAK3172) | A Pico 2 W and a RAK3172. Passes what it receives to the PC over Wi-Fi |

> What actually happened: a prototype built like stage 1 (raw IMU data to SD) was worn on a person's neck, and the log could tell chewing gum, not chewing, lying down, sitting and walking around apart (November 2026). Chewing shows up in the neck's acceleration.

## The whole system

![The finished system in 3D (tap a part for its name and size, 🧩 Exploded to spread out the inside)](3d/collar.html?en)

```text
Collar (on top of the neck)              Base station (barn post, 3 m up)        Home/office
 MPU-6050 → Pico → RAK3172  ── LoRa 920 MHz ──→ RAK3172 → Pico 2 W  ── Wi-Fi ──→ PC (receiver.py)
 (stage 1 logs to microSD)
```

| Where | What it does | Power |
| --- | --- | --- |
| Collar | Measures acceleration at 25 Hz. Classifies every 2 s and sends the 5-minute totals (20 bytes) | 3 AA lithium batteries |
| Base station | One per barn. Receives every collar in that barn, turns each packet into one line of text and sends it over Wi-Fi. The PC stores and shows it | USB AC adapter |
| PC | `receiver.py` (below) keeps a CSV per cow per day, which you can view on a phone | — |

The collar classifies on board and sends only the results because sending raw acceleration would keep the radio on much longer, and the battery would not last (Chapter 18).

## What you need

### The collar (used in both stages)

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:cow-pico] | Pico | 1 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://www.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | A second one, apart from Appendix H. No wireless needed |
| [buy:cow-gy521] | MPU-6050 module (GY-521) | 1 | [Amazon](https://www.amazon.co.jp/s?k=GY-521+MPU-6050) · [AliExpress](https://www.aliexpress.com/w/wholesale-gy-521-mpu6050.html) | The same as in Chapter 11. Measures acceleration and rotation |
| [buy:cow-sdmod] | microSD module (3.3 V, SPI) | 1 | [Amazon](https://www.amazon.co.jp/s?k=microSD+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB+SPI+3.3V) · [AliExpress](https://www.aliexpress.com/w/wholesale-micro-sd-card-module-spi-3.3v.html) | The small 6-pin kind. Avoid the bigger 5 V kind (with a regulator and a 74LVC125): it draws a few mA even while idle |
| [buy:cow-sdcard] | microSD card (8–32 GB, high endurance) | 2 | [Amazon](https://www.amazon.co.jp/s?k=microSD+32GB+%E9%AB%98%E8%80%90%E4%B9%85) · [AliExpress](https://www.aliexpress.com/w/wholesale-high-endurance-microsd-32gb.html) | About 100 MB a day. Swap the two |
| [buy:cow-lithium] | AA lithium batteries | 6 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%AA%E3%83%81%E3%82%A6%E3%83%A0%E4%B9%BE%E9%9B%BB%E6%B1%A0+%E5%8D%983) · [AliExpress](https://www.aliexpress.com/w/wholesale-lithium-aa-battery.html) | Keep their voltage in the cold, and are light. Do not use rechargeables |
| [buy:cow-batbox] | 3 × AA battery box (with switch) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E6%B1%A0%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+%E5%8D%983+3%E6%9C%AC+%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81) · [AliExpress](https://www.aliexpress.com/w/wholesale-3-aa-battery-holder-switch.html) | The same as in Appendix G |
| [buy:cow-1n5819] | Schottky diode 1N5819 | 1 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://www.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | From the battery to VSYS, so it does not clash with USB |
| [buy:cow-100k] | 100 kΩ resistor | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E6%8A%B5%E6%8A%97+100k%CE%A9) · [AliExpress](https://www.aliexpress.com/w/wholesale-100k-ohm-resistor.html) | Halve the battery voltage so GP26 can measure it |
| [buy:cow-cap104] | 0.1 µF ceramic capacitor | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E7%A9%8D%E5%B1%A4%E3%82%BB%E3%83%A9%E3%83%9F%E3%83%83%E3%82%AF%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+0.1uF) · [AliExpress](https://www.aliexpress.com/w/wholesale-0.1uf-ceramic-capacitor.html) | Steadies the voltage on GP26 |
| [buy:cow-breadboard] | Breadboard and jumper wires | 1 set | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95+%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-half-breadboard-jumper-wire.html) | For testing on the desk |
| [buy:cow-uboard] | Perfboard (72 × 47.5 mm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%A6%E3%83%8B%E3%83%90%E3%83%BC%E3%82%B5%E3%83%AB%E5%9F%BA%E6%9D%BF+C%E3%82%BF%E3%82%A4%E3%83%97) · [AliExpress](https://www.aliexpress.com/w/wholesale-prototype-pcb-70x50.html) | Solder what goes on the cow: jumper wires shake loose from a breadboard |
| [buy:cow-socket] | Pin sockets (1 × 20) | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%94%E3%83%B3%E3%82%BD%E3%82%B1%E3%83%83%E3%83%88+1x20) · [AliExpress](https://www.aliexpress.com/w/wholesale-pin-socket-1x20-2.54.html) | So the Pico can be plugged in and out |
| [buy:cow-spacer] | M3 standoffs (20 mm) and screws, stainless | 4 sets | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B5%E3%83%BC+M3+20mm+%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-m3-standoff-20mm-stainless.html) | Hold the board above the battery box |

![MPU-6050 module (GY-521)](images/mpu6050.jpg)

### The case and the protection

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:cow-case] | Waterproof case (IP67, 100 × 68 × 50 mm, clear lid) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%82%B1%E3%83%BC%E3%82%B9+IP67+100x68x50) · [AliExpress](https://www.aliexpress.com/w/wholesale-ip67-junction-box-100x68x50-transparent.html) | With a rubber gasket in the lid. A clear lid lets you see the LED |
| [buy:cow-vent] | Waterproof vent (M12, IP68) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4+%E9%80%9A%E6%B0%97%E3%83%99%E3%83%B3%E3%83%88+M12) · [AliExpress](https://www.aliexpress.com/w/wholesale-m12-waterproof-breathable-vent.html) | A screw with a membrane that passes air but not water |
| [buy:cow-silica] | Desiccant (5 g silica gel packs) | 10 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%AB%E3%82%B2%E3%83%AB+5g) · [AliExpress](https://www.aliexpress.com/w/wholesale-silica-gel-5g.html) | Use a new one each time you open the lid |
| [buy:cow-coat] | Conformal coating for circuit boards | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B9%BF+%E3%82%B3%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E5%89%A4+%E5%9F%BA%E6%9D%BF) · [AliExpress](https://www.aliexpress.com/w/wholesale-conformal-coating-pcb.html) | Protects legs and solder from condensation and ammonia |
| [buy:cow-foam] | Foam tape and outdoor double-sided tape | some | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B8%E3%83%86%E3%83%BC%E3%83%97+%E4%B8%A1%E9%9D%A2%E3%83%86%E3%83%BC%E3%83%97+%E5%B1%8B%E5%A4%96) · [AliExpress](https://www.aliexpress.com/w/wholesale-foam-tape-outdoor.html) | Keeps the battery box from moving |
| [buy:cow-collar] | Cow collar (50 mm nylon, with buckle) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E7%89%9B+%E9%A6%96%E8%BC%AA+%E3%83%8A%E3%82%A4%E3%83%AD%E3%83%B3+%E3%83%90%E3%83%83%E3%82%AF%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-cow-collar-nylon-buckle.html) | Farm supply shops have them. Choose an adjustable one |
| [buy:cow-weight] | Counterweight (steel or stainless plate, about 0.5 kg) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88+%E7%A9%B4%E3%81%82%E3%81%8D+500g) · [AliExpress](https://www.aliexpress.com/w/wholesale-stainless-steel-plate-holes.html) | Goes at the bottom of the collar. Never lead: cows lick it and get poisoned |
| [buy:cow-bolt] | Stainless M4 × 20 bolts, nylon lock nuts, large washers | 4 sets | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%83%9C%E3%83%AB%E3%83%88+M4+20mm+%E3%83%8A%E3%82%A4%E3%83%AD%E3%83%B3%E3%83%8A%E3%83%83%E3%83%88) · [AliExpress](https://www.aliexpress.com/w/wholesale-m4-stainless-bolt-nylon-nut.html) | Fix the case and the weight to the collar. Nylon lock nuts do not shake loose |

### Added in stage 2 (collar and base station)

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:cow-rak] | RAK3172 (AS923, for Japan; -T preferred) | 2 | [Amazon](https://www.amazon.co.jp/s?k=RAK3172) · [AliExpress](https://www.aliexpress.com/w/wholesale-rak3172.html) | One for the collar and one for the base station. For a breadboard, the RAK3272S breakout with 2.54 mm pins is easier |
| [buy:cow-ant-fpc] | 920 MHz antenna (IPEX, stick-on) | 1 | [Amazon](https://www.amazon.co.jp/s?k=920MHz+%E3%82%A2%E3%83%B3%E3%83%86%E3%83%8A+IPEX) · [AliExpress](https://www.aliexpress.com/w/wholesale-915mhz-fpc-antenna-ipex.html) | Goes inside the collar case, on the lid (no hole) |
| [buy:cow-picow] | Pico 2 W (a Pico W also works) | 1 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico+2+W) · [AliExpress](https://www.aliexpress.com/w/wholesale-raspberry-pi-pico-2w.html) | The base station. Passes what it receives to the PC over Wi-Fi |
| [buy:cow-ant-sma] | 920 MHz antenna (SMA) and an IPEX-to-SMA bulkhead cable | 1 set | [Amazon](https://www.amazon.co.jp/s?k=920MHz+%E3%82%A2%E3%83%B3%E3%83%86%E3%83%8A+SMA) · [AliExpress](https://www.aliexpress.com/w/wholesale-915mhz-antenna-sma.html) | Stands on top of the base station case |
| [buy:cow-basecase] | Waterproof case (about 150 × 100 × 70 mm) and a PG7 cable gland | 1 set | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%82%B1%E3%83%BC%E3%82%B9+150x100x70+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89+PG7) · [AliExpress](https://www.aliexpress.com/w/wholesale-waterproof-junction-box-150x100x70.html) | Holds the base station. The USB cable goes through the gland |
| [buy:cow-usbpsu] | USB AC adapter (5 V 1 A, PSE mark) and a long USB cable | 1 set | [Amazon](https://www.amazon.co.jp/s?k=USB+AC+%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+5V+1A+PSE) · [AliExpress](https://www.aliexpress.com/w/wholesale-usb-charger-5v-1a.html) | Powers the base station. Plugs into the outlet of the branch socket below |
| [buy:cow-bulbtap] | Branch socket with an outlet (E26, pull switch, PSE mark) | 1 | [Amazon](https://www.amazon.co.jp/s?k=E26+%E5%88%86%E5%B2%90%E3%82%BD%E3%82%B1%E3%83%83%E3%83%88+%E3%82%B3%E3%83%B3%E3%82%BB%E3%83%B3%E3%83%88%E4%BB%98%E3%81%8D+%E3%83%97%E3%83%AB%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81) · home centre | Screws into the ceiling bulb socket and splits it into a bulb socket and an outlet. Pick one whose pull switch turns off only the light. Buy a Japanese 100 V one from a shop in Japan |
| [buy:cow-tester] | Multimeter (that measures current) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-digital-multimeter.html) | Measures the collar's current (Chapter 2) |

- Choose the RAK3172 for Japan (AS923-1 Japan). A `-T` in the name means it has a TCXO, whose frequency drifts less in the cold. `-SM-I` means it has an IPEX antenna socket
- The RAK3172 is a small part with half-holes along its edges as pins. For a breadboard, the RAK3272S breakout with 2.54 mm pins is easier. With the bare module, solder thin wires to the five pads you use (table below)

## Getting data from the IMU

Before building the collar, connect only the IMU board to the Pico and check that acceleration and rotation numbers come out. The steps are the same for the small 7-pin board in the photo below (3V3, GND, INT1, CS, SCL, SDA, SDO) and for the GY-521 (MPU-6050) from Chapter 11. The printing on the board does not tell you which chip is on it, so the program reads the chip's name and identifies it.

![The IMU board (7 pins, printed side). The chip is on the back](images/imu-board.jpg)

You need a Pico, the IMU board, 6 female-to-female jumper wires (a socket on both ends), a USB cable and a multimeter. If the board has no pins yet, solder a pin header on first (Chapter 2).

### Connect the IMU board

![Connecting the IMU board (7 pins)](images/en/imu-wiring.svg)

![Video: connecting the IMU board to the upside-down Pico one wire at a time and checking along the way](videos/en/imu-wiring.mp4)

Do not put the Pico into a breadboard: turn it upside down so its pins point up. The pin names (GP4, GND and so on) are printed on the back. Connect the board's pins straight to the Pico's pins with female-to-female wires. With wires, you can also hold the board and tilt or turn it while you test.

| IMU board | On a GY-521 | Pico pin |
| --- | --- | --- |
| 3V3 | VCC | 3V3(OUT) (pin 36) |
| GND | GND | GND (pin 38) |
| SDA | SDA | GP4 (pin 6) |
| SCL | SCL | GP5 (pin 7) |
| SDO | (none) | GND (pin 8) |
| CS | (none) | GP6 (pin 9) |
| INT1 | INT | Leave unconnected |

1. Turn the Pico upside down, pins pointing up
2. Unplug USB. Connect the board's 3V3 to pin 36, and GND to pin 38
3. Plug in USB, set the multimeter to DC volts (V⎓) and measure between the board's 3V3 and GND pins. **About 3.3 V** means success
4. Unplug USB. Connect the board's SDA to pin 6, and SCL to pin 7
5. Connect the board's SDO to pin 8, and CS to pin 9

| Voltage in step 3 | Cause and fix |
| --- | --- |
| 0 V | A wire is loose, or is on the wrong pin. Compare with the figure and the names on the back of the Pico |
| About 5 V | It is on pin 39 (VSYS) or 40 (VBUS) instead of pin 36. Unplug USB at once and fix it |

| Connection | Meaning |
| --- | --- |
| CS → GP6 | The chip on this board can talk two ways, I2C and SPI. With CS at 3.3 V it talks I2C. The Pico's 3.3 V pin (pin 36) is used for the board's 3V3, so the program puts 3.3 V out on GP6 |
| SDO → GND | Sets the last digit of the I2C address. On GND it is 0x6A or 0x68 (depending on the chip). Left unconnected, the address is not fixed |

### Flash it and look at the data

1. In VS Code, click the Pico icon on the left, then **New C/C++ Project** under Quick Access (Chapter 4)
2. Set up the screen that opens as numbered in the photo

![The New C/C++ Project screen (numbers match the table below; the photo is from Appendix H, so ① shows crow; ④ and ⑤ are not ticked yet)](images/crow-new-project.png)

| No. | Item | Setting |
| --- | --- | --- |
| ① | Name | Type `imucheck`. It becomes the name of `imucheck.cpp` and `imucheck.uf2` |
| ② | Board type | Match your Pico (**Pico** for a Pico, **Pico 2** for a Pico 2) |
| ③ | Location | Press **Change** and pick the `dev` folder in your home folder (this makes `~/dev/imucheck`) |
| ④ | Console over USB | Tick it. `printf` reaches your PC (Serial Monitor) |
| ⑤ | Generate C++ code | Tick it. If left unticked you get `imucheck.c` (C language) |

Leave everything without a number as it is. I2C is added in step 4.

3. Press **Create** at the very bottom. If `imucheck.cpp` and `CMakeLists.txt` appear on the left, it worked
4. Open `CMakeLists.txt` from the list on the left. Near the bottom, change the 2 lines right under `# Add the standard library to the build` as below, then save with Ctrl+S (delete the `)` after `pico_stdlib` and add a `hardware_i2c)` line)

Before:

```cmake
target_link_libraries(imucheck
        pico_stdlib)
```

After:

```cmake
target_link_libraries(imucheck
        pico_stdlib
        hardware_i2c)
```

5. Open `imucheck.cpp` from the list on the left, select everything with Ctrl+A and delete it with Delete. Copy the program below with **Copy** at its top right, paste it, and save with Ctrl+S

```cpp
// Identify the chip on an IMU board and print acceleration and rotation
//
// Wiring (board → Pico)
//   3V3 → 3V3(OUT) (pin 36)     GND → GND (pin 38)
//   SDA → GP4 (pin 6)           SCL → GP5 (pin 7)
//   SDO → GND (pin 8, fixes the address)
//   CS  → GP6 (pin 9, set to 3.3 V so it talks I2C)
//   Leave INT1 unconnected
#include <cstdio>
#include "pico/stdlib.h"
#include "pico/stdio_usb.h"
#include "hardware/i2c.h"

constexpr uint SDA_PIN = 4;
constexpr uint SCL_PIN = 5;
constexpr uint CS_PIN = 6;    // puts 3.3 V on CS (the Pico has only one 3.3 V pin, pin 36)

enum class Kind { St, Icm42, Bmi160, Mpu, NoData };

struct Imu {
    uint8_t addr = 0;
    Kind kind = Kind::NoData;
    const char* name = nullptr;
};

static bool read_regs(uint8_t addr, uint8_t reg, uint8_t* buf, size_t n) {
    if (i2c_write_timeout_us(i2c0, addr, &reg, 1, true, 10000) != 1) return false;
    return i2c_read_timeout_us(i2c0, addr, buf, n, false, 10000) == static_cast<int>(n);
}

static bool write_reg(uint8_t addr, uint8_t reg, uint8_t value) {
    uint8_t d[2] = {reg, value};
    return i2c_write_timeout_us(i2c0, addr, d, 2, false, 10000) == 2;
}

static uint8_t read1(uint8_t addr, uint8_t reg) {
    uint8_t v = 0;
    read_regs(addr, reg, &v, 1);
    return v;
}

static int16_t le16(const uint8_t* p) { return static_cast<int16_t>(p[0] | (p[1] << 8)); }
static int16_t be16(const uint8_t* p) { return static_cast<int16_t>((p[0] << 8) | p[1]); }

// Does anything answer at this address? (try reading 1 byte)
static bool answers(uint8_t addr) {
    uint8_t v;
    return i2c_read_timeout_us(i2c0, addr, &v, 1, false, 10000) == 1;
}

// Read the name registers (WHO_AM_I) and identify the chip
static Imu identify(uint8_t addr) {
    Imu imu;
    imu.addr = addr;
    uint8_t st = read1(addr, 0x0F);    // ST's LSM6 family
    uint8_t tdk = read1(addr, 0x75);   // TDK (InvenSense) family
    uint8_t bosch = read1(addr, 0x00); // Bosch family

    if (addr == 0x6A || addr == 0x6B) {
        switch (st) {
            case 0x69: imu = {addr, Kind::St, "LSM6DS3"}; break;
            case 0x6A: imu = {addr, Kind::St, "LSM6DS3TR-C or LSM6DSL"}; break;
            case 0x6B: imu = {addr, Kind::St, "LSM6DSR or ISM330DHCX"}; break;
            case 0x6C: imu = {addr, Kind::St, "LSM6DSO family"}; break;
            case 0x70: imu.name = "LSM6DSV family (read differently, so not readable yet)"; break;
            default: break;
        }
    }
    if (imu.name == nullptr && (addr == 0x68 || addr == 0x69)) {
        switch (tdk) {
            case 0x68: imu = {addr, Kind::Mpu, "MPU-6050"}; break;
            case 0x70: imu = {addr, Kind::Mpu, "MPU-6500"}; break;
            case 0x71: imu = {addr, Kind::Mpu, "MPU-9250"}; break;
            case 0x73: imu = {addr, Kind::Mpu, "MPU-9255"}; break;
            case 0x11: imu = {addr, Kind::Mpu, "ICM-20600"}; break;
            case 0x12: imu = {addr, Kind::Mpu, "ICM-20602"}; break;
            case 0x47: imu = {addr, Kind::Icm42, "ICM-42688-P"}; break;
            case 0x42: imu = {addr, Kind::Icm42, "ICM-42605"}; break;
            default: break;
        }
        if (imu.name == nullptr) {
            switch (bosch) {
                case 0xD1: imu = {addr, Kind::Bmi160, "BMI160"}; break;
                case 0x24: imu.name = "BMI270 (needs a config file sent first, so not readable yet)"; break;
                case 0xEA: imu.name = "ICM-20948 (read differently, so not readable yet)"; break;
                default: break;
            }
        }
    }
    if (imu.name == nullptr) {
        printf("  0x%02X: unknown chip (0x0F=0x%02X  0x75=0x%02X  0x00=0x%02X)\n",
               addr, st, tdk, bosch);
    }
    return imu;
}

// Settings to start measuring
static bool start(const Imu& imu) {
    uint8_t a = imu.addr;
    switch (imu.kind) {
        case Kind::St:      // 104 Hz, ±2 g, ±250 °/s
            return write_reg(a, 0x12, 0x44) && write_reg(a, 0x10, 0x40) && write_reg(a, 0x11, 0x40);
        case Kind::Icm42: { // turn on accel and gyro (stays ±16 g, ±2000 °/s)
            bool ok = write_reg(a, 0x4E, 0x0F);
            sleep_ms(50);
            return ok;
        }
        case Kind::Bmi160: { // turn on accel and gyro (stays ±2 g, ±2000 °/s)
            bool ok = write_reg(a, 0x7E, 0x11);
            sleep_ms(5);
            ok = ok && write_reg(a, 0x7E, 0x15);
            sleep_ms(100);
            return ok;
        }
        case Kind::Mpu: {   // wake up, ±2 g, ±250 °/s
            bool ok = write_reg(a, 0x6B, 0x00) && write_reg(a, 0x1C, 0x00) && write_reg(a, 0x1B, 0x00);
            sleep_ms(100);
            return ok;
        }
        default:
            return false;
    }
}

// Read acceleration [g] and rotation [°/s]
static bool read_imu(const Imu& imu, float acc[3], float gyro[3]) {
    uint8_t d[14];
    switch (imu.kind) {
        case Kind::St:
            if (!read_regs(imu.addr, 0x22, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                gyro[i] = le16(&d[i * 2]) * 0.00875f;
                acc[i] = le16(&d[6 + i * 2]) * 0.000061f;
            }
            return true;
        case Kind::Icm42:
            if (!read_regs(imu.addr, 0x1F, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                acc[i] = be16(&d[i * 2]) / 2048.0f;
                gyro[i] = be16(&d[6 + i * 2]) / 16.4f;
            }
            return true;
        case Kind::Bmi160:
            if (!read_regs(imu.addr, 0x0C, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                gyro[i] = le16(&d[i * 2]) / 16.4f;
                acc[i] = le16(&d[6 + i * 2]) / 16384.0f;
            }
            return true;
        case Kind::Mpu:
            if (!read_regs(imu.addr, 0x3B, d, 14)) return false;
            for (int i = 0; i < 3; i++) {
                acc[i] = be16(&d[i * 2]) / 16384.0f;
                gyro[i] = be16(&d[8 + i * 2]) / 131.0f;
            }
            return true;
        default:
            return false;
    }
}

int main() {
    gpio_init(CS_PIN);              // first set CS to 3.3 V so the chip talks I2C
    gpio_set_dir(CS_PIN, GPIO_OUT);
    gpio_put(CS_PIN, 1);

    stdio_init_all();
    while (!stdio_usb_connected()) sleep_ms(100);   // wait until the PC's monitor connects
    sleep_ms(500);

    i2c_init(i2c0, 100 * 1000);
    gpio_set_function(SDA_PIN, GPIO_FUNC_I2C);
    gpio_set_function(SCL_PIN, GPIO_FUNC_I2C);
    gpio_pull_up(SDA_PIN);
    gpio_pull_up(SCL_PIN);

    // 1. Identify (repeat every second until found)
    Imu imu;
    while (true) {
        printf("Searching the I2C bus...\n");
        for (uint8_t addr = 0x08; addr < 0x78; addr++) {
            if (!answers(addr)) continue;
            printf("  0x%02X answered\n", addr);
            Imu found = identify(addr);
            if (found.name != nullptr) {
                printf("  → %s\n", found.name);
                if (found.kind != Kind::NoData && imu.name == nullptr) imu = found;
            }
        }
        if (imu.name != nullptr) break;
        printf("No IMU I can read. Check the wires\n\n");
        sleep_ms(1000);
    }

    // 2. Measure
    if (!start(imu)) {
        printf("Could not write the settings\n");
        return 0;
    }
    printf("\nReading %s (0x%02X). Tilt and turn the board\n", imu.name, imu.addr);
    printf("Lay it flat and still, and acceleration z is about 1.00 or -1.00\n\n");

    while (true) {
        float acc[3], gyro[3];
        if (read_imu(imu, acc, gyro)) {
            printf("accel x=%+5.2f y=%+5.2f z=%+5.2f g   gyro x=%+7.1f y=%+7.1f z=%+7.1f °/s\n",
                   acc[0], acc[1], acc[2], gyro[0], gyro[1], gyro[2]);
        } else {
            printf("Could not read\n");
        }
        sleep_ms(200);
    }
}
```

6. Plug in USB and flash with **Compile → Run (USB)**
7. In the **Serial Monitor** in the bottom panel, choose `/dev/ttyACM0` as the Port and press **Start Monitoring** (Chapter 4)

```text
Searching the I2C bus...
  0x6A answered
  → LSM6DS3TR-C or LSM6DSL

Reading LSM6DS3TR-C or LSM6DSL (0x6A). Tilt and turn the board
Lay it flat and still, and acceleration z is about 1.00 or -1.00

accel x=+0.01 y=-0.02 z=+1.00 g   gyro x=   +0.4 y=   -0.3 z=   +0.1 °/s
accel x=+0.02 y=-0.01 z=+1.00 g   gyro x=   +0.5 y=   -0.2 z=   +0.1 °/s
```

Success if a chip name appears on the `→` line and z is about 1.00 or -1.00 with the board lying flat (the chip name and numbers are examples; they differ between boards).

- Stand the board on its side and x or y changes to about ±1.00, because gravity (1 g) pulls on the axis that points down
- The rotation is large only while you turn the board. When it stops, it goes back near 0 (a small offset is normal)
- Shake the board and the acceleration goes above 1

| What appears | Cause and fix |
| --- | --- |
| Nothing | The program waits until the Serial Monitor connects. Choose the Port again and press **Start Monitoring** |
| No `answered` at all, and `No IMU I can read` repeats | Check for SDA (pin 6) and SCL (pin 7) swapped, and check 3V3, GND, SDO (pin 8) and CS (pin 9). Also check the solder on the board's pins (Chapter 2) |
| `unknown chip (0x0F=… 0x75=… 0x00=…)` | A chip this program does not know. Note the three values and look the chip up in datasheets |
| A name with `(… not readable yet)` | The name is known, but this program has no way to read that chip. Add how to read it |
| `0x68 answered` and `→ MPU-6050` | A GY-521. The same chip as in Chapter 11 |

| Part of the program | What it does |
| --- | --- |
| `answers()` | Tries to read 1 byte from each address 0x08 to 0x77 and finds the ones that answer |
| `identify()` | For each address, reads the WHO_AM_I (the register holding the name number) used by three companies, ST, TDK and Bosch (0x0F, 0x75, 0x00), and identifies the chip from the values |
| `start()` | Writes the settings to start measuring, to suit the chip. For ST's LSM6 family: 104 times a second, ±2 g, ±250 °/s |
| `read_imu()` | Reads acceleration and rotation together and turns them into g and °/s. Companies differ in whether acceleration or rotation comes first, and which of the two bytes comes first |

The `imu.h` of stage 1 (next section) is for the MPU-6050. To use a board other than the GY-521 in the collar, rewrite the settings and reading in `imu.h` to suit the chip name shown here.

## Stage 1: logging raw data to microSD

### Create the project

1. Press the Pico icon on the left of VS Code and press **New C/C++ Project** (Chapter 4)
2. Set it up as in "Create the project" in Appendix H, but with Name `cowlog` (this makes `~/dev/cowlog`)
3. Press **Create**. Success if `cowlog.cpp` and `CMakeLists.txt` appear on the left
4. In the VS Code terminal, download the SD card library [no-OS-FatFS](https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico) into the project

```bash
cd ~/dev/cowlog
git clone --depth 1 --branch v3.6.2 https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico.git sdcard
```

Success if `ls sdcard/src` shows `CMakeLists.txt`.

5. Change `CMakeLists.txt` in three places (`hw_config.c` in `add_executable`, one line above it, three entries in `target_link_libraries`)

```cmake
add_subdirectory(sdcard/src)

add_executable(cowlog cowlog.cpp hw_config.c)

target_link_libraries(cowlog
        pico_stdlib
        hardware_i2c
        hardware_adc
        no-OS-FatFS-SD-SDIO-SPI-RPi-Pico)
```

| What changed | Meaning |
| --- | --- |
| `add_subdirectory(sdcard/src)` | Reads the library's `CMakeLists.txt` and builds it with the project |
| `hw_config.c` | Tells the library which pins the microSD module is on (made next) |
| `hardware_i2c` | I2C, to talk to the MPU-6050 (Chapter 10) |
| `hardware_adc` | Measures the battery voltage (Chapter 8) |
| `no-OS-FatFS-SD-SDIO-SPI-RPi-Pico` | Writes files to the SD card that a PC can read |

6. Make `imu.h` and `hw_config.c` in the same folder (contents in the next sections)

| File | When it appears, and what it is |
| --- | --- |
| `cowlog.cpp` | On Create. Where this stage's program goes |
| `imu.h` | You make it. Has the MPU-6050 measure at 25 Hz and reads it in batches |
| `hw_config.c` | You make it. How the microSD module is wired |
| `sdcard/` | On git clone. The SD card library |
| `build/cowlog.uf2` | On Compile. The file written to the Pico |

### Connect the IMU

![Collar wiring (stage 1)](images/en/collar-wiring.svg)

![Collar schematic (stage 1)](images/en/collar-sch.svg)

![Video: connecting the collar parts one at a time and checking after each](videos/en/collar-wiring.mp4)

| GY-521 | Pico | Pin number |
| --- | --- | --- |
| VCC | + rail (3V3(OUT)) | from 36 |
| GND | − rail (GND) | from 38 |
| SCL | GP5 | 7 |
| SDA | GP4 | 6 |

Three parts (GY-521, microSD, battery) share 3.3 V and GND, so first run one wire from pin 36 (3V3) to the breadboard's + rail and one from pin 38 (GND) to the − rail, then plug the parts' VCC and GND into those rails. SCL and SDA are as in Chapter 11. Leave XDA, XCL, AD0 and INT unconnected.

Unlike Chapter 11's `mpu6050.h`, `imu.h` has the MPU-6050 store its 25 Hz readings in its **FIFO** (a 1024-byte store), and the Pico reads them later in a batch. The sampling stays regular even while the Pico is writing to the SD card (which can take 0.1 s or more).

```cpp
#pragma once
// Has the MPU-6050 measure at 25 Hz into its FIFO (a 1024-byte store), then reads it in batches
#include <cstdint>
#include "pico/stdlib.h"
#include "hardware/i2c.h"

constexpr uint IMU_SDA = 4;          // GP4 (pin 6)
constexpr uint IMU_SCL = 5;          // GP5 (pin 7)
constexpr uint8_t IMU_ADDR = 0x68;   // address when AD0 is left unconnected
constexpr int IMU_HZ = 25;           // 25 times a second
constexpr float ACC_LSB = 8192.0f;   // at ±4 g, 8192 is 1 g
constexpr float GYRO_LSB = 65.5f;    // at ±500 °/s, 65.5 is 1 °/s

struct Sample {
    int16_t a[3];   // acceleration x y z (raw counts)
    int16_t g[3];   // rotation x y z (raw counts; 0 without the gyro)
};

inline bool imu_gyro = true;         // also put rotation in the FIFO?

inline bool imu_write(uint8_t reg, uint8_t v) {
    uint8_t b[2] = {reg, v};
    return i2c_write_blocking(i2c0, IMU_ADDR, b, 2, false) == 2;
}

inline bool imu_read(uint8_t reg, uint8_t* d, size_t n) {
    if (i2c_write_blocking(i2c0, IMU_ADDR, &reg, 1, true) != 1) return false;
    return i2c_read_blocking(i2c0, IMU_ADDR, d, n, false) == (int)n;
}

// bytes per sample (6 for acceleration only, 12 with rotation)
inline int imu_bytes() { return imu_gyro ? 12 : 6; }

// empty the FIFO and start filling it again
inline void imu_fifo_reset() {
    imu_write(0x6A, 0x04);           // USER_CTRL: FIFO_RESET
    imu_write(0x6A, 0x40);           // USER_CTRL: FIFO_EN
}

// start. gyro = false switches rotation off (the battery lasts longer)
inline bool imu_begin(bool gyro) {
    imu_gyro = gyro;
    i2c_init(i2c0, 400 * 1000);
    gpio_set_function(IMU_SDA, GPIO_FUNC_I2C);
    gpio_set_function(IMU_SCL, GPIO_FUNC_I2C);
    gpio_pull_up(IMU_SDA);
    gpio_pull_up(IMU_SCL);
    uint8_t id = 0;
    if (!imu_read(0x75, &id, 1) || id != 0x68) return false;   // WHO_AM_I
    imu_write(0x6B, 0x80);           // PWR_MGMT_1: reset
    sleep_ms(100);
    imu_write(0x6B, gyro ? 0x01 : 0x00);   // wake up. Clock: gyro X with rotation, the internal one without
    imu_write(0x6C, gyro ? 0x00 : 0x07);   // PWR_MGMT_2: without rotation, stop all three gyro axes
    imu_write(0x1A, 0x05);           // CONFIG: drop shaking faster than 10 Hz (we sample at 25 Hz)
    imu_write(0x19, 39);             // SMPLRT_DIV: 1000 / (1 + 39) = 25 Hz
    imu_write(0x1C, 0x08);           // ACCEL_CONFIG: ±4 g (does not max out when the cow tosses its head)
    imu_write(0x1B, 0x08);           // GYRO_CONFIG: ±500°/s
    imu_write(0x23, gyro ? 0x78 : 0x08);   // FIFO_EN: put acceleration (and rotation) in the FIFO
    imu_fifo_reset();
    return true;
}

// read what is in the FIFO; returns how many. If it overflowed, set overflow = true and start again
inline int imu_read_fifo(Sample* out, int max, bool& overflow) {
    overflow = false;
    uint8_t st = 0, c[2];
    imu_read(0x3A, &st, 1);          // INT_STATUS (cleared by reading)
    if (!imu_read(0x72, c, 2)) return 0;   // FIFO_COUNT
    int count = (c[0] << 8) | c[1];
    if ((st & 0x10) || count >= 1024) {    // overflowed: older samples are lost
        overflow = true;
        imu_fifo_reset();
        return 0;
    }
    int n = count / imu_bytes();
    if (n > max) n = max;
    for (int k = 0; k < n; k++) {
        uint8_t d[12];
        if (!imu_read(0x74, d, imu_bytes())) return k;   // FIFO_R_W: reading the same address keeps giving the next bytes
        for (int i = 0; i < 3; i++) {
            out[k].a[i] = (int16_t)((d[i * 2] << 8) | d[i * 2 + 1]);
            out[k].g[i] = imu_gyro ? (int16_t)((d[6 + i * 2] << 8) | d[7 + i * 2]) : 0;
        }
    }
    return n;
}
```

| Setting | Meaning |
| --- | --- |
| 39 into `0x19` | Measure 1000 / 40 = 25 times a second |
| 5 into `0x1A` | Drop shaking faster than 10 Hz, so at 25 Hz fast shaking does not pose as slow shaking |
| 0x08 into `0x1C` | ±4 g. Hard to max out when the cow tosses its head or hits a fence (wider than Chapter 11's ±2 g) |
| 0x78 into `0x23` | Put acceleration and rotation in the FIFO. 12 bytes per sample, so it holds about 3.4 s |
| `imu_read_fifo()` | Reads what is stored, oldest first. If we read too late and it overflowed, it starts again and sets `overflow` to true |

Make `cowlog.cpp` the following program and write it with **Compile → Run (USB)**. The first Compile also builds the SD card library, so it takes a little longer.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "imu.h"

Sample s[100];

int main() {
    stdio_init_all();
    sleep_ms(3000);                    // wait for the Serial Monitor
    while (!imu_begin(true)) {
        printf("MPU-6050 not found\n");
        sleep_ms(1000);
    }
    printf("MPU-6050 found\n");
    while (true) {
        sleep_ms(1000);
        bool over;
        int n = imu_read_fifo(s, 100, over);
        if (n == 0) {
            printf("FIFO empty%s\n", over ? " (overflowed)" : "");
            continue;
        }
        const Sample& v = s[n - 1];    // the newest one
        printf("%d per second  accel[g] x=%+.2f y=%+.2f z=%+.2f  gyro[deg/s] x=%+6.1f y=%+6.1f z=%+6.1f\n", n,
               v.a[0] / ACC_LSB, v.a[1] / ACC_LSB, v.a[2] / ACC_LSB,
               v.g[0] / GYRO_LSB, v.g[1] / GYRO_LSB, v.g[2] / GYRO_LSB);
    }
}
```

```text
MPU-6050 found
25 per second  accel[g] x=+0.02 y=-0.01 z=+1.00  gyro[deg/s] x=  -1.4 y=  +0.7 z=  +0.2
25 per second  accel[g] x=+0.02 y=-0.02 z=+1.01  gyro[deg/s] x=  -1.3 y=  +0.8 z=  +0.2
```

Success if it says `25 per second` and z is about 1.00 on the desk (the numbers are examples). Tilt it and x, y, z change.

| What you see | Cause and fix |
| --- | --- |
| `MPU-6050 not found` over and over | Check SDA (pin 6) and SCL (pin 7) are not swapped, and VCC and GND. Also check the Pico's legs go all the way into the breadboard (this actually happened) |
| Sometimes `24 per second` or `26 per second` | Normal. Reading and measuring times drift a little |
| `FIFO empty` | The MPU-6050 is not measuring. Unplug and replug USB |

### Connect the microSD module

| microSD module | Pico | Pin number |
| --- | --- | --- |
| 3V3 (VCC) | + rail (3V3(OUT)) | from 36 |
| GND | − rail (GND) | from 38 |
| MISO (DO) | GP16 | 21 |
| CS | GP17 | 22 |
| SCK (CLK) | GP18 | 24 |
| MOSI (DI) | GP19 | 25 |

- Some modules print `DO`, `DI` and `CLK`: the names in brackets in the table
- 3V3 and GND go on the + and − rails, like the IMU's
- Format the microSD card as **FAT32** (32 GB or less) or **exFAT** on a PC. New cards usually already are

Make `hw_config.c` with these contents.

```c
// How the microSD module is wired (read by the SD card library)
#include "hw_config.h"

static spi_t spi = {
    .hw_inst = spi0,                 // GP16-GP19 are SPI0
    .miso_gpio = 16,                 // GP16 (pin 21) <- module MISO
    .mosi_gpio = 19,                 // GP19 (pin 25) -> module MOSI
    .sck_gpio = 18,                  // GP18 (pin 24) -> module SCK
    .baud_rate = 12 * 1000 * 1000,   // 12 MHz (with long wires, faster often fails)
};

static sd_spi_if_t spi_if = {
    .spi = &spi,
    .ss_gpio = 17,                   // GP17 (pin 22) -> module CS
};

static sd_card_t sd_card = {
    .type = SD_IF_SPI,
    .spi_if_p = &spi_if,
};

size_t sd_get_num() { return 1; }

sd_card_t *sd_get_by_num(size_t num) {
    return num == 0 ? &sd_card : NULL;
}
```

Make `cowlog.cpp` the following program and write it.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "ff.h"
#include "f_util.h"

int main() {
    stdio_init_all();
    sleep_ms(3000);
    FATFS fs;
    FRESULT fr = f_mount(&fs, "", 1);              // make the card usable
    printf("f_mount: %s\n", FRESULT_str(fr));
    if (fr == FR_OK) {
        FIL f;
        f_open(&f, "TEST.TXT", FA_WRITE | FA_CREATE_ALWAYS);
        f_printf(&f, "moo %u\n", (unsigned)to_ms_since_boot(get_absolute_time()));
        f_close(&f);                               // write and close
        char line[40] = "";
        f_open(&f, "TEST.TXT", FA_READ);
        f_gets(line, sizeof line, &f);             // read it back
        f_close(&f);
        printf("TEST.TXT: %s", line);
        DWORD clusters;
        FATFS* p;
        f_getfree("", &clusters, &p);
        printf("Free: %lu MB\n", (unsigned long)(clusters * p->csize / 2048));
    }
    while (true) sleep_ms(1000);
}
```

```text
f_mount: Succeeded
TEST.TXT: moo 3012
Free: 30436 MB
```

Success if you see `Succeeded` and the `moo` you wrote comes back.

| What you see | Cause and fix |
| --- | --- |
| `f_mount: The physical drive cannot work` | The card is not fully in, or a MISO, MOSI, SCK or CS wire. MISO and MOSI swapped is common |
| `f_mount: There is no valid FAT volume` | The card is not FAT32 or exFAT. Format it on a PC |
| Nothing appears and it seems stuck | The wires are too long. Try `4 * 1000 * 1000` for `baud_rate` in `hw_config.c` |

### Connect the battery

| Part | Goes to |
| --- | --- |
| Battery box + (red) | The 1N5819 diode's end without the band |
| The 1N5819's banded end | VSYS (pin 39) |
| Battery box − (black) | − rail (GND from pin 38) |
| 100 kΩ (first) | Between battery + and GP26 (pin 31) |
| 100 kΩ (second) and 0.1 µF | Between GP26 (pin 31) and GND |

- The 1N5819 keeps USB's 5 V and the battery from clashing, even with USB plugged in (as in Appendix H)
- The battery voltage (about 5.4 V for three new AA lithium cells) is above the ADC's 3.3 V limit, so two 100 kΩ resistors halve it for GP26. The program doubles it back
- Pico-compatible boards may not have Chapter 17's GP29 (one third of VSYS), so we use GP26

### The logging program

Make `cowlog.cpp` the following program and write it.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/adc.h"
#include "ff.h"
#include "f_util.h"
#include "imu.h"

const int COW = 1;                     // cow number (written on the file's first line)
constexpr uint LED = 25;               // the board's LED
constexpr uint BAT = 26;               // GP26 (pin 31): half the battery voltage

FATFS fs;
FIL file;
Sample s[200];
char buf[4096 + 512];                  // buffer before writing to SD
int used = 0;

float battery_v() {
    adc_select_input(0);               // GP26 = ADC0
    uint32_t sum = 0;
    for (int i = 0; i < 16; i++) sum += adc_read();
    return sum / 16.0f * 3.3f / 4095 * 2;   // halved by two 100 kΩ resistors, so double it
}

// when we cannot go on: keep flashing the LED fast
void fail(const char* why) {
    while (true) {
        printf("Stopped: %s\n", why);
        for (int i = 0; i < 10; i++) {
            gpio_put(LED, 1);
            sleep_ms(100);
            gpio_put(LED, 0);
            sleep_ms(100);
        }
    }
}

// make a new file with an unused name (LOG001.CSV, LOG002.CSV, ...)
bool open_new_file(char* name) {
    for (int i = 1; i <= 999; i++) {
        snprintf(name, 16, "LOG%03d.CSV", i);
        FILINFO info;
        if (f_stat(name, &info) == FR_NO_FILE) return f_open(&file, name, FA_WRITE | FA_CREATE_NEW) == FR_OK;
    }
    return false;
}

void write_buf() {
    UINT done;
    f_write(&file, buf, used, &done);
    used = 0;
}

int main() {
    stdio_init_all();
    gpio_init(LED);
    gpio_set_dir(LED, GPIO_OUT);
    adc_init();
    adc_gpio_init(BAT);
    sleep_ms(3000);
    if (!imu_begin(true)) fail("MPU-6050 not found");
    if (f_mount(&fs, "", 1) != FR_OK) fail("cannot read the microSD card");
    char name[16];
    if (!open_new_file(name)) fail("cannot create a file");
    f_printf(&file, "# cow=%d hz=%d acc=4g gyro=500dps\n", COW, IMU_HZ);
    f_printf(&file, "ms,ax,ay,az,gx,gy,gz\n");
    f_sync(&file);
    printf("Logging to %s\n", name);

    uint32_t rows = 0, lost = 0, last_sync = 0, last_status = 0;
    while (true) {
        sleep_ms(200);
        uint32_t now = to_ms_since_boot(get_absolute_time());
        bool over;
        int n = imu_read_fifo(s, 200, over);
        if (over) lost++;
        for (int k = 0; k < n; k++) {
            uint32_t t = now - (n - 1 - k) * (1000 / IMU_HZ);   // oldest first, 40 ms apart, counting back from now
            used += snprintf(buf + used, sizeof buf - used, "%lu,%.3f,%.3f,%.3f,%.1f,%.1f,%.1f\n", (unsigned long)t,
                             s[k].a[0] / ACC_LSB, s[k].a[1] / ACC_LSB, s[k].a[2] / ACC_LSB,
                             s[k].g[0] / GYRO_LSB, s[k].g[1] / GYRO_LSB, s[k].g[2] / GYRO_LSB);
            rows++;
            if (used > 4096) write_buf();
        }
        if (now - last_sync >= 30000) {     // every 30 s, make sure it is on the card
            write_buf();
            f_sync(&file);
            last_sync = now;
        }
        if (now - last_status >= 10000) {   // every 10 s, show the status and blink the LED once
            printf("%s  %lu rows  battery %.2f V  overflows %lu\n", name, (unsigned long)rows, battery_v(), (unsigned long)lost);
            gpio_put(LED, 1);
            sleep_ms(20);
            gpio_put(LED, 0);
            last_status = now;
        }
    }
}
```

| Part | Meaning |
| --- | --- |
| `COW` | Cow number, written on the file's first line. Change it for each collar |
| `open_new_file()` | Each power-on makes a new file with an unused name (`LOG001.CSV`, `LOG002.CSV`, ...) |
| `now - (n - 1 - k) * (1000 / IMU_HZ)` | Older values in the FIFO get times 40 ms further back. Times are milliseconds since power-on |
| `buf` and `write_buf()` | Nothing goes to the SD card until 4 KB has built up. Faster and less power than many small writes |
| `f_sync()` | Every 30 s, makes sure the data is on the card. If the battery dies, you lose at most the last 30 s |
| `fail()` | If the IMU or SD fails, the LED keeps flashing fast, so you can tell in the barn without a PC |

```text
Logging to LOG001.CSV
LOG001.CSV  250 rows  battery 5.21 V  overflows 0
LOG001.CSV  500 rows  battery 5.21 V  overflows 0
```

Success if the rows go up by 250 every 10 s and `overflows 0` stays. The battery voltage is measured before the 1N5819 (on the battery side), so it is correct even with USB plugged in. With the battery box switched off, you see close to 0 V.

| Board LED | Meaning |
| --- | --- |
| A short blink every 10 s | Logging |
| Keeps flashing fast | Cannot read the IMU or microSD. Connect USB and look for `Stopped: ...` in the Serial Monitor |
| Off | The battery is flat or switched off |

The files go at the top of the card with names like `LOG001.CSV`. They look like this. A day makes about 100 MB.

```text
# cow=1 hz=25 acc=4g gyro=500dps
ms,ax,ay,az,gx,gy,gz
3240,0.021,-0.012,1.004,-1.4,0.7,0.2
3280,0.020,-0.014,1.003,-1.3,0.8,0.2
```

| Column | Contents |
| --- | --- |
| `ms` | Milliseconds since power-on |
| `ax` `ay` `az` | Acceleration (g). Even at rest, 1 g (gravity) points down |
| `gx` `gy` `gz` | Rotation (°/s): how fast it turns |

### Look at the log on a PC

After logging on battery, switch off, put the microSD card in the PC and copy the file. Install matplotlib (a Python library that draws graphs).

```bash
sudo apt install python3-matplotlib
```

```python
# view_log.py  - usage: python3 view_log.py LOG001.CSV
# Plots a collar log and prints when the case was flipped (the mark for matching the video)
import csv
import sys

import matplotlib.pyplot as plt


def load(path):
    t, a = [], [[], [], []]
    with open(path) as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        next(rows)                                  # the ms,ax,ay,az,gx,gy,gz line
        for r in rows:
            t.append(int(r[0]) / 1000)              # ms -> s
            for i in range(3):
                a[i].append(float(r[1 + i]))
    return t, a


def flips(t, a):
    """Times when an axis went between above +0.7 g and below -0.7 g within 2 s (flipped over or back)"""
    found = []
    for i, ax in enumerate(a):
        last = {1: -99.0, -1: -99.0}
        prev = 0
        for k in range(len(ax)):
            near = ax[max(0, k - 2):k + 3]          # average over ±0.1 s to remove small shakes
            v = sum(near) / len(near)
            s = 1 if v > 0.7 else -1 if v < -0.7 else 0
            if s == 0:
                continue
            if prev and s != prev and t[k] - last[prev] < 2:
                found.append((t[k], "xyz"[i]))
            last[s] = t[k]
            prev = s
    return sorted(found)


t, a = load(sys.argv[1])
print(f"{len(t)} rows  {t[0]:.1f}-{t[-1]:.1f} s ({(t[-1] - t[0]) / 60:.1f} min)")
print("Case flipped over/back at:", "  ".join(f"{s:.2f} s ({ax})" for s, ax in flips(t, a)[:6]) or "none found")

fig, axes = plt.subplots(2, 1, sharex=True, figsize=(12, 6))
for i, name in enumerate("xyz"):
    axes[0].plot(t, a[i], lw=0.7, label=f"a{name}")
mag = [(x * x + y * y + z * z) ** 0.5 for x, y, z in zip(*a)]
axes[1].plot(t, mag, lw=0.7, color="k", label="|a|")
axes[0].set_ylabel("g")
axes[1].set_ylabel("g")
axes[1].set_xlabel("s")
axes[0].legend(loc="upper right")
axes[1].legend(loc="upper right")
plt.tight_layout()
plt.show()
```

```bash
python3 view_log.py LOG001.CSV
```

```text
8250 rows  3.0-333.0 s (5.5 min)
Case flipped over/back at: 10.12 s (z)  13.12 s (z)  16.12 s (z)  19.12 s (z)  22.12 s (z)  25.12 s (z)
```

A window opens with x, y, z acceleration on top and its size below. The flip times are used in "Matching the video" below.

## Protecting the collar

A cow's neck is a harsher place than a balcony. Here is how to protect the parts, and how to let the IMU measure the cow's movements correctly.

### What gets at it, and the protection

| What | What happens to the collar | Protection |
| --- | --- | --- |
| Rain, pressure washers, the cow dipping its head in a trough | Water gets in: short circuits and rust | An IP67 case. The vent is its only hole (no wires or switch outside) |
| Morning–evening temperature swings | Water condenses inside and wets the board | A vent to equalise the pressure, desiccant, conformal coating on the board |
| Ammonia (manure) and sweat | Legs and solder corrode, contacts blacken | Stainless screws. Conformal coating on the board |
| Fences, headlocks, other cows | The case cracks, parts come loose | The case sits on top of the neck (fences rarely hit there). The board is screwed down and parts are soldered |
| Cows licking and chewing | Wires or the antenna bitten off, small parts swallowed | Nothing outside (the antenna is inside too). Round-headed screws |
| Direct summer sun | Over 60 °C inside: batteries and microSD suffer | A white or clear case. No PLA 3D prints (PLA softens at about 55 °C) |
| Winter cold | Alkaline batteries lose voltage and stop | Lithium batteries |
| Rattling | Shaking that is not the cow's movement gets into the log | Bolt the case tightly to the collar and keep everything inside still ("Let the IMU measure correctly" below) |

- A **vent** is a screw with a membrane that passes air but not water. A sealed case warms in the sun so the air inside expands, then shrinks as it cools and sucks water in past the gasket. With a vent the pressure stays equal, so it never sucks
- **Conformal coating** is a thin clear film painted on the board. Do not coat the microSD slot, the pin sockets, the battery contacts or the RAK3172's antenna socket (they would stop conducting). Mask them with tape first

### Inside the case

![Inside the case (from above and from the side)](images/en/collar-case.svg)

| Layer | What goes there | How it is held |
| --- | --- | --- |
| Bottom | 3 × AA battery box | Double-sided tape, foam in the gaps. It must not rattle when you shake it |
| Middle | Perfboard (Pico, GY-521, microSD, stage 2's RAK3172) | Four M3 standoffs into the threaded bosses in the case floor |
| Under the lid | 920 MHz antenna (stage 2) | Double-sided tape, at least 1 cm from the batteries and metal |
| Between the batteries and the board | 5 g desiccant (a 60 × 50 mm sachet) | Slide it in flat. Its ends stick out past the board, so you can pull it out. Replace it each time you open the lid |
| Side (facing down) | Vent | A 12 mm hole and the nut. On the downward face, out of the rain |

### Let the IMU measure correctly

- **Solder the GY-521 straight onto the board and fix the board firmly to the case with standoffs.** On foam, the foam softens or adds its own wobble, and small movements like chewing are not measured correctly
- **Keep the direction the same.** On every collar, the GY-521's x arrow points to the front (the head) and z points up. Draw a "front" arrow on the outside of the case. If the direction differs between collars, one model cannot serve them all
- **Tighten the collar so a flat hand fits between neck and collar.** Too loose and the case turns and shakes; too tight and it hurts the cow
- **Put a counterweight (about 0.5 kg) at the bottom of the collar.** The case then stays on top even when the cow shakes its head. Never use lead (cows that lick it get poisoned)

### Assembly

1. Check that stage 1's logging works on the breadboard on your desk ("The logging program" above)
2. Solder two pin sockets for the Pico, the GY-521, the microSD module, the 1N5819, both 100 kΩ resistors and the 0.1 µF onto the perfboard, wired the same as the breadboard (Chapter 7)
3. Plug the Pico in and check logging works again
4. Mask the microSD slot, pin sockets and battery contacts with tape and paint the board with conformal coating. Let it dry for a day
5. Drill a 12 mm hole in the case's downward face and fit the vent. Drill two 4 mm holes for the collar bolts (on the centre line of the floor)
6. Tape the battery box to the case floor, then screw the board on its standoffs. Slide the desiccant in flat between the batteries and the board
7. Put the batteries in and switch on. When the LED blinks every 10 s, close the lid. Tighten the lid screws a little at a time, corner to corner, so the gasket squeezes evenly
8. Fix the case and the counterweight to the collar with stainless bolts, large washers and nylon lock nuts

### Test for water and knocks

Check these two before it goes on a cow.

| Test | How | Success |
| --- | --- | --- |
| Water | Take the batteries out, put a tissue inside and close the lid. Sink it in a bucket of water for 30 min (weigh it down) | Dry the outside, open it: the tissue is dry |
| Knocks | While logging, drop it three times from 1 m onto soil | The LED keeps blinking every 10 s, and the log on the PC shows no stop |

## Fitting it to a cow and matching the video

### Fit it to a cow

Before fitting it, get the agreement of the people on the farm (whoever looks after the cows). Start with a calm cow that is used to people.

1. Start the video, then switch the collar on (the LED blinks every 10 s)
2. In front of the camera, **flip the case over for 3 s and back for 3 s**, three times (the mark that matches video and log)
3. Fit the collar **just behind the ears** (high on the neck, near the head). The case goes on top of the neck slightly to the left, the counterweight at the bottom
4. Check that a flat hand fits between neck and collar
5. On the first day, look every 1–2 hours: is the case turning sideways, is the hair or skin on the neck rubbing, are other cows playing with it

| What you find | Fix |
| --- | --- |
| The case has turned sideways | The counterweight is too light or the collar too loose. Add weight or tighten one hole |
| The hair on the neck is rubbing | The collar is too tight. Loosen one hole |

### Film it

- Put a phone on a tripod where it sees the head of the cow with the collar. Charge it while filming, as one continuous video (2–3 hours). If you stop, you lose the matching mark
- 720p is enough (smaller files)
- Skip any time when the cow is out of sight; do not label it

### Label it

Watch the video in a player that shows the time (VLC and so on) and write "start,end,behaviour" lines into `labels.csv`. Times are video times (minutes:seconds). Leave out anything you are not sure of.

```text
# start,end,behaviour (video time)
0:30,2:00,rest
2:00,4:00,eat
4:00,5:00,walk
```

| Behaviour | Name | How to tell |
| --- | --- | --- |
| Resting | `rest` | Standing or lying, with head and mouth almost still |
| Eating | `eat` | Head in the feed, taking feed into the mouth and chewing |
| Ruminating | `rum` | Not eating, yet chewing at a steady pace of about once a second. About every minute a bolus comes up the throat |
| Walking | `walk` | Walking |

Stage 2's collar counts one of these four names and sends them. Write the names exactly like this.

### Turn it into features

Cut the log into 2 s pieces and turn each into Chapter 16's 8 features. This `make_features.py` needs only Python itself.

```python
# make_features.py  - usage: python3 make_features.py LOG001.CSV labels.csv log_mark(s) video_mark(m:ss) > features.csv
# Cuts the log inside each labelled span (video times and behaviour in labels.csv) into 2 s windows and prints Chapter 16's 8 features and the behaviour, one line each
import csv
import math
import sys

WIN = 50                                            # 25 Hz x 2 s


def seconds(s):
    """Turns '1:02:03', '2:03' or '123.5' into seconds"""
    v = 0.0
    for p in s.strip().split(":"):
        v = v * 60 + float(p)
    return v


def load(path):
    rows = []
    with open(path) as f:
        r = csv.reader(line for line in f if not line.startswith("#"))
        next(r)
        for x in r:
            rows.append((int(x[0]) / 1000, float(x[1]), float(x[2]), float(x[3])))
    return rows


def features(w):
    """The same sums as the collar's features.h: mean_x, mean_y, mean_z, std_x, std_y, std_z, std_mag, diff_mag"""
    xs, ys, zs = [r[1] for r in w], [r[2] for r in w], [r[3] for r in w]
    mag = [math.sqrt(x * x + y * y + z * z) for x, y, z in zip(xs, ys, zs)]

    def mean(a):
        return sum(a) / len(a)

    def std(a, m):
        return math.sqrt(sum((v - m) ** 2 for v in a) / len(a))

    mx, my, mz, mm = mean(xs), mean(ys), mean(zs), mean(mag)
    diff = sum(abs(mag[i] - mag[i - 1]) for i in range(1, len(mag))) / (len(mag) - 1)
    return [mx, my, mz, std(xs, mx), std(ys, my), std(zs, mz), std(mag, mm), diff]


log = load(sys.argv[1])
shift = float(sys.argv[3]) - seconds(sys.argv[4])  # video time + shift = log time
count = {}
with open(sys.argv[2]) as f:
    for row in csv.reader(line for line in f if line.strip() and not line.startswith("#")):
        start, end, label = seconds(row[0]) + shift, seconds(row[1]) + shift, row[2].strip()
        part = [r for r in log if start <= r[0] < end]
        for k in range(0, len(part) - WIN + 1, WIN):
            w = part[k:k + WIN]
            if w[-1][0] - w[0][0] > 2.5:            # skip windows with a gap (FIFO overflow)
                continue
            print(",".join(f"{v:.4f}" for v in features(w)) + "," + label)
            count[label] = count.get(label, 0) + 1
for label, n in sorted(count.items()):
    print(f"{label}: {n} windows ({n * 2 / 60:.1f} min)", file=sys.stderr)
```

| Argument | Contents |
| --- | --- |
| 1st | The log file (`LOG001.CSV`) |
| 2nd | The label file (`labels.csv`) |
| 3rd | The log time (seconds) of the first flip: the first number `view_log.py` printed |
| 4th | The video time (minutes:seconds) of the first flip |

```bash
python3 make_features.py LOG001.CSV labels.csv 10.12 0:07 > features.csv
```

```text
eat: 60 windows (2.0 min)
rest: 44 windows (1.5 min)
walk: 29 windows (1.0 min)
```

`features.csv` gets one line per 2 s: "8 features,behaviour", the same format as Chapter 16's `features.csv`. For a different cow or day, use a different file such as `features-cow1-1202.csv` (to test later on "a cow not used for training").

| What you see | Cause and fix |
| --- | --- |
| Nothing | The 3rd and 4th times are off, so there is no log inside the labelled spans. Check the `view_log.py` time and the video time |
| One behaviour has very few windows | Too few labels for it. Film more and label more |

### Build the model

From here, decide by looking at your own cows' data.

1. Look at the `view_log.py` graph for differences between behaviours (for example, ruminating shows small waves about once a second)
2. Build a decision tree from `features.csv` with Chapter 16's `train.py`. It makes `model.h`
3. Test on **data from cows and days not used for training** (Chapter 18). Testing only on the same cow hides the fact that it fails on other cows
4. If the 8 features cannot separate some behaviours (ruminating and eating, say), add features. When you do, the PC's `features()` in `make_features.py` and the collar's `features.h` must always do the same sums

Put the finished `model.h` in stage 2's collar folder.

## Stage 2: classifying and sending to the base station by LoRa

### Japan's radio rules

In the 920 MHz band you may transmit without a licence if you follow the rules (specified low-power radio).

| Rule | This appendix |
| --- | --- |
| Use a module with Japanese certification (giteki) | The Japan version of the RAK3172 (AS923-1 Japan) |
| At most 20 mW (13 dBm) | `LORA_POWER` is `13` |
| Use a defined channel frequency | 924.6 MHz (channel 44) |
| Limits on each transmission and on the total per hour | 20 bytes at spreading factor 7 take about 0.06 s. Once every 5 minutes, so about 0.7 s an hour |
| Listen for other signals before sending (carrier sense) | See the caution below |

> **Caution**: The RAK3172's Japanese certification was obtained in LoRaWAN form (with listen-before-talk, LBT). Whether it listens before sending in this appendix's P2P mode (talking directly to the base station) is not in the official documentation (as of December 2026; RAK's forum says "LBT is LoRaWAN only"). Before using it in a barn for a long time, ask the seller whether P2P meets Japan's rules. If not, make the base station a LoRaWAN gateway and send by LoRaWAN, or switch to the E220-900T22S(JP)R2, which listens before sending by itself. The 20-byte data format stays the same.

- Certification is granted with particular antennas. Use an antenna listed in the certification papers, or one with the same or lower gain (dBi)

### One base station for hundreds of cows

There is one base station per free-stall barn, receiving every collar of the hundreds of cows in it. All collars use the same frequency, so when two send at the same moment their signals collide and neither arrives. So the collars send like this.

| Trick | Why |
| --- | --- |
| Send 5-minute totals instead of one-minute ones | A fifth as many sends, so fewer collisions. The battery lasts longer too |
| Put the latest three (now, 5 min ago, 10 min ago) in every packet | A collision is made up by the next packet. Data is lost only after three collisions in a row |
| Send at a random moment, 0–60 s late, each time | Two cows that happen to send at the same moment do not keep colliding |

Data lost, simulated on a PC (0.06 s per packet, collar clocks off by up to ±2%, any overlap loses both, 24 hours).

| Cows per base station | Without the tricks (every minute, no delay) | As in this appendix |
| --- | --- | --- |
| 100 | 13% | 0.03% |
| 200 | 24% | 0.05% |
| 300 | 34% | 0.2% |
| 500 | 50% | 0.5% |

Heat and illness candidates are judged on hourly totals (Chapter 18), so 5 minutes is fine enough. For more than 500 cows in one barn, or many barns together, add base stations or use a LoRaWAN gateway, which handles thousands ("Making it a product").

### Connect the RAK3172

![Wiring the RAK3172 (the same for the collar Pico and the base station Pico 2 W)](images/en/rak-wiring.svg)

![RAK3172 schematic](images/en/rak-sch.svg)

![Video: connecting the RAK3172 and checking it with rak_check](videos/en/rak-wiring.mp4)

| RAK3172 | RAK3272S pin | Bare module pad | Pico | Pin number |
| --- | --- | --- | --- | --- |
| VDD (3.3 V) | J4 pin 9 (3V3) | 24 | 3V3(OUT) | 36 |
| GND | J4 pin 4 | 23 | GND | 38 |
| UART2_RX | J4 pin 8 | 1 | GP8 (UART1 TX) | 11 |
| UART2_TX | J4 pin 7 | 2 | GP9 (UART1 RX) | 12 |
| RST | J4 pin 3 | 22 | GP10 | 14 |

- **The RAK3172 takes 3.6 V at most.** Connecting it to 5 V (VBUS or VSYS) destroys it
- Cross TX and RX (the line the Pico sends on goes to the line the RAK3172 receives on)
- On the collar, VDD and GND may go on stage 1's + and − rails
- On the older RAK3272S (VerB), J4 pin 9 is not 3V3. Then feed 3.3 V to J5 pin 9
- Transmitting without an antenna can damage the RAK3172. Fit the antenna before powering it

### Check the RAK3172

Stage 2 has two projects: `cowcollar` for the collar and `cowbase` for the base station. Building the base station first lets you check the collar's packets straight away.

1. With **New C/C++ Project**, make Name `cowbase`, Board type **Pico 2 W** and **Pico wireless options** **Background lwIP**
2. Make `rak3172.h` in the same folder (contents below)
3. Add `hardware_uart` to `target_link_libraries` in `CMakeLists.txt`
4. Wire the RAK3172 to the Pico 2 W as in the table above

```cpp
#pragma once
// Drives the RAK3172 with AT commands from the Pico's UART1 (the same file for the collar and the base station)
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/irq.h"
#include "hardware/uart.h"

constexpr uint RAK_TX = 8;             // GP8 (pin 11) -> RAK3172 UART2_RX
constexpr uint RAK_RX = 9;             // GP9 (pin 12) <- RAK3172 UART2_TX
constexpr uint RAK_RST = 10;           // GP10 (pin 14) -> RAK3172 RST
#define RAK_UART uart1

// LoRa settings. Must be the same on the collar and the base station
#define LORA_FREQ "924600000"          // 924.6 MHz (channel 44 of the 920 MHz band)
#define LORA_SF "7"                    // spreading factor: higher reaches further but takes longer to send
#define LORA_CR "0"                    // coding rate 4/5
#define LORA_PRE "8"                   // preamble length
#define LORA_POWER "13"                // 13 dBm = 20 mW (the limit for Japan's specified low-power stations)

// characters from the RAK3172, stored by an interrupt
inline char rak_ring[1024];
inline volatile uint16_t rak_head = 0, rak_tail = 0;

inline void rak_irq() {
    while (uart_is_readable(RAK_UART)) {
        char c = uart_getc(RAK_UART);
        uint16_t next = (rak_head + 1) % sizeof rak_ring;
        if (next != rak_tail) {
            rak_ring[rak_head] = c;
            rak_head = next;
        }
    }
}

inline int rak_getc() {                // one character, or -1 if none
    if (rak_tail == rak_head) return -1;
    char c = rak_ring[rak_tail];
    rak_tail = (rak_tail + 1) % sizeof rak_ring;
    return (unsigned char)c;
}

// put one line (up to the newline) in line. false if none within timeout_ms (a partial line carries over)
inline bool rak_line(char* line, size_t size, uint32_t timeout_ms) {
    static char part[600];
    static size_t n = 0;
    absolute_time_t end = make_timeout_time_ms(timeout_ms);
    while (true) {
        int c = rak_getc();
        if (c < 0) {
            if (time_reached(end)) return false;
            sleep_us(200);
            continue;
        }
        if (c == '\r') continue;
        if (c != '\n') {
            if (n < sizeof part - 1) part[n++] = (char)c;
            continue;
        }
        if (n == 0) continue;          // skip empty lines
        part[n] = 0;
        snprintf(line, size, "%s", part);
        n = 0;
        return true;
    }
}

// send a command; true on OK. false on a line starting with AT_ (AT_ERROR and so on) or on timeout
inline bool rak_cmd(const char* cmd, uint32_t timeout_ms = 1000, bool quiet = false) {
    uart_puts(RAK_UART, cmd);
    uart_puts(RAK_UART, "\r\n");
    char line[600];
    absolute_time_t end = make_timeout_time_ms(timeout_ms);
    while (!time_reached(end)) {
        if (!rak_line(line, sizeof line, 20)) continue;
        if (strcmp(line, "OK") == 0) return true;
        if (strncmp(line, "AT_", 3) == 0) {
            if (!quiet) printf("RAK3172: %s -> %s\n", cmd, line);
            return false;
        }
    }
    if (!quiet) printf("RAK3172: %s -> no reply\n", cmd);
    return false;
}

// open the UART and reset the RAK3172
inline void rak_uart_begin() {
    uart_init(RAK_UART, 115200);
    gpio_set_function(RAK_TX, GPIO_FUNC_UART);
    gpio_set_function(RAK_RX, GPIO_FUNC_UART);
    irq_set_exclusive_handler(UART1_IRQ, rak_irq);
    irq_set_enabled(UART1_IRQ, true);
    uart_set_irq_enables(RAK_UART, true, false);
    gpio_init(RAK_RST);
    gpio_set_dir(RAK_RST, GPIO_OUT);
    gpio_put(RAK_RST, 0);              // hold RST at 0 for 10 ms
    sleep_ms(10);
    gpio_set_dir(RAK_RST, GPIO_IN);    // let go (pulled up to 1 inside the RAK3172)
    sleep_ms(1500);                    // wait for it to boot
}

// switch to P2P (talking directly, without LoRaWAN) and set the LoRa settings above
inline bool rak_p2p_begin() {
    rak_uart_begin();
    if (!rak_cmd("AT", 1000, true) && !rak_cmd("AT")) return false;   // the first one may only wake it up
    rak_cmd("AT+NWM=0", 3000);                             // P2P (if this changes the mode, it reboots)
    sleep_ms(2000);
    char line[600];
    while (rak_line(line, sizeof line, 100)) {}            // throw away the boot banner
    if (!rak_cmd("AT")) return false;
    // 125 kHz bandwidth. Older firmware takes an index (0) instead of 125, so try that if needed
    if (rak_cmd("AT+P2P=" LORA_FREQ ":" LORA_SF ":125:" LORA_CR ":" LORA_PRE ":" LORA_POWER)) return true;
    return rak_cmd("AT+P2P=" LORA_FREQ ":" LORA_SF ":0:" LORA_CR ":" LORA_PRE ":" LORA_POWER);
}

// send bytes as hex text. true once sent (TXP2P DONE)
inline bool rak_send(const uint8_t* data, int n) {
    if (!rak_cmd("AT", 300, true)) rak_cmd("AT", 300, true);   // wake it if asleep
    char cmd[16 + 2 * 64];
    int k = snprintf(cmd, sizeof cmd, "AT+PSEND=");
    for (int i = 0; i < n && i < 64; i++) k += snprintf(cmd + k, sizeof cmd - k, "%02X", data[i]);
    if (!rak_cmd(cmd)) return false;
    char line[600];
    absolute_time_t end = make_timeout_time_ms(3000);
    while (!time_reached(end)) {
        if (rak_line(line, sizeof line, 20) && strstr(line, "TXP2P DONE")) return true;
    }
    return false;
}

// ---------- collar -> base station data (20 bytes, version 2) ----------
// Sends 5-minute totals, with the latest three (now, 5 min ago, 10 min ago), so a lost packet is made up by the next
// 0-1 "CW", 2 version (2), 3-4 cow number, 5-6 sequence number (up by one every 5 min), 7 battery (%),
// 8-19 three blocks x windows of rest, eat, walk, rum (each window is 2 s; 150 in 5 min)
constexpr int PACKET_LEN = 20;

struct CowPacket {
    uint16_t cow, seq;
    uint8_t battery;
    uint8_t win[3][4];                 // [0] now, [1] 5 min ago, [2] 10 min ago. rest, eat, walk, rum
};

inline void packet_encode(const CowPacket& p, uint8_t d[PACKET_LEN]) {
    d[0] = 'C';
    d[1] = 'W';
    d[2] = 2;
    d[3] = p.cow & 0xFF;
    d[4] = p.cow >> 8;
    d[5] = p.seq & 0xFF;
    d[6] = p.seq >> 8;
    d[7] = p.battery;
    for (int b = 0; b < 3; b++) {
        for (int i = 0; i < 4; i++) d[8 + b * 4 + i] = p.win[b][i];
    }
}

inline bool packet_decode(const uint8_t* d, int n, CowPacket& p) {
    if (n != PACKET_LEN || d[0] != 'C' || d[1] != 'W' || d[2] != 2) return false;   // ignore other devices' packets
    p.cow = d[3] | (d[4] << 8);
    p.seq = d[5] | (d[6] << 8);
    p.battery = d[7];
    for (int b = 0; b < 3; b++) {
        for (int i = 0; i < 4; i++) p.win[b][i] = d[8 + b * 4 + i];
    }
    return true;
}
```

| Part | Meaning |
| --- | --- |
| `LORA_FREQ` and the rest | Must be the same on the collar and the base station, or nothing arrives |
| `rak_irq()` | Stores the RAK3172's characters in `rak_ring` with an interrupt, so none are lost while the Pico is busy with Wi-Fi |
| `rak_cmd()` | Sends `AT...` and waits for `OK`. false on `AT_ERROR`, `AT_PARAM_ERROR` and the like |
| `AT+NWM=0` | P2P instead of LoRaWAN. If this changes the mode, the RAK3172 reboots |
| `AT+P2P=...` | frequency:spreading factor:bandwidth:coding rate:preamble:power |
| `AT+PSEND=...` | Sends hex text. `+EVT:TXP2P DONE` comes when it has gone |
| `CowPacket` | The 20 bytes the collar sends: 5-minute totals for the latest three blocks (version 2, extending cow-monitor's one-minute 12-byte layout) |

Make `cowbase.cpp` the following program and write it. It sends a fixed list of AT commands and prints every reply.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "rak3172.h"

// send a command and print every line that comes back within 1 s
void show(const char* cmd) {
    printf("> %s\n", cmd);
    uart_puts(RAK_UART, cmd);
    uart_puts(RAK_UART, "\r\n");
    char line[600];
    absolute_time_t end = make_timeout_time_ms(1000);
    while (!time_reached(end)) {
        if (rak_line(line, sizeof line, 20)) printf("%s\n", line);
    }
}

int main() {
    stdio_init_all();
    sleep_ms(3000);
    rak_uart_begin();
    show("AT");
    show("AT+VER=?");                  // firmware version
    show("AT+HWMODEL=?");              // module name
    printf("Switch to P2P: %s\n", rak_p2p_begin() ? "OK" : "failed");
    show("AT+NWM=?");                  // 0 means P2P
    show("AT+P2P=?");                  // frequency:SF:bandwidth:coding rate:preamble:power
    while (true) sleep_ms(1000);
}
```

```text
> AT
OK
> AT+VER=?
AT+VER=RUI_4.0.6_RAK3172-T
OK
> AT+HWMODEL=?
AT+HWMODEL=rak3172-t
OK
Switch to P2P: OK
> AT+NWM=?
AT+NWM=0
OK
> AT+P2P=?
AT+P2P=924600000:7:125:0:8:13
OK
```

Success if you see `Switch to P2P: OK` and the `AT+P2P=` numbers match `LORA_...` (the version numbers are examples).

| What you see | Cause and fix |
| --- | --- |
| Nothing after `> AT` | Most often TX and RX swapped: swap pins 11 and 12. Also check 3.3 V and GND |
| `RAK3172: AT+P2P=... -> AT_PARAM_ERROR` twice | `AT+P2P` is written differently in your firmware version. Check `AT+VER=?` against RAK's AT command manual, or update the firmware following RAK's instructions |
| Garbled lines | Wrong speed: the RAK3172 is not at 115200. Send `AT+BAUD=115200`, or reset it following RAK's instructions |

Check the collar's Pico and RAK3172 with the same program too (after making `cowcollar`, below).

### The base station program

The base station receives the collars, turns each packet into one line (`cow,cow number,name=value,...`) and sends it to the PC over Wi-Fi.

Create `wifi_udp.h` in the `cowbase` folder with the contents below. Change the Wi-Fi name, password and the PC's IP address.

```cpp
#pragma once
// Send one line at a time from the base station (Pico 2 W) to receiver.py on the PC
#include "pico/cyw43_arch.h"
#include "lwip/pbuf.h"
#include "lwip/udp.h"

#define WIFI_SSID     "barn Wi-Fi name"
#define WIFI_PASSWORD "Wi-Fi password"
#define RECEIVER_IP   "192.168.1.10"      // the PC's IP address (run hostname -I on it)
constexpr uint16_t RECEIVER_PORT = 5005;

inline udp_pcb* udp_out = nullptr;
inline ip_addr_t receiver;

// Call once at the start of main(). Returns true when connected to Wi-Fi (waits up to 30 s)
inline bool wifi_begin() {
    if (cyw43_arch_init()) return false;
    cyw43_arch_enable_sta_mode();
    ipaddr_aton(RECEIVER_IP, &receiver);
    udp_out = udp_new();
    return cyw43_arch_wifi_connect_timeout_ms(WIFI_SSID, WIFI_PASSWORD, CYW43_AUTH_WPA2_AES_PSK, 30000) == 0;
}
```

- It sends with **UDP**, a simple way to send that does not check whether the data arrived
- Do not put this file, which contains your password, on GitHub

Make `cowbase.cpp` the following program and write it.

```cpp
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
#include "wifi_udp.h"
#include "rak3172.h"

// turn hex text ("4357...") back into bytes
int hex_to_bytes(const char* hex, uint8_t* out, int max) {
    int n = 0;
    for (; hex[0] && hex[1] && n < max; hex += 2) {
        unsigned v;
        if (sscanf(hex, "%2x", &v) != 1) break;
        out[n++] = (uint8_t)v;
    }
    return n;
}

// remember, for each cow, the last sequence number passed to the PC (up to 1024 cows)
struct Seen { uint16_t cow, seq; bool used; };
Seen seen[1024];

Seen* find(uint16_t cow) {
    for (Seen& s : seen) {
        if (s.used && s.cow == cow) return &s;
    }
    for (Seen& s : seen) {
        if (!s.used) {
            s = {cow, 0, false};
            return &s;
        }
    }
    return nullptr;
}

// if Wi-Fi dropped, start reconnecting without waiting (at most every 30 s)
bool wifi_ok() {
    static uint32_t last_try = 0;
    if (cyw43_wifi_link_status(&cyw43_state, CYW43_ITF_STA) == CYW43_LINK_JOIN) return true;
    uint32_t now = to_ms_since_boot(get_absolute_time());
    if (now - last_try > 30000) {
        last_try = now;
        cyw43_arch_wifi_connect_async(WIFI_SSID, WIFI_PASSWORD, CYW43_AUTH_WPA2_AES_PSK);
        printf("Wi-Fi: reconnecting\n");
    }
    return false;
}

void udp_line(const char* s) {
    cyw43_arch_lwip_begin();
    pbuf* p = pbuf_alloc(PBUF_TRANSPORT, strlen(s), PBUF_RAM);
    if (p) {
        memcpy(p->payload, s, strlen(s));
        udp_sendto(udp_out, p, &receiver, RECEIVER_PORT);
        pbuf_free(p);
    }
    cyw43_arch_lwip_end();
}

// send block b of the three (0 now, 1 five min ago, 2 ten min ago) to the PC as one line
void forward(const CowPacket& p, int b, int rssi, int snr) {
    char out[200];
    snprintf(out, sizeof out, "cow,%u,seq=%u,ago=%d,rest=%u,eat=%u,walk=%u,rum=%u,bat=%u,rssi=%d,snr=%d\n",
             p.cow, (uint16_t)(p.seq - b), b * 5, p.win[b][0] * 2, p.win[b][1] * 2, p.win[b][2] * 2, p.win[b][3] * 2,
             p.battery, rssi, snr);
    if (wifi_ok()) udp_line(out);
}

int main() {
    stdio_init_all();
    sleep_ms(3000);
    printf("Wi-Fi: %s\n", wifi_begin() ? "connected" : "not connected (check the name and password)");
    while (!rak_p2p_begin()) {
        printf("RAK3172 does not answer (check the wiring)\n");
        sleep_ms(2000);
    }
    rak_cmd("AT+PRECV=65534");         // keep receiving
    printf("Receiving\n");
    watchdog_enable(8000, true);       // restart if stuck for 8 s (Chapter 17)
    char line[600], hex[600];
    uint8_t data[300];
    while (true) {
        watchdog_update();
        if (!rak_line(line, sizeof line, 500)) continue;
        int rssi, snr;
        if (sscanf(line, "+EVT:RXP2P:%d:%d:%599s", &rssi, &snr, hex) != 3) {
            printf("%s\n", line);      // print anything other than a received packet as it is
            continue;
        }
        CowPacket p;
        int n = hex_to_bytes(hex, data, sizeof data);
        if (!packet_decode(data, n, p)) {
            printf("Other packet %d bytes  RSSI %d\n", n, rssi);
            continue;
        }
        Seen* s = find(p.cow);
        uint16_t gap = s && s->used ? (uint16_t)(p.seq - s->seq) : 0;   // how far on from the last block passed on
        if (s && s->used && gap == 0) continue;                          // the same packet arrived twice
        bool restart = gap >= 1000;                                      // the collar restarted and its sequence number went back to 0
        int oldest = (s && s->used && !restart) ? (gap < 3 ? gap - 1 : 2) : 0;   // the oldest block not yet passed on
        for (int b = oldest; b >= 0; b--) forward(p, b, rssi, snr);
        if (s) *s = {p.cow, p.seq, true};
        printf("cow %u  seq %u  rest %u eat %u walk %u rum %u s  battery %u%%  RSSI %d  SNR %d", p.cow, p.seq,
               p.win[0][0] * 2, p.win[0][1] * 2, p.win[0][2] * 2, p.win[0][3] * 2, p.battery, rssi, snr);
        if (gap >= 2 && gap <= 3) printf("  <- the previous %u did not arrive (made up by this one)", gap - 1);
        if (gap > 3 && !restart) printf("  <- lost %u blocks (%u min)", gap - 3, (gap - 3) * 5);
        if (restart) printf("  <- the collar restarted");
        printf("\n");
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, 1);   // blink the LED for each packet
        sleep_ms(30);
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, 0);
    }
}
```

| Part | Meaning |
| --- | --- |
| `AT+PRECV=65534` | Keep receiving |
| `sscanf(line, "+EVT:RXP2P:%d:%d:%599s", ...)` | Splits the received event `+EVT:RXP2P:signal strength:SNR:hex contents` |
| `packet_decode()` | Only 20 bytes starting with `CW` and version 2 count as a collar. Other devices' packets are ignored |
| `find()` | Remembers, for each cow, the last sequence number passed to the PC (up to 1024 cows) |
| `oldest` and `forward()` | Passes on only blocks not yet sent, oldest first. If the previous packet did not arrive, the 5- and 10-minute-old blocks in this one fill the gap (`ago=5`, `ago=10`) |
| `wifi_ok()` | If Wi-Fi dropped, starts reconnecting without waiting. Lines until it reconnects do not reach the PC (they still appear on USB) |
| `watchdog_enable(8000, true)` | Restarts by itself if stuck for 8 s (Chapter 17) |

```text
Wi-Fi: connected
Receiving
```

There is no collar yet, so this is success.

### Receiving on the PC

Run the following `receiver.py` on the PC. It saves the lines in one CSV per cow per day and lets you see the latest values in your phone's browser.

```python
# receiver.py  - usage: python3 receiver.py (run it on the PC, then open http://<PC's IP address>:8000 on your phone)
# Lines from the base station look like: cow,cow number,name=value,... (e.g. cow,1,seq=0,ago=0,rest=252,eat=48,walk=0,rum=0,bat=92,rssi=-41,snr=9)
import datetime
import html
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DATA = Path.home() / "barn-data"      # folder for the CSV files (cow-number-date.csv)
latest = {}                            # "cow,1" → (time received, ["seq=0", ...])


def listen():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("", 5005))
    while True:
        msg, _ = sock.recvfrom(1024)
        parts = msg.decode(errors="replace").strip().split(",")
        if len(parts) < 3:
            continue
        now = datetime.datetime.now()
        latest[",".join(parts[:2])] = (now, parts[2:])
        DATA.mkdir(exist_ok=True)
        with open(DATA / f"{parts[0]}-{parts[1]}-{now:%Y-%m-%d}.csv", "a") as f:
            f.write(f"{now:%H:%M:%S}," + ",".join(parts[2:]) + "\n")


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        rows = ""
        for key, (t, values) in sorted(latest.items()):
            rows += f"<tr><td>{html.escape(key)}</td><td>{t:%H:%M}</td><td>{html.escape(' '.join(values))}</td></tr>"
        body = ("<meta charset='utf-8'><meta name='viewport' content='width=device-width'>"
                "<meta http-equiv='refresh' content='60'><h3>Barn</h3>"
                f"<table border='1' cellpadding='4'>{rows}</table>").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):      # do not log every page view
        pass


threading.Thread(target=listen, daemon=True).start()
print("Listening (UDP port 5005). Page: http://<this PC's IP address>:8000", flush=True)
ThreadingHTTPServer(("", 8000), Page).serve_forever()
```

```text
Listening (UDP port 5005). Page: http://<this PC's IP address>:8000
```

If you see this and the page on your phone shows "Barn", it works. The table appears once lines from a collar arrive. Each CSV is created when a line arrives, as `~/barn-data/cow-<cow number>-<date>.csv`.

- If your phone cannot open the page, open TCP port 8000 in the PC's firewall
- Press Ctrl+C to stop it. To keep it running all the time, make it a systemd service

### The collar program

1. With **New C/C++ Project**, make Name `cowcollar` and Board type **Pico**
2. Copy stage 1's `imu.h` and the `rak3172.h` above
3. Make `features.h` and `model.h` (contents below). If you have a `model.h` built from your own data, use that
4. Add `pico_rand`, `hardware_i2c`, `hardware_adc` and `hardware_uart` to `target_link_libraries` in `CMakeLists.txt`
5. Wire the RAK3172 to the collar's Pico (table above; the IMU and battery stay as in stage 1; take the card out of the microSD module)
6. First make `cowcollar.cpp` the same `rak_check.cpp` as the base station and check you see `Switch to P2P: OK`

```cpp
#pragma once
// Makes the same 8 features as Chapter 16 from 2 s (50 samples) of acceleration
// mean_x, mean_y, mean_z, std_x, std_y, std_z, std_mag, diff_mag
#include <cmath>

constexpr int WIN = 50;                // 25 Hz x 2 s

inline float mean_of(const float* a) {
    float s = 0;
    for (int i = 0; i < WIN; i++) s += a[i];
    return s / WIN;
}

inline float std_of(const float* a, float m) {
    float s = 0;
    for (int i = 0; i < WIN; i++) s += (a[i] - m) * (a[i] - m);
    return sqrtf(s / WIN);
}

inline void make_features(const float* x, const float* y, const float* z, float fe[8]) {
    float mag[WIN];
    for (int i = 0; i < WIN; i++) mag[i] = sqrtf(x[i] * x[i] + y[i] * y[i] + z[i] * z[i]);
    float mx = mean_of(x), my = mean_of(y), mz = mean_of(z), mm = mean_of(mag);
    float diff = 0;
    for (int i = 1; i < WIN; i++) diff += fabsf(mag[i] - mag[i - 1]);
    fe[0] = mx;
    fe[1] = my;
    fe[2] = mz;
    fe[3] = std_of(x, mx);
    fe[4] = std_of(y, my);
    fe[5] = std_of(z, mz);
    fe[6] = std_of(mag, mm);
    fe[7] = diff / (WIN - 1);
}
```

```cpp
#pragma once
// A placeholder model (only for checking that things run; the numbers mean nothing)
// Replace this whole file with the model.h that Chapter 16's train.py makes from your own cows' data
inline const char* predict(const float* f) {
    if (f[6] > 0.15f) return "walk";   // big std_mag: large movements
    if (f[7] > 0.02f) return "eat";    // big diff_mag: small, quick movements
    return "rest";
}
```

Even with the placeholder `model.h` you can check that packets reach the base station. Make `cowcollar.cpp` the following program and write it.

```cpp
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "pico/rand.h"
#include "hardware/adc.h"
#include "hardware/clocks.h"
#include "hardware/watchdog.h"
#include "imu.h"
#include "features.h"
#include "model.h"
#include "rak3172.h"

const uint16_t COW = 1;                // cow number: change it for each collar
const int WINDOWS_PER_BLOCK = 150;     // 2 s x 150 = send every 5 min (3 = every 6 s when testing the range)
constexpr uint LED = 25;
constexpr uint BAT = 26;               // GP26: half the battery voltage
const char* LABELS[4] = {"rest", "eat", "walk", "rum"};   // order sent (rest, eat, walk, ruminate)

Sample s[200];
float xs[WIN], ys[WIN], zs[WIN];

// battery left (%), a rough guide for 3 AA lithium: 4.8 V or more is 100%, 3.3 V or less is 0%
uint8_t battery_percent() {
    adc_select_input(0);
    uint32_t sum = 0;
    for (int i = 0; i < 16; i++) sum += adc_read();
    float v = sum / 16.0f * 3.3f / 4095 * 2;
    float p = (v - 3.3f) / (4.8f - 3.3f) * 100;
    return p < 0 ? 0 : p > 100 ? 100 : (uint8_t)p;
}

int main() {
    set_sys_clock_khz(48000, true);    // slow the CPU to save power (Chapter 17)
    stdio_init_all();
    gpio_init(LED);
    gpio_set_dir(LED, GPIO_OUT);
    adc_init();
    adc_gpio_init(BAT);
    sleep_ms(3000);
    while (!imu_begin(false)) {        // no rotation (acceleration only)
        printf("MPU-6050 not found\n");
        sleep_ms(1000);
    }
    while (!rak_p2p_begin()) {
        printf("RAK3172 does not answer\n");
        sleep_ms(2000);
    }
    rak_cmd("AT+LPM=1");               // the RAK3172 sleeps by itself after each command
    watchdog_enable(8000, true);
    printf("Collar for cow %u: running\n", COW);

    CowPacket p = {COW, 0, 0, {}};
    uint8_t now_win[4] = {};           // windows of each behaviour in the current 5 min
    int filled = 0, windows = 0;
    bool waiting = false;              // waiting to send
    absolute_time_t send_at = nil_time;
    while (true) {
        sleep_ms(1000);                // the FIFO holds about 7 s, so reading every second is plenty
        watchdog_update();
        bool over;
        int n = imu_read_fifo(s, 200, over);
        if (over) {
            filled = 0;
            printf("FIFO overflowed\n");
        }
        for (int k = 0; k < n; k++) {
            xs[filled] = s[k].a[0] / ACC_LSB;
            ys[filled] = s[k].a[1] / ACC_LSB;
            zs[filled] = s[k].a[2] / ACC_LSB;
            if (++filled < WIN) continue;
            filled = 0;                // 2 s collected
            float fe[8];
            make_features(xs, ys, zs, fe);
            const char* label = predict(fe);
            for (int i = 0; i < 4; i++) {
                if (strcmp(label, LABELS[i]) == 0) now_win[i]++;
            }
            if (++windows < WINDOWS_PER_BLOCK) continue;
            windows = 0;               // 5 min passed: shift the three blocks and put this one in [0]
            memmove(p.win[1], p.win[0], sizeof p.win[0] * 2);
            memcpy(p.win[0], now_win, sizeof now_win);
            memset(now_win, 0, sizeof now_win);
            // send at a random moment so we do not keep colliding with another collar (0-60 s for 5-minute blocks)
            uint32_t jitter = get_rand_32() % (WINDOWS_PER_BLOCK * 2000 / 5 + 1);
            send_at = make_timeout_time_ms(jitter);
            waiting = true;
        }
        if (waiting && time_reached(send_at)) {
            waiting = false;
            p.battery = battery_percent();
            uint8_t d[PACKET_LEN];
            packet_encode(p, d);
            bool ok = rak_send(d, PACKET_LEN);
            printf("%s seq %u  rest %u eat %u walk %u rum %u s  battery %u%%\n", ok ? "Sent" : "Send failed", p.seq,
                   p.win[0][0] * 2, p.win[0][1] * 2, p.win[0][2] * 2, p.win[0][3] * 2, p.battery);
            p.seq++;
            gpio_put(LED, 1);
            sleep_ms(20);
            gpio_put(LED, 0);
            watchdog_update();
        }
    }
}
```

| Part | Meaning |
| --- | --- |
| `set_sys_clock_khz(48000, true)` | Lowers the CPU from 125 MHz to 48 MHz: plenty for classifying (Chapter 17) |
| `imu_begin(false)` | Turns rotation off and stores only acceleration in the FIFO (6 bytes per sample, about 6.8 s) |
| `AT+LPM=1` | The RAK3172 sleeps (about 2 µA) after each command and wakes on the next `AT` |
| `predict(fe)` | The classifier in `model.h`. Returns `rest`, `eat`, `walk` or `rum` |
| `now_win[i]++` | Counts the 2 s window for that behaviour (doubled into seconds when sent) |
| `WINDOWS_PER_BLOCK` | 150 for every 5 minutes. Only when testing the range, 3 (every 6 s) |
| `p.win` | The latest three blocks. Every 5 minutes they shift along and the new one goes in `[0]` |
| `get_rand_32()` | Picks a random sending moment (`pico_rand`): 0–60 s for 5-minute blocks |
| `watchdog_enable(8000, true)` | Restarts by itself if stuck |

The collar's Serial Monitor:

```text
Collar for cow 1: running
Sent seq 0  rest 252 eat 48 walk 0 rum 0 s  battery 92%
Sent seq 1  rest 300 eat 0 walk 0 rum 0 s  battery 92%
Sent seq 2  rest 280 eat 0 walk 0 rum 20 s  battery 92%
```

The base station's Serial Monitor:

```text
cow 1  seq 0  rest 252 eat 48 walk 0 rum 0 s  battery 92%  RSSI -41  SNR 9
cow 1  seq 2  rest 280 eat 0 walk 0 rum 20 s  battery 92%  RSSI -43  SNR 8  <- the previous 1 did not arrive (made up by this one)
```

Here seq 1 collided and did not arrive, but its block (5 minutes ago) came inside seq 2. On the PC, the `receiver.py` page shows a `cow,1` line and `~/barn-data/cow-1-date.csv` gains a line every 5 minutes. A line with `ago=5` is a block from 5 minutes earlier, made up by the next packet. The collar's seconds always add up to 300 (less if a result matches none of the four names).

| What you see | Cause and fix |
| --- | --- |
| `Send failed` on the collar | The collar's RAK3172 wiring or antenna. Check again with `rak_check.cpp` |
| The collar says `Sent` but nothing appears at the base station | `LORA_...` differs between collar and base station. Compare the two `rak3172.h` files |
| `Other packet ...` at the base station | Another device uses the same frequency. Nothing to worry about. If there are many, change `LORA_FREQ` on both |
| `<- the previous 1 did not arrive` at the base station | A collision or a weak signal. Now and then is fine (the next packet made it up) |
| `<- lost ... blocks (... min)` at the base station | Three in a row did not arrive. If one cow shows it often, see "Check the range" below |
| Nothing reaches the PC (but it appears on the base station's USB) | The PC's IP address in `wifi_udp.h`, or the PC's firewall (UDP port 5005) |

### Check the range

With the base station where you plan to put it, check that the collar is heard from everywhere in the barn. Metal fences and cows' bodies weaken the signal.

1. Set the collar's `WINDOWS_PER_BLOCK` to `3` and write it (sends every 6 s; only while testing)
2. Put the base station in its planned place and watch it on a laptop's Serial Monitor
3. Hold the collar at the height of a cow's neck (1.2–1.5 m) and walk to the far end of the barn, behind the fences and into the herd. Note the RSSI and SNR at each place

| SNR | Meaning |
| --- | --- |
| 0 or more | Plenty of margin |
| −5 to 0 | Arrives, but a cow's body or a door can drop packets |
| Below −5 | Drops often. Put the base station higher and nearer the middle. If that is not enough, set `LORA_SF` to `9` on both (sending takes about 3.5 times as long) |

When you are done, set `WINDOWS_PER_BLOCK` back to `150` and write it.

### Mount the base station in the barn

![A barn (free stall)](images/h-barn.jpg)

Take the base station's power from a ceiling bulb socket. The bulb is already high up and already has power, so you need no new outlet and no long extension cord.

| Decision | Do this | Why |
| --- | --- | --- |
| Height | The height of the ceiling bulb (about 3 m above the floor) | Out of reach of cows' tongues, people and tractors. The signal passes over the cows' bodies |
| Place | A bulb near the middle of the barn. Fix the case to a beam or post next to it | The farthest collar is nearer |
| Light fitting | Pick a bare bulb or one with only a shade | A fitting closed with a glass cover has no room for the branch socket and traps heat |
| Power | Plug the USB AC adapter into the branch socket's outlet. Tie the cable to the beam and let it dip below the case before going in | Water running along the cable does not get into the case |
| Wall switch | Leave it on. Turn the light off with the branch socket's pull switch. Put a "do not switch off" note on the wall switch | Switching it off stops the base station too |
| Antenna | Upright, at least 30 cm from the metal roof, beams and the bulb's shade | A 920 MHz wave is about 33 cm long. Nearby metal blocks it |
| Case | A waterproof case with the cable gland facing down | Keeps pressure-washer water out |
| Cables | Run them through protective tubing where cows or rats can reach | They get chewed |
| Wi-Fi | Check a phone gets Wi-Fi where the base station goes | If not, add a repeater |

Fit it one step at a time, checking as you go. When you climb a stepladder, have someone hold it.

1. Switch off at the wall and take the bulb out once it is cool
2. Screw in the branch socket and put the bulb back in the branch socket
3. Switch on at the wall. Success if the bulb lights, goes off when you pull the switch, and lights again when you pull it again
4. Fix the case to a beam or post, plug the USB AC adapter into the outlet and connect the base station's USB
5. Run `receiver.py` on the PC. Success if the time on the collar's row on the phone page updates every 5 minutes
6. Turn the light off with the pull switch and wait 10 minutes. If the time keeps updating, the base station runs with the light off

- Use the branch socket and the AC adapter as bought. Do not open them or rewire anything on the 100 V side
- Pick a branch socket whose rating (W) is more than the bulb and the AC adapter together. An LED bulb (about 10 W) and a 5 V 1 A AC adapter (5 W at most) leave plenty of room
- In a power cut, or if someone switches off at the wall, the base station stops too. Up to 15 minutes is not lost, because the collar sends its latest three blocks
- If the antenna goes outside the barn (on the roof and so on), it needs a lightning arrester and an earth. Inside, as in this appendix, it does not

### Measure how long the battery lasts

As in Chapter 17, put a multimeter between the battery and the diode and measure the current (mA).

1. Switch the battery box off
2. Move the multimeter's red lead to the **mA** socket and set the dial to DC mA
3. Disconnect battery + from the 1N5819, connect the red lead to battery + and the black lead to the 1N5819
4. Switch on, watch for about 6 minutes, and note the usual number and the number while sending (once every 5 minutes)

```text
Battery life (hours) = battery capacity (mAh) ÷ usual current (mA)
Example: 3000 mAh ÷ 12 mA = 250 hours (about 10 days)
```

The Pico draws a few mA even asleep, so the batteries last from a few days to a couple of weeks. That is enough while collecting data. To last months, drop the Pico as in "Making it a product" below.

## Making it a product

This appendix's design is for collecting data and testing the classification and the radio. To make something to sell, change these.

| Part | This appendix | Product |
| --- | --- | --- |
| Microcontroller | Pico (a few mA even asleep) | The microcontroller inside the RAK3172 (STM32WLE5) classifies and sends. About 2 µA asleep. No Pico |
| IMU | MPU-6050 (no longer made) | A low-power one that signals when its FIFO fills (LSM6DSO, BMI270 and so on). The microcontroller sleeps until it does |
| Battery | 3 AA lithium, a few days to a couple of weeks | A lithium thionyl chloride cell (ER34615, D size) for years |
| Logging | Raw data to microSD | None. Sends only results, plus a little raw data when you need to investigate |
| Radio | LoRa P2P | LoRaWAN. Usable under the Japanese certification (LBT) as it is, with as many base stations as you like |
| Base station | Pico 2 W and RAK3172. Powered through the branch socket and a USB AC adapter | Shaped as a bulb, with the LED, the 100 V power supply and a LoRaWAN gateway (or the same design on one board) inside. Just swap it for a ceiling bulb, no electrical work |
| Case | A shop-bought waterproof case with screws | A moulded case, filled with resin (potting) or with the lid welded on |
| Collar | A shop-bought collar with a bolted-on weight | A collar with case and weight built in, and a tag with the cow number |
| Checks | — | Radio certification, PSE (the bulb base station connects to 100 V), and the legal status if you claim to detect illness or heat (Chapter 18) |

Even when cutting costs, keep the waterproofing, stainless screws, a lead-free weight and no small parts a cow could swallow. These concern the cows' injuries and health.

## Summary

- Before the collar, connect only the IMU board, flash `imucheck`, and check that the chip name, acceleration and rotation appear. On the 7-pin board, CS goes to GP6 (3.3 V from the program) and SDO to GND
- In stage 1, the MPU-6050 stores acceleration and rotation at 25 Hz in its FIFO, and the Pico writes them to microSD as CSV, making sure they are on the card every 30 s
- Flip the case three times at the start of the video to match video and log times. Write behaviour times in `labels.csv` and make Chapter 16-style `features.csv` with `make_features.py`
- Build the model from your own data and test it on a cow not used for training. The PC and the collar must compute the features the same way
- Put the collar in an IP67 case whose only hole is the vent. Desiccant, conformal coating, stainless screws. Fix the IMU firmly and keep its direction the same. A counterweight keeps the case on top of the neck
- In stage 2, the collar classifies every 2 s and sends 20 bytes holding the latest three 5-minute totals, at a random moment 0–60 s late, by RAK3172 P2P at 13 dBm (20 mW)
- One base station per barn receives hundreds of cows. Even with 500, about 0.5% of the data is lost
- The base station is a Pico 2 W and a RAK3172. It turns packets into lines and sends them to the PC's `receiver.py` over Wi-Fi. Take its power from the middle bulb socket with a branch socket, and leave the wall switch on
- Ask the seller whether P2P meets Japan's rules (listen before sending)

## Exercises

```quiz
Q: To make the 7-pin IMU board talk I2C, which Pico pin number does CS go to?
A: 9 | pin 9 | GP6
E: Pin 9 is GP6, and the program puts 3.3 V out on it. With CS at 3.3 V it talks I2C. The 3.3 V pin (pin 36) is used for the board's 3V3. SDO goes to pin 8 (GND) and sets the I2C address.

Q: What is the register called in which an IMU chip keeps its own name number?
A: WHO_AM_I | whoami | who am i
E: ST's LSM6 family has it at 0x0F, the MPU-6050 at 0x75 and Bosch's BMI160 at 0x00. `imucheck` identifies the chip from this value.

Q: In stage 1, how many times a second does the MPU-6050 measure?
A: 25 | 25 times | 25Hz | 25 Hz
E: Writing 39 into `SMPLRT_DIV` (0x19) gives 1000 / (1 + 39) = 25. The same rate as Chapter 16.

Q: Which Pico GP pin does the MPU-6050's SDA go to?
A: 4 | GP4
E: SDA goes to GP4 (pin 6) and SCL to GP5 (pin 7), as in Chapter 11.

Q: Which Pico GP pin does the microSD module's CS go to?
A: 17 | GP17
E: MISO is GP16, CS GP17, SCK GP18 and MOSI GP19. `ss_gpio` in `hw_config.c` is CS.

Q: To match video and log times, what do you do with the collar's case at the start of the video?
A: flip it | flip it over | flip | turn it over
E: Flipping the case changes the downward axis from +1 g to −1 g. `view_log.py` prints the time, and you compare it with the video time.

Q: What is the power limit in mW for Japan's specified low-power radio in the 920 MHz band?
A: 20 | 20mW | 20 mW
E: 20 mW is 13 dBm. `LORA_POWER` is 13.

Q: How many bytes does the collar send to the base station every 5 minutes?
A: 20 | 20 bytes
E: `CW`, version, cow number, sequence number and battery, plus the windows of the four behaviours for the latest three blocks, make 20 bytes. At spreading factor 7 they take about 0.06 s to send.

Q: Where in the barn does the base station get its power?
A: bulb socket | the bulb socket | ceiling bulb | the ceiling bulb | light socket | bulb
E: Screw a branch socket with an outlet into a ceiling bulb socket. It is high up and already has power, so no electrical work is needed. Leave the wall switch on.

Q: Which metal must the collar's counterweight never be made of?
A: lead
E: Cows lick and chew, and lead poisons them. Use steel or stainless steel.
```
