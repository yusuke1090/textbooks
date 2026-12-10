# Appendix H. Building a crow-chasing system

[roles]

![Large-billed crow (Osaka)](images/h-crow.jpg)

Build a device that spots crows with a camera, points a nozzle at them and sprays water to chase them away. No PC is needed: it runs on microcontrollers alone. First, try it fixed to the handrail of your own balcony. It is only water, so it does not hurt the crows, or any cows or people nearby.

We build it in two stages. The pan-tilt and water parts are the same in both stages.

| Stage | What finds the target | Does it tell crows apart? |
| --- | --- | --- |
| Stage 1 | The OV7670 camera and the Pico. Places that changed since the last picture | No. Anything that moves, people or cats, gets water too |
| Stage 2 | An AI camera (Grove Vision AI V2) in a small case on the pan-tilt head. Boxes around crows it has learned | Yes. It does not spray while a person is in view |

## The overall shape

![The finished system in 3D (tap a part for its name and size, 🧩 Exploded to spread out the inside, ▶ Play to watch it spray)](3d/crow.html?en)

```text
Camera             finds a crow (in stage 1, anything that moves) and gives its place in the picture (in stage 2 it goes in a case on the pan-tilt head)
   │
   ▼
Pico               decides the pan-tilt angles from the place in the picture
   ├─ 2 servos           point the nozzle left/right and up/down
   ├─ MOSFET module      runs the 12 V pump to build water pressure (not needed on tap water)
   └─ MOSFET module      opens the 12 V solenoid valve to spray water
```

The Pico alone cannot run an AI that recognises crows (it has only 264 KB of memory). In stage 2 an AI camera, whose microcontroller has a chip for AI (an NPU), does the recognising, and the Pico just aims and sprays.

## Building it as two people

If you split it into hardware (circuit and body) and software (AI and programs), two people can work at the same time. Each section and thing to buy is marked with who does it. On the textbook site, the buttons at the top show only the hardware or software part.

| Who | What they make | What they buy |
| --- | --- | --- |
| [role:hw] | The pan-tilt and water circuit, the camera wiring, fixing it to the handrail | Everything in What you need, plus stage 2's pin headers and jumper wires |
| [role:sw] | The AI that recognises crows (collect photos, train, and put it in the AI camera) | Stage 2's AI camera and camera, and the USB-C cable and charger |
| [role:both] | The Pico program (decide together who writes it). Lining up the aim and leaving it on guard | — |

Decide on one home for testing. The balcony tests and the AI camera's photo collecting both happen there, so the hardware person takes what they build to that home.

## What you need

[role:hw]

### Camera (stage 1)

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:ov7670] | OV7670 camera (18 pins) | 1 | [Amazon](https://www.amazon.co.jp/s?k=OV7670+%E3%82%AB%E3%83%A1%E3%83%A9+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-ov7670-camera-module.html) | The one with 2 rows of 9 pins. The FIFO version (22 pins) does not work. About 300 yen (**OV7670 camera module**) |
| [buy:jumper-mf-cam] | Male–female jumper wires (10 cm) | 18 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9+10cm) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female-10cm.html) | Connect the camera pins to the breadboard. Long wires tend to spoil the picture |

### Pan-tilt and water (used in both stages)

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:pico] | Pico | 1 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://www.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | Your current RP2040 one. No wireless needed |
| [buy:breadboard] | Breadboard | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95) · [AliExpress](https://www.aliexpress.com/w/wholesale-half-breadboard-400.html) | The one from Appendix G |
| [buy:mg90s] | MG90S servo | 2 | [Amazon](https://www.amazon.co.jp/s?k=MG90S+%E3%82%B5%E3%83%BC%E3%83%9C) · [AliExpress](https://www.aliexpress.com/w/wholesale-mg90s-servo.html) | For the pan-tilt. Metal gears, so moving the tube does not break them easily. About 300 yen each on AliExpress (**MG90S servo**) |
| [buy:pantilt] | Pan-tilt bracket (for SG90/MG90S) | 1 set | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%91%E3%83%B3%E3%83%81%E3%83%AB%E3%83%88+%E3%83%96%E3%83%A9%E3%82%B1%E3%83%83%E3%83%88+SG90) · [AliExpress](https://www.aliexpress.com/w/wholesale-pan-tilt-bracket-sg90.html) | A stand that two servos turn left/right and up/down. About 200 yen (**pan tilt bracket SG90**) |
| [buy:pump] | 12 V diaphragm pump (RS-385 or similar) | 1 | [Amazon](https://www.amazon.co.jp/s?k=385+%E3%83%80%E3%82%A4%E3%83%A4%E3%83%95%E3%83%A9%E3%83%A0%E3%83%9D%E3%83%B3%E3%83%97+12V) · [AliExpress](https://www.aliexpress.com/w/wholesale-385-diaphragm-pump-12v.html) | Sucks water up and pushes it out. It does not need to sit in the water (self-priming). About 700 yen (**385 diaphragm pump 12V**) |
| [buy:valve] | 12 V solenoid valve (direct-acting, normally closed; 2W025-08 or similar) | 1 | [Amazon](https://www.amazon.co.jp/s?k=2W025-08+%E9%9B%BB%E7%A3%81%E5%BC%81+12V) · [AliExpress](https://www.aliexpress.com/w/wholesale-2w025-08-solenoid-valve-12v.html) | Opens only while powered and lets the water through. About 1,000–1,500 yen (**2W025-08 12V solenoid valve**) |
| [buy:barb] | Hose barbs (1/4-inch thread → 8 mm tube) and sealing tape | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9B%E3%83%BC%E3%82%B9%E3%83%8B%E3%83%83%E3%83%97%E3%83%AB+1%2F4+8mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-1-4-bsp-hose-barb-8mm.html) | For the valve's two ports. Wrap sealing tape round the thread before tightening |
| [buy:tube] | Silicone tube (8 mm inner diameter) | 2 m | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%B3%E3%83%81%E3%83%A5%E3%83%BC%E3%83%96+%E5%86%85%E5%BE%848mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-tube-8mm-id.html) | Joins the pump, valve and nozzle. Choose a soft one (easier for the servos to move) |
| [buy:nozzle] | Nozzle | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E7%9C%9F%E9%8D%AE+%E3%83%8E%E3%82%BA%E3%83%AB+8mm+%E3%83%9B%E3%83%BC%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-brass-nozzle-8mm-hose-barb.html) | Push it into the end of the tube. A metal nozzle with a 1–2 mm hole, or a ballpoint pen barrel |
| [buy:bottle] | 2 L plastic bottle | 1 | — | Holds the water |
| [buy:adapter] | 12 V 3 A AC adapter and a DC jack screw terminal | 1 set | [Amazon](https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+12V+3A+PSE+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0) · [AliExpress](https://www.aliexpress.com/w/wholesale-dc-female-jack-screw-terminal-5.5x2.1.html) | Power for the pump, valve and servos. They all run at once, hence 3 A. Choose one with the PSE mark |
| [buy:lm2596] | DC-DC step-down module (LM2596) | 1 | [Amazon](https://www.amazon.co.jp/s?k=LM2596+%E9%99%8D%E5%9C%A7+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-lm2596-step-down-module.html) | Makes the 5 V for the servos and the Pico from 12 V. About 200 yen |
| [buy:mosfet] | MOSFET module (D4184 or similar) | 2 | [Amazon](https://www.amazon.co.jp/s?k=D4184+MOSFET+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-d4184-mosfet-module.html) | One for the pump and one for the valve. Choose ones that work with a **3.3 V** signal |
| [buy:1n4007] | Diode 1N4007 | 2 | [Amazon](https://www.amazon.co.jp/s?k=1N4007+%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://www.aliexpress.com/w/wholesale-1n4007-diode.html) | One beside the pump and one beside the valve. Protects the Pico from the reverse voltage when they switch off |
| [buy:1n5819] | Schottky diode 1N5819 | 1 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://www.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | From 5 V into the Pico's VSYS. Even with the PC's USB still connected, the two supplies do not fight |
| [buy:cap470] | Electrolytic capacitor 470 µF 16 V | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E8%A7%A3%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+470uF+16V) · [AliExpress](https://www.aliexpress.com/w/wholesale-470uf-16v-electrolytic-capacitor.html) | Between the 5 V + and − rails. Smooths the voltage dip when the servos start moving |
| [buy:jumper-mm] | Jumper wires | About 15 male–male | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | For the servo connectors (female) and the screw terminals |
| [buy:tester] | Multimeter | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-digital-multimeter.html) | To set the step-down module's voltage (Chapter 2) |

![Servo motor (SG90; the MG90S has the same shape)](images/h-servo.jpg)

- A servo has three wires: **orange is the signal, red is + (5 V), brown is − (GND)**
- Do not choose a MOSFET module with an **IRF520**. With a 3.3 V signal it barely lets current through, and neither the pump nor the valve works
- Choose a **direct-acting** solenoid valve. Cheap plastic ones (pilot-operated) do not open when the water pressure is low

### For fixing it to the handrail

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:clamp] | Super clamp (for cameras, with a 1/4-inch screw) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF%E3%83%A9%E3%83%B3%E3%83%97+%E3%82%AB%E3%83%A1%E3%83%A9+1%2F4) · [AliExpress](https://www.aliexpress.com/w/wholesale-super-clamp-camera-mount.html) | Grips the handrail. Measure the handrail and choose one that opens wide enough (15–50 mm, for example). About 1,000 yen |
| [buy:ballhead] | Mini ball head (1/4 inch) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9F%E3%83%8B+%E8%87%AA%E7%94%B1%E9%9B%B2%E5%8F%B0+1%2F4) · [AliExpress](https://www.aliexpress.com/w/wholesale-mini-ball-head-camera.html) | Lets you turn the box and lock it. About 500 yen |
| [buy:box] | Plastic box with a lid (about 11.5×9×5.5 cm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+%E3%83%97%E3%83%A9%E3%82%B9%E3%83%81%E3%83%83%E3%82%AF+115x90x55) · [AliExpress](https://www.aliexpress.com/w/wholesale-waterproof-junction-box-115x90x55.html) | Holds the breadboard, step-down module and MOSFET module. From a 100-yen shop |
| [buy:nut] | 1/4-inch nut (for cameras) and washer | 1 set | [Amazon](https://www.amazon.co.jp/s?k=1%2F4%E3%82%A4%E3%83%B3%E3%83%81+%E3%83%8A%E3%83%83%E3%83%88+%E3%82%AB%E3%83%A1%E3%83%A9) · [AliExpress](https://www.aliexpress.com/w/wholesale-camera-1-4-inch-nut.html) | Fixes the bottom of the box to the ball head |
| [buy:safetywire] | Safety wire (for cameras) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%AB%E3%83%A1%E3%83%A9+%E8%90%BD%E4%B8%8B%E9%98%B2%E6%AD%A2%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-camera-safety-wire.html) | Ties the box to the handrail, so it does not fall even if the clamp comes off |
| [buy:ties] | Cable ties | A few | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99%E6%80%A7) · [AliExpress](https://www.aliexpress.com/w/wholesale-uv-resistant-cable-ties.html) | Fix the tube and wires to the handrail |

## Stage 1: aiming at things that move

When something moves in front of the camera, the nozzle turns to that place and sprays water. It does not tell whether it is a crow, so people and cats get water too.

### Making the project

[role:both]

1. In VS Code, click the Pico icon on the left, then **New C/C++ Project** under Quick Access (Chapter 4)
2. Set up the screen that opens as numbered in the photo

![The New C/C++ Project screen (numbers match the table below; in this photo ④ and ⑤ are not ticked yet)](images/crow-new-project.png)

| No. | Item | Setting |
| --- | --- | --- |
| ① | Name | Type `crow`. It becomes the name of `crow.cpp` and `crow.uf2` |
| ② | Board type | Leave it at **Pico** |
| ③ | Location | Press **Change** and pick the `dev` folder in your home folder. It should show `/home/username/dev` (this makes `~/dev/crow`) |
| ④ | Console over USB | Tick it. `printf` reaches your PC (Serial Monitor), and you won't need the BOOT button next time you write |
| ⑤ | Generate C++ code | Tick it. If left unticked you get `crow.c` (C language) |

Leave everything without a number as it is (Pico SDK version, Features, the already-ticked Use project name as entry point file name, and Debugger at the bottom). The servos' PWM and the camera library aren't in Features, so you add them in step 5.

3. Press **Create** at the very bottom. VS Code reopens in `~/dev/crow`; if `crow.cpp` and `CMakeLists.txt` appear on the left, it worked (the first time takes a few minutes to download the SDK)
4. In the VS Code terminal, download the camera library [PicoCamera](https://github.com/umeiko/PicoCamera) into the project

```bash
cd ~/dev/crow
git clone --depth 1 --branch 0.4.2 https://github.com/umeiko/PicoCamera.git
```

After `Cloning into 'PicoCamera'...` you will see `You are in 'detached HEAD' state.` That only means you downloaded the fixed version 0.4.2; it is not a problem. If `ls PicoCamera` shows `CMakeLists.txt` and `src`, it worked.

5. Add two things to `CMakeLists.txt` (one line above `target_link_libraries`, and `hardware_pwm` and `pico_camera` inside it)

```cmake
add_subdirectory(PicoCamera)

target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        pico_camera)
```

| Added line | Meaning |
| --- | --- |
| `add_subdirectory(PicoCamera)` | Also read the `CMakeLists.txt` in the `PicoCamera` folder and build the library |
| `hardware_pwm` | PWM, which makes the pulses sent to the servos (Chapter 7) |
| `pico_camera` | Use the camera library in the `crow` program |

### Connecting the camera

[role:hw]

![The image sensor inside a camera (OV7670). It takes in light and turns the brightness of each dot into a number](images/image-sensor.jpg)

Use an **OV7670 camera module** from AliExpress (about 300 yen), the one with **18 pins in 2 rows of 9**. The **FIFO** version (with a big "AL422B" chip on the back and 22 pins) is a different thing, and the programs in this appendix do not work with it. You need 18 male–female jumper wires: the female end goes on the camera pins and the male end in the breadboard (10 cm is best; long wires tend to spoil the picture).

| Wire | Job |
| --- | --- |
| 3.3V, GND | Power |
| SIOC, SIOD | Write the camera's settings. Works the same way as I2C (Chapter 10) |
| XCLK | The clock the Pico sends to the camera (10 million ticks a second). The camera does not work without it |
| VSYNC, HREF, PCLK | Signals for "a picture starts", "a line starts" and "next byte" |
| D0–D7 | The picture data. Eight wires send one byte at a time |
| RESET, PWDN | Restart and power-off. We don't use them, so RESET goes to 3.3 V and PWDN to GND |

![Wiring the camera to the Pico](images/en/camera-wiring.svg)

![Schematic of the camera and the Pico](images/en/camera-sch.svg)

| Camera | Printed on the board | Pico | Pin number |
| --- | --- | --- | --- |
| 3.3V | 3.3V | 3V3(OUT) | 36 |
| GND | DGND | GND | 38 |
| SIOC | SCL | GP13 | 17 |
| SIOD | SDA | GP12 | 16 |
| VSYNC | VS | GP2 | 4 |
| HREF | HS | GP3 | 5 |
| PCLK | PLK | GP4 | 6 |
| XCLK | XLK | GP5 | 7 |
| D0–D3 | D0–D3 | GP14–GP17 | 19, 20, 21, 22 |
| D4–D7 | D4–D7 | GP18–GP21 | 24, 25, 26, 27 |
| RESET | RET | 3V3(OUT) | 36 |
| PWDN | PWDN | GND | 38 |

If you connect all 18 wires at once and it does not work, you cannot tell which wire is wrong. In "Checking the camera" below, you connect them in four rounds and check after each round. You plug them in the same way every time.

1. Unplug USB whenever you plug in wires
2. Push the Pico into the breadboard (as in Appendix G, across the middle groove). Look from the side to check that its legs go all the way in. If the legs splay outward, they will not go in (Chapter 7)
3. Look at the names printed on the camera board (the "Printed on the board" column) and push the female ends on **one at a time**. Many boards use short names, such as "SCL" for SIOC and "VS" for VSYNC
4. Push each male end into a free hole in **the same vertical column** as the Pico pin number in the table. For the top row (pins 1–20) holes a and b are free; for the bottom row (pins 21–40), holes i and j
5. Put RET (RESET) in the column for pin 36 and PWDN in the column for pin 38. Two wires in the same vertical column is fine (they are joined inside)

- D0–D7 must be **eight pins in a row** (GP14–GP21). The camera library needs it that way
- If there is a protective film on the lens, peel it off
- If you stand the Pico on end (USB at the top) on a half-size breadboard, the left column is pins 1, 2, 3 … 20 from the top and the right column is pins 40, 39, 38 … 21 from the top. Row k holds pin k on the left and pin 41−k on the right

### Checking the camera

[role:hw]

Connect USB to the PC and add the wires in four rounds. Check with Serial Monitor after each round, and move on only when it works. Always unplug USB before adding wires.

![Video: connecting the camera in four rounds and checking after each one](videos/en/camera-wiring.mp4)

#### ① The six power and clock wires

| Camera (printed on the board) | Pico | Pin number |
| --- | --- | --- |
| 3.3V, RET | 3V3(OUT) | 36 |
| DGND, PWDN | GND | 38 |
| XLK | GP5 | 7 |
| PLK | GP4 | 6 |

When the clock (XLK) arrives from the Pico, the camera starts moving its PLK line. You count that to check that power and the clock reach the camera. Replace the contents of `crow.cpp` with this program, then write it with **Compile → Run (USB)**. The first Compile takes a little longer because it builds the camera library too.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/pwm.h"

const uint XCLK = 5;   // XLK (the clock from the Pico to the camera)
const uint PCLK = 4;   // PLK (the line the camera moves)

int main() {
    stdio_init_all();
    gpio_init(PCLK);
    gpio_set_dir(PCLK, GPIO_IN);
    gpio_set_function(XCLK, GPIO_FUNC_PWM);          // send a clock out on XLK
    uint slice = pwm_gpio_to_slice_num(XCLK);
    pwm_set_wrap(slice, 11);                         // 125 MHz / 12 = about 10 MHz
    pwm_set_gpio_level(XCLK, 6);                     // 1 for half the time
    pwm_set_enabled(slice, true);
    while (true) {
        sleep_ms(1000);
        int n = 0;
        bool last = gpio_get(PCLK);
        for (int i = 0; i < 200000; i++) {           // read 200,000 times and count how often it flips between 0 and 1
            bool v = gpio_get(PCLK);
            if (v != last) {
                n++;
                last = v;
            }
        }
        printf("PLK changed %d times -> %s\n", n, n > 0 ? "power and clock reach the camera" : "they do not reach it");
    }
}
```

- `gpio_set_function()` and `pwm_set_wrap()` send a clock of about 10 MHz out on XLK
- It reads `gpio_get(PCLK)` 200,000 times and counts how often it flips between 0 and 1

```text
PLK changed 66670 times -> power and clock reach the camera
```

If a number other than 0 appears, it worked (the number is just an example).

| What appears | Cause and fix |
| --- | --- |
| `PLK changed 0 times -> they do not reach it` | One of 3.3V, DGND, XLK or PLK is not getting through. Check the printing and the columns, and that RET is in the pin 36 column and PWDN in the pin 38 column. Also check that the Pico's legs go all the way into the breadboard (a real case: the pin headers were soldered on at a tilt and the legs did not go in. Chapter 7) |

#### ② The two wires SCL and SDA

| Camera (printed on the board) | Pico | Pin number |
| --- | --- | --- |
| SCL | GP13 | 17 |
| SDA | GP12 | 16 |

Replace the contents of `crow.cpp` with the next program, which finds the camera and takes pictures, and write it. For ③ and ④ you keep this program; you only add wires and plug USB back in.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "PicoCamera.h"

// How the camera is connected (same GP numbers as the wiring table)
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0–D7 are GP14–GP21 (eight in a row)
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;                  // RESET is tied to 3.3 V and PWDN to GND,
    c.pin_pwdn = -1;                   // so the Pico does not drive them
    c.xclk_freq_hz = 10000000;         // clock sent to the camera (10 MHz)
    c.sccb_i2c_port = 0;               // GP12 and GP13 are I2C0
    c.pixel_format = PIXFORMAT_RGB565; // send each dot's colour in 2 bytes
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

// Brightness of the picture (0–255): the average green of all the dots
int brightness(const camera_fb_t *fb) {
    size_t n = fb->len / 2;                                         // number of dots (2 bytes each)
    uint32_t sum = 0;
    for (size_t i = 0; i < n; i++) {
        uint16_t px = (fb->buf[2 * i] << 8) | fb->buf[2 * i + 1];   // the high byte comes first
        sum += (px >> 5) & 0x3F;                                    // green (0–63)
    }
    return (int)(sum * 255 / (63 * n));
}

int main() {
    stdio_init_all();
    sleep_ms(3000);                    // wait for Serial Monitor to connect
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (err != PICO_CAMERA_OK) {
        printf("Camera setup failed: %s\n", pico_camera_err_str(err));
        sleep_ms(1000);
    }
    printf("Camera: %s\n", pico_camera_sensor_info_get()->name);
    while (true) {
        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("Could not take a picture\n");
        } else {
            printf("%u×%u picture, %u bytes  brightness %d\n",
                   (unsigned)fb->width, (unsigned)fb->height, (unsigned)fb->len, brightness(fb));
            pico_camera_fb_return(fb);
        }
        sleep_ms(1000);
    }
}
```

- `pico_camera_init()` finds the camera, sets it up and reserves space in memory for a picture (153,600 bytes)
- `pico_camera_fb_get()` takes one picture; when you have finished with it, give the space back with `pico_camera_fb_return()`. If you don't, the next picture cannot be taken
- `PIXFORMAT_RGB565` stores the colour of one dot in 2 bytes (5 bits of red, 6 of green, 5 of blue). At 320×240 that is 320×240×2 = 153,600 bytes
- `brightness()` turns the average green (0–63) of all the dots into 0–255. Green is the colour the human eye feels most strongly as brightness

```text
Camera: OV7670
Could not take a picture
Could not take a picture
```

If `Camera: OV7670` appears, it worked. The camera is answering over SCL and SDA. `Could not take a picture` appears because the wires for ③ and ④ are not there yet.

| What appears | Cause and fix |
| --- | --- |
| `Camera setup failed: no sensor detected on the SCCB bus (check wiring/power)` | The Pico cannot talk to the camera. Check 3.3V, GND, SIOC (GP13), SIOD (GP12) and XCLK (GP5). SIOC and SIOD swapped round is common. If the wiring is right and this still appears, connect SIOC and SIOD each to the 3.3 V column through a 4.7 kΩ–10 kΩ resistor. A real case: the female ends were pushed onto the camera in order along the row, every one ended up one pin off, and the SCL wire was on DGND. Push them on again one at a time, reading the printing |
| `Camera setup failed: invalid argument (check pins, pixel_format, frame_size)` | The pin numbers in the program are wrong. D0–D7 must be eight in a row, and SIOD must be an even GP |
| Nothing after `Camera: OV7670` | The picture is too big, the memory ran out and the Pico stopped. Set `c.frame_size` to `FRAMESIZE_QVGA` |

#### ③ The two wires VS and HS

| Camera (printed on the board) | Pico | Pin number |
| --- | --- | --- |
| VS | GP2 | 4 |
| HS | GP3 | 5 |

Unplug USB, add the two wires and plug USB back in (you do not need to write the program again).

```text
Camera: OV7670
320×240 picture, 153600 bytes  brightness 0
```

If `Could not take a picture` changes to the picture line, it worked. The data wires are not there yet, so the brightness is 0.

| What appears | Cause and fix |
| --- | --- |
| Still `Could not take a picture` | One of VS, HS or PLK is not connected |

#### ④ The eight wires D0–D7

| Camera (printed on the board) | Pico | Pin number |
| --- | --- | --- |
| D0–D3 | GP14–GP17 | 19, 20, 21, 22 |
| D4–D7 | GP18–GP21 | 24, 25, 26, 27 |

Pin 23 is GND, so skip it. When you plug USB back in, the picture's brightness appears every second (the numbers are just examples).

```text
Camera: OV7670
320×240 picture, 153600 bytes  brightness 93
320×240 picture, 153600 bytes  brightness 81
320×240 picture, 153600 bytes  brightness 6      ← lens covered with a hand
```

If the brightness is no longer 0, drops when you cover the lens with your hand and comes back when you take it away, it worked.

| What appears | Cause and fix |
| --- | --- |
| The brightness stays 0, or does not change when you cover the lens | One of D0–D7 is not connected, or they are in the wrong order |

### Showing the picture on the PC

[role:hw]

The brightness number alone does not tell you whether the camera really sees properly (which way it faces, focus, colour). Send the picture to the PC over USB and show it in a window. After fixing the box to the handrail, you can also use this to check which part of the balcony the camera is looking at.

Replace the contents of `crow.cpp` with this program, then write it with **Compile → Run (USB)**. `camera_config()` is the same as above.

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "PicoCamera.h"

// How the camera is connected (same GP numbers as the wiring table)
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0–D7 are GP14–GP21 (eight in a row)
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;                  // RESET is tied to 3.3 V and PWDN to GND,
    c.pin_pwdn = -1;                   // so the Pico does not drive them
    c.xclk_freq_hz = 10000000;         // clock sent to the camera (10 MHz)
    c.sccb_i2c_port = 0;               // GP12 and GP13 are I2C0
    c.pixel_format = PIXFORMAT_RGB565; // send each dot's colour in 2 bytes
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

int main() {
    stdio_init_all();
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (true) {
        int ch = getchar_timeout_us(100000);           // wait for one character from the PC (every 0.1 s)
        if (ch != 'c') continue;                       // take a picture when "c" arrives
        if (err != PICO_CAMERA_OK) {
            printf("ERR %s\n", pico_camera_err_str(err));
            continue;
        }
        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("ERR could not take a picture\n");
            continue;
        }
        printf("RGB %u %u\n", (unsigned)fb->width, (unsigned)fb->height);   // first line: width and height of the picture
        stdio_put_string((const char *)fb->buf, (int)fb->len, false, false);   // send the picture unchanged
        stdio_flush();
        pico_camera_fb_return(fb);
    }
}
```

When the PC sends the single character `c`, the Pico sends back one picture in this form.

```text
RGB 320 240        ← first line: width and height of the picture
(colour data, 320×240×2 = 153600 bytes)
```

- Because the width and height come first, the PC knows the picture is complete once it has read width × height × 2 bytes
- `printf()` changes `\n` into `\r\n` as it sends. The picture data also contains the same value as `\n`, so the picture goes out with `stdio_put_string()`, which sends it unchanged (the last `false` means "don't change")

#### The PC program

Install OpenCV (a Python library for working with pictures). You installed pyserial in Chapter 2. Install it with apt into the PC's own Python, not into a virtual environment.

```bash
sudo apt install python3-opencv
```

Save the following program as `~/dev/crow/camera_view.py`.

```python
# camera_view.py  - usage: python3 camera_view.py
import os, time
import cv2
import numpy as np
import serial

PORT = "/dev/ttyACM0"   # the Pico's USB. Check with ls /dev/ttyACM*
SAVE_DIR = "photos"     # folder for pictures saved with s
SCALE = 2               # how much to enlarge the window (320×240 is small, so ×2)


def to_image(data, w, h):
    """Turn RGB565 (2 bytes per dot) into an OpenCV image (blue, green, red 0-255 for each dot)"""
    px = np.frombuffer(data, ">u2").reshape(h, w)     # 2 bytes at a time, high byte first
    r = ((px >> 11) & 0x1F) << 3                       # red, 5 bits
    g = ((px >> 5) & 0x3F) << 2                        # green, 6 bits
    b = (px & 0x1F) << 3                               # blue, 5 bits
    return np.dstack([b, g, r]).astype(np.uint8)


def get_photo(ser):
    """Send c to the Pico and receive one picture. None if it fails"""
    ser.write(b"c")
    while True:
        line = ser.readline().decode(errors="replace").strip()
        if line == "":
            print("No reply from the Pico. Check that the PC version of crow.cpp has been written to it")
            return None
        if line.startswith("RGB "):
            w, h = map(int, line.split()[1:])
            data = ser.read(w * h * 2)
            if len(data) < w * h * 2:
                print("The picture was cut short")
                return None
            return to_image(data, w, h)
        print("Pico:", line)            # messages such as ERR ...
        if line.startswith("ERR"):
            return None


def save(img):
    name = time.strftime(f"{SAVE_DIR}/%Y%m%d_%H%M%S.jpg")
    cv2.imwrite(name, img)
    print("Saved:", name)


ser = serial.Serial(PORT, 115200, timeout=3)
ser.reset_input_buffer()
os.makedirs(SAVE_DIR, exist_ok=True)
print("s to save, q to quit")
count, start = 0, time.time()
while True:
    img = get_photo(ser)
    if img is None:
        time.sleep(1)
        continue
    cv2.imshow("camera", cv2.resize(img, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_NEAREST))
    count += 1
    if time.time() - start >= 5:                # show the speed every 5 seconds
        print(f"{img.shape[1]}×{img.shape[0]}  {count / (time.time() - start):.1f} pictures a second")
        count, start = 0, time.time()
    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        save(img)
    elif key == ord("q"):
        break
ser.close()
cv2.destroyAllWindows()
```

| Part | What it does |
| --- | --- |
| `get_photo()` | Sends `c`, waits for the `RGB 320 240` line, then reads width × height × 2 bytes. If an `ERR` line comes, it prints it |
| `to_image()` | Takes red, green and blue out of each 2-byte colour (RGB565), stretches each to 0–255 and makes an OpenCV image (a table of colours, one per dot) |
| `cv2.waitKey(1)` | Redraws the window and picks up any key pressed. Without it the window freezes |

#### Running it

1. Stop VS Code's Serial Monitor (and if you were using Pico Studio, press "Disconnect"). Only one program can use a port at a time
2. Run it in a terminal

```bash
cd ~/dev/crow
python3 camera_view.py
```

3. A window called `camera` opens and pictures appear one after another. With the window selected, press **s** to save and **q** to finish

If it works, the terminal shows something like this (the pictures per second is just an example).

```text
s to save, q to quit
320×240  2.0 pictures a second
Saved: photos/20261201_071502.jpg
```

If you wave your hand in front of the camera and the hand in the window moves too, with the colours the same as you see them, it worked. Pressing **s** makes a JPEG in `~/dev/crow/photos/`, named with the date and time you pressed it. Each picture is 150 KB going over USB, so you get about 2 a second.

| What appears | Cause and fix |
| --- | --- |
| `could not open port /dev/ttyACM0: [Errno 16] Device or resource busy` | Serial Monitor or Pico Studio is using the port. Stop it |
| `could not open port /dev/ttyACM0: [Errno 2] No such file or directory` | The Pico is not connected, or the port has another name. Put the name that `ls /dev/ttyACM*` shows into `PORT` |
| `ModuleNotFoundError: No module named 'cv2'` | OpenCV is missing. `sudo apt install python3-opencv` |
| `No reply from the Pico` | The Pico does not have the PC version of `crow.cpp`. Write it again |
| `Pico: 320×240 picture, 153600 bytes  brightness 118` keeps scrolling | The Pico still has the "Checking the camera" program. Write the PC one |
| `Pico: ERR no sensor detected …` | The Pico cannot talk to the camera. Check the wiring as in the "Checking the camera" table |
| The colours are wrong or there are stripes | D0–D7 are in the wrong order. Check them against the wiring table |
| The picture is whitish or blurry | Peel the protective film off the lens. Turning the lens a little brings it into focus |
| The picture is upside down | The camera is mounted upside down. The aim is lined up using positions in the picture, so it works as it is |

### Connecting the pan-tilt

[role:hw]

Once the camera's picture shows in the window on the PC, connect the two pan-tilt servos. The water (the pump and valve) is connected later, in "Connecting the water", after you have checked that the servos turn.

A Pico pin gives only 3.3 V and a tiny current, so it cannot run the servos, pump or valve directly. The power comes from a 12 V AC adapter and is shared out like this.

| Power | How it is made | What uses it |
| --- | --- | --- |
| 12 V | The AC adapter | The pump and valve (the MOSFET modules switch them on and off) |
| 5 V | The step-down module makes it from 12 V | The two servos and the Pico's VSYS |

First, set the step-down module's output to 5 V. If you connect the servos or the Pico before setting it, nearly 12 V reaches them and they break.

1. Push the AC adapter's plug into the DC jack screw terminal, and fix the terminal's + to the module's IN+ and − to IN−
2. Plug the adapter into the wall, set the multimeter to DC voltage (V⎓) and touch the probes to OUT+ and OUT−
3. Turn the small screw on top of the blue part with a screwdriver. Stop at **5.0 V** (on most modules, turning it left lowers the voltage)
4. Unplug the adapter from the wall

![Wiring the pan-tilt and the water](images/en/aim-wiring.svg)

![Schematic of the pan-tilt and the water](images/en/aim-sch.svg)

The figures also show the two MOSFET modules, the pump and the valve, which you connect later. Here, connect only the step-down module, the Pico and the servos.

| What to connect | Where to |
| --- | --- |
| Step-down module OUT+ and OUT− | The breadboard's bottom + rail and − rail |
| Electrolytic capacitor 470 µF | Between the bottom + and − rails (long leg to +, the short leg on the striped side to −) |
| Bottom − rail | The Pico pin 38 (GND) column |
| Schottky diode 1N5819 | Side without the band to the bottom + rail, banded side to the Pico pin 39 (VSYS) column |
| Pan servo orange, tilt servo orange | Pico pin 9 (GP6) column, pin 10 (GP7) column |
| Servo red and brown (both servos) | Bottom + rail and − rail |

1. Unplug USB and unplug the AC adapter from the wall. Leave the camera wiring as it is
2. Connect the step-down module's OUT+ to the bottom + rail and OUT− to the bottom − rail (fix male–male wires in the screw terminals and push them in). Also push the capacitor in between the + and − rails
3. Connect the bottom − rail to the pin 38 column (hole i). Push the 1N5819 diode in with the side without the band in the bottom + rail and the banded side in the pin 39 (VSYS) column
4. Push three male–male wires into each servo connector (female) to extend it. Put the pan servo's orange in the pin 9 (GP6) column and the tilt servo's orange in the pin 10 (GP7) column (holes a or b), red in the bottom + rail and brown in the bottom − rail

![Video: wiring the pan-tilt, up to the servos turning](videos/en/servo-wiring.mp4)

- Do not take the servos' 5 V from the Pico's 3V3 or VBUS. Servos draw a large current when they start moving, and the Pico stops
- Join the GNDs (Pico, servos, step-down module). If they are not joined, the servos cannot read the signal

### Checking the pan-tilt

[role:hw]

Replace the contents of `crow.cpp` with the next program. It is this stage's real program: it finds the place that moved, turns the nozzle and sprays. Here you first check that the servos turn with the keys. While it is connected to a PC over USB it stays in "aim" mode, and water only comes out with the `f` key. If you switch it on without a PC, it changes to "guard" mode after 10 seconds.

```cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"
#include "PicoCamera.h"

// GPs used
const uint PAN = 6;                 // left/right servo (orange wire)
const uint TILT = 7;                // up/down servo
const uint PUMP = 22;               // signal of the pump's MOSFET module
const uint VALVE = 26;              // signal of the valve's MOSFET module

// Numbers to rewrite after lining up the aim (place in the picture, and the angles that hit it with water)
const float X1 = 80, Y1 = 60, PAN1 = 100, TILT1 = 80;      // target 1
const float X2 = 240, Y2 = 180, PAN2 = 80, TILT2 = 100;    // target 2 (away from target 1 both sideways and up/down)
const int PAN_MIN = 45, PAN_MAX = 135;      // allowed angles. Narrow them so water stays on your own balcony
const int TILT_MIN = 60, TILT_MAX = 120;

// How to find things and how to spray
const int BLOCK = 16;               // compare brightness in squares of 16×16 dots
const int NX = 320 / BLOCK;         // number of squares across (20)
const int NY = 240 / BLOCK;         // number of squares down (15)
const int DIFF = 30;                // a square "moved" if its brightness (0–255) changed this much
const int COUNT = 2;                // aim if at least this many squares moved
const int TOO_MANY = 60;            // more than this means the sun went in or a light came on. Don't aim
const int SHOT_MS = 1500;           // how long to spray (milliseconds)
const int SWEEP = 4;                // swing left and right this many degrees while spraying (covers small aiming errors)
const int REST_MS = 10000;          // rest after spraying (milliseconds)
const int WAIT_MS = 10000;          // switched on without a PC, it starts guarding after this long

// How the camera is connected (same GP numbers as the wiring table)
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0–D7 are GP14–GP21 (eight in a row)
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;
    c.pin_pwdn = -1;
    c.xclk_freq_hz = 10000000;
    c.sccb_i2c_port = 0;
    c.pixel_format = PIXFORMAT_RGB565;
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

// Servo: send a 0.5–2.5 ms pulse every 20 ms; its length sets the angle (0–180 degrees)
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1 count = 1 microsecond
    pwm_set_wrap(slice, 19999);                                   // every 20 ms
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0° → 0.5 ms, 180° → 2.5 ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

// Place in the picture → angle. A straight line through the two points, target 1 and target 2
int pan_for(float x) {
    return limit((int)(PAN1 + (x - X1) * (PAN2 - PAN1) / (X2 - X1)), PAN_MIN, PAN_MAX);
}

int tilt_for(float y) {
    return limit((int)(TILT1 + (y - Y1) * (TILT2 - TILT1) / (Y2 - Y1)), TILT_MIN, TILT_MAX);
}

// Point at angles (p, t) and spray for ms milliseconds, swinging sweep degrees left and right meanwhile
void shoot(int p, int t, int ms, int sweep) {
    servo_set(PAN, p);
    servo_set(TILT, t);
    gpio_put(PUMP, 1);                 // the MOSFET lets current through and the pump runs (not connected on tap water)
    sleep_ms(300);                     // wait for the head to turn and the pressure to build
    gpio_put(VALVE, 1);                // the valve opens and water comes out
    for (int k = 0; k < ms / 100; k++) {
        servo_set(PAN, limit(p + (k % 2 ? sweep : -sweep), PAN_MIN, PAN_MAX));
        sleep_ms(100);
        watchdog_update();
    }
    gpio_put(VALVE, 0);                // closing the valve first cuts the water off cleanly
    gpio_put(PUMP, 0);
    servo_set(PAN, p);
}

// Rest for ms milliseconds, telling the watchdog "still alive" meanwhile
void rest(int ms) {
    for (int t = 0; t < ms; t += 100) {
        sleep_ms(100);
        watchdog_update();
    }
}

// Put the brightness of each square (0–255, average green) into grid
void block_brightness(const camera_fb_t *fb, uint8_t grid[NY][NX]) {
    static uint32_t sum[NY][NX];
    memset(sum, 0, sizeof(sum));
    for (int y = 0; y < NY * BLOCK; y++) {
        for (int x = 0; x < NX * BLOCK; x++) {
            size_t i = 2 * (y * 320 + x);                           // where the bytes of dot (x, y) are
            uint16_t px = (fb->buf[i] << 8) | fb->buf[i + 1];       // the high byte comes first
            sum[y / BLOCK][x / BLOCK] += (px >> 5) & 0x3F;           // green (0–63)
        }
    }
    for (int by = 0; by < NY; by++)
        for (int bx = 0; bx < NX; bx++)
            grid[by][bx] = sum[by][bx] * 255 / (63 * BLOCK * BLOCK);
}

// Compared with the last picture, return how many squares changed by DIFF or more.
// (x, y) gets the middle of the changed squares (as a dot position in the picture)
int find_motion(const uint8_t now[NY][NX], const uint8_t before[NY][NX], float &x, float &y) {
    int n = 0;
    float sx = 0, sy = 0;
    for (int by = 0; by < NY; by++)
        for (int bx = 0; bx < NX; bx++)
            if (abs(now[by][bx] - before[by][bx]) >= DIFF) {
                n++;
                sx += bx;
                sy += by;
            }
    if (n > 0) {
        x = (sx / n + 0.5f) * BLOCK;
        y = (sy / n + 0.5f) * BLOCK;
    }
    return n;
}

int main() {
    stdio_init_all();
    gpio_init(PUMP);
    gpio_set_dir(PUMP, GPIO_OUT);
    gpio_put(PUMP, 0);
    gpio_init(VALVE);
    gpio_set_dir(VALVE, GPIO_OUT);
    gpio_put(VALVE, 0);
    sleep_ms(3000);                    // wait for Serial Monitor to connect
    if (watchdog_enable_caused_reboot()) printf("It hung, so it restarted\n");
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (err != PICO_CAMERA_OK) {
        printf("Camera setup failed: %s\n", pico_camera_err_str(err));
        sleep_ms(1000);
    }
    servo_init(PAN);
    servo_init(TILT);
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;   // start by facing the middle
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    watchdog_enable(3000, true);       // if watchdog_update() does not come for 3 seconds, treat it as hung and restart
    printf("Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard\n");

    static uint8_t now[NY][NX], before[NY][NX];
    bool first = true;                 // the first picture has nothing to compare with
    bool guard = false;                // true: guard (spray when something is found)
    bool touched = false;              // whether a key has been pressed
    absolute_time_t start = get_absolute_time();
    while (true) {
        watchdog_update();
        int c = getchar_timeout_us(0);                 // key from Serial Monitor (ignore Enter's newline)
        if (c != PICO_ERROR_TIMEOUT && c != '\r' && c != '\n') {
            touched = true;
            int step = (c >= 'A' && c <= 'Z') ? 5 : 1;
            if (c == 'a' || c == 'A') pan += step;
            if (c == 'd' || c == 'D') pan -= step;
            if (c == 'w' || c == 'W') tilt += step;
            if (c == 's' || c == 'S') tilt -= step;
            pan = limit(pan, PAN_MIN, PAN_MAX);
            tilt = limit(tilt, TILT_MIN, TILT_MAX);
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            if (c == 'f') {
                shoot(pan, tilt, 300, 0);              // 0.3 seconds, without swinging
                first = true;
            }
            if (c == 'g') {
                guard = !guard;
                printf(guard ? "Guarding\n" : "Aim\n");
            } else {
                printf("aim pan %d tilt %d\n", pan, tilt);
            }
        }
        // while connected to a PC over USB (tud_mounted), do not start guarding by itself
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            printf("Guarding\n");
        }

        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("Could not take a picture\n");
            continue;
        }
        block_brightness(fb, now);
        pico_camera_fb_return(fb);
        float x = 0, y = 0;
        int moved = find_motion(now, before, x, y);
        memcpy(before, now, sizeof(now));
        if (first) {
            first = false;
            continue;
        }
        if (moved < COUNT || moved > TOO_MANY) continue;
        printf("moved at x %.0f y %.0f (%d squares)\n", x, y, moved);
        if (guard) {
            int p = pan_for(x), t = tilt_for(y);
            printf("spray pan %d tilt %d\n", p, t);
            shoot(p, t, SHOT_MS, SWEEP);
            rest(REST_MS);
            first = true;              // the view changes while resting, so start comparing again
        }
    }
}
```

- `find_motion()` splits the picture into "squares" of 16×16 dots (20 across, 15 down) and counts the squares whose brightness changed since the last picture. The middle of those squares is where the moving thing is (x is 0–320, y is 0–240)
- `pan_for()` and `tilt_for()` turn that place into angles. You measure "a place here in the picture is hit at these angles" for two targets, target 1 and target 2, and the angles in between follow a straight line
- `shoot()` starts the pump while pointing the head, and opens the valve 0.3 seconds later, once the pressure is up. It swings left and right by `SWEEP` (4 degrees) while spraying, so that a slightly wrong aim still hits somewhere
- After spraying it rests for `REST_MS` (10 seconds) and does not compare the first picture after that, so that splashes and the moving head are not taken as "something moved"
- `tud_mounted()` tells whether it is connected to a PC over USB. While it is, it never starts guarding by itself, so no water comes out next to the PC while you are testing at your desk
- `watchdog_enable(3000, true)` restarts the Pico if `watchdog_update()` does not come for 3 seconds, treating it as hung (the watchdog, chapter 17). Left on the balcony, it does not stay stopped

1. Plug the AC adapter into the wall, connect USB to the PC and write the program with **Compile → Run (USB)**
2. Open Serial Monitor. Every key is typed in the input box at the bottom and sent with Enter
3. Sending `A` (capital) turns the pan servo, and `W` turns the tilt servo, 5 degrees at a time

```text
Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard
aim pan 95 tilt 90              ← sent A (the pan servo turns)
aim pan 95 tilt 95              ← sent W (the tilt servo turns)
```

If the two servos turn a little each time you send a key, it worked. It does not matter if they turn the opposite way from what you expect (the aim is lined up by writing down the angles exactly as they hit).

| What appears | Cause and fix |
| --- | --- |
| `aim …` appears but the servos do not move | Check the AC adapter, the step-down module's 5 V, the way round of the servos' red and brown, and the GND link (bottom − rail ↔ pin 38) |
| The Pico restarts when a servo moves (`Aim: …` appears again) | The 5 V is dipping. Add the electrolytic capacitor. Measure with the multimeter that the step-down module's output is 5.0 V |
| The head will not turn outside `PAN_MIN`–`PAN_MAX` | The program limits the allowed angles. Widen them while lining up the aim |

### Connecting the water

[role:hw]

Once the servos turn, connect the water. The pump builds up the pressure, and water comes out only while the **solenoid valve** (a valve that is open only while powered) is open. This is the same layout as the product: on tap water, no pump is needed.

The pump and the valve are 12 V, so MOSFET modules switch them on and off. A **MOSFET** is a switch that turns a large current on and off with the Pico's small signal. The figures are the same as in "Connecting the pan-tilt".

| What to connect | Where to |
| --- | --- |
| Pump MOSFET module signal and GND | Pico pin 29 (GP22) column and pin 28 (GND) column |
| Valve MOSFET module signal and GND | Pico pin 31 (GP26) column and the bottom − rail |
| DC jack screw terminal + and − | Pump MOSFET module VIN+ and VIN− (two wires in each terminal, together with the ones to the step-down module's IN+ and IN−) |
| Valve MOSFET module VIN+ and VIN− | Pump MOSFET module VIN+ and VIN− (two wires in each terminal) |
| Pump + and − | Pump MOSFET module OUT+ and OUT− |
| The valve's two wires | Valve MOSFET module OUT+ and OUT− (either way round) |
| Diode 1N4007 (2) | Banded side to OUT+, other side to OUT− (in the same terminals as the pump and the valve) |

1. Unplug USB and unplug the AC adapter from the wall
2. Put the pump MOSFET module's signal in the pin 29 (GP22) column and GND in the pin 28 (GND) column. Put the valve MOSFET module's signal in the pin 31 (GP26) column and GND in the bottom − rail
3. Also fix the DC jack screw terminal's + to the pump MOSFET module's VIN+ and − to VIN− (two wires each, with the ones to the step-down module). From that VIN+ and VIN−, run one wire each on to the valve MOSFET module's VIN+ and VIN−
4. Fix the pump's + and − and the valve's two wires to OUT+ and OUT− on their own MOSFET modules, and put the legs of a 1N4007 diode into the same terminals (banded side in OUT+)
5. Wrap sealing tape round the hose barbs and tighten them into the valve's two ports
6. Join the tubes in this order: bottle → pump → valve → nozzle. The inlet tube goes down to the bottom of the bottle. Fix the nozzle to the tilt servo's bracket with a cable tie. Keep the valve near the pump (on the pan-tilt it is too heavy for the servos)

![Video: wiring the water, up to water coming out](videos/en/pump-wiring.mp4)

- If the 1N4007 diode is the wrong way round, it shorts the adapter. If the pump does not run and the diode gets hot, unplug at once and turn the diode round
- Which side of the pump is the inlet is shown by an arrow or IN/OUT on its body. Connect the valve so that the water flows the way the arrow on its body points (the wrong way round, it leaks even when closed)
- If there is a tap on the balcony, you can connect a hose from the tap to the valve instead of the pump and bottle (the same layout as a farm with a water supply). Tap pressure pushes silicone tube off, so use a hose from the tap to the valve and tighten each joint with a hose clamp. Turn the tap off when not in use

Put a bucket or a bowl in front of the nozzle and check that water comes out. You do not need to write the program again.

1. Plug the AC adapter into the wall and connect USB to the PC
2. Open Serial Monitor
3. Send `f`

```text
Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard
aim pan 90 tilt 90              ← sent f (water for 0.3 seconds)
```

If the pump runs, the valve opens with a click, and water comes out of the nozzle for 0.3 seconds, it worked. At first, send `f` a few times until the water has climbed up the tube.

| What appears | Cause and fix |
| --- | --- |
| The pump does not run when you send `f` | The 1N4007 diode is the wrong way round. Check the pump MOSFET module's signal (pin 29) and GND (pin 28). The tube does not reach the water in the bottle |
| The pump runs but no water comes out | If the valve does not click, check the valve MOSFET module's signal (pin 31), GND and VIN wires. If it clicks, the pump's inlet and outlet are swapped round, or the valve's arrow points the wrong way |
| Water keeps trickling after it stops | The valve's arrow points the wrong way |

### Lining up the aim

[role:both]

On the balcony, put two targets (empty cans, for example) where crows come, and line up the aim. Seen from the camera, put target 1 and target 2 apart both sideways and up/down, such as top left and bottom right.

1. Plug the AC adapter into the wall and connect USB to the PC. Open Serial Monitor
2. Wave your hand in front of target 1. When something like `moved at x 72 y 56` appears, note down that x and y
3. Point the nozzle at target 1 with `a` `d` (left/right) and `w` `s` (up/down). `f` sprays water for 0.3 seconds, so adjust until it hits target 1. Note down the `aim pan 95 tilt 88` shown when it hits
4. Do steps 2 and 3 for target 2 as well
5. Write the numbers into `X1` `Y1` `PAN1` `TILT1` (target 1) and `X2` `Y2` `PAN2` `TILT2` (target 2) in the program and write it again

```cpp
const float X1 = 72, Y1 = 56, PAN1 = 95, TILT1 = 88;       // target 1 (example of numbers noted down)
const float X2 = 236, Y2 = 172, PAN2 = 74, TILT2 = 104;    // target 2
```

#### Reading Serial Monitor

```text
Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard
moved at x 72 y 56 (5 squares)      ← waved a hand in front of target 1
aim pan 95 tilt 90                  ← sent A
aim pan 95 tilt 89                  ← sent s
aim pan 95 tilt 88                  ← sent s
aim pan 95 tilt 88                  ← sent f. The water hit target 1
```

| What appears | Cause and fix |
| --- | --- |
| `moved at` does not appear when you wave your hand | Your hand looks small in the picture. Wave it widely, close to the target. Check with "Showing the picture on the PC" that the target is in the camera's view |
| The water does not reach the target | Point the nozzle a little higher. If it still does not reach, make the nozzle hole smaller, or move the camera and the pan-tilt closer to the target |

### Leaving it on guard

[role:both]

When you have lined up the aim, press `g` to start guarding. When it runs on the AC adapter alone without the PC, it starts guarding by itself 10 seconds after switching on (the Pico's power comes from the step-down module through the 1N5819 diode into VSYS). To keep a record of what it found and when it sprayed, let it guard while connected to a PC by USB. See [Chapter 11 of the Database Textbook](https://yusuke1090.github.io/textbooks/?b=db#ch=10) (a program on the PC sends `g`).

```text
Guarding
moved at x 168 y 104 (4 squares)
spray pan 91 tilt 89
```

| What appears | Cause and fix |
| --- | --- |
| `spray` appears when nothing is there | Leaves or washing moved. Make `COUNT` bigger (4, for example). Turn the camera so the sun does not shine straight into it |
| No `moved at` appears when a crow comes | It is far away and small. Set `COUNT` to 1 and `DIFF` to 20. Move the camera closer to where crows come |
| The water misses where the crow was | Put the targets where crows often perch (the handrail, the washing pole) and line up the aim again |
| `It hung, so it restarted` appears | The Pico stopped for more than 3 seconds and the watchdog restarted it. Usually a camera wire has worked loose and no picture could be taken. Check that the wires are pushed all the way in |

### When you want to change things

| What you want to change | What to edit |
| --- | --- |
| How long it sprays and rests | `SHOT_MS` and `REST_MS` (milliseconds) |
| How far the head may turn | `PAN_MIN`, `PAN_MAX`, `TILT_MIN`, `TILT_MAX` (degrees). Narrow them so water does not go to the flat below or next door |
| How wide it hits | Make `SWEEP` bigger (8, for example) |
| Spraying further | Use a nozzle with a smaller hole. Change to a stronger diaphragm pump for sprayers (0.5 MPa or more) and an AC adapter that can give its current |

## Stage 2: aiming only at crows with AI

Change the camera to the **Grove Vision AI V2**, which has a chip for AI, and **put it in a small case on the pan-tilt head, right above the nozzle**. The AI camera finds "crow boxes" and "person boxes" and sends them to the Pico over I2C. The Pico moves the head until the crow is at "the place where the water hits" in the picture, and then sprays. It does not spray while a person is in view. The pan-tilt and water wiring stays as in stage 1.

Because the camera moves with the nozzle, you get these benefits:

- You line up the aim only once, with one target. Unlike stage 1, you do not have to measure how places in the picture relate to angles with two targets
- The camera always sees where the water goes. If a person is where it would spray, they show up in the picture, so it can stop
- By turning the head, one camera can watch a wide area. While guarding, it looks around by turning the head left, middle and right

On the other hand, while the head is turned one way, it cannot see anywhere else. The product adds a fixed wide-angle camera to watch the whole area ("Turning it into a product").

```text
AI camera (Grove Vision AI V2)   in a case on the pan-tilt head. Takes pictures and gives boxes for the crows and people it has learned
   │ I2C (2 wires)
   ▼
Pico                             moves the head until the crow box is at the place in the picture where the water hits
```

### What to buy

| Bought | Item | How many | Who | Where to buy | Notes |
| --- | --- | --- | --- | --- | --- |
| [buy:grove-ai] | Grove Vision AI Module V2 | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=Grove+Vision+AI+Module+V2) · [AliExpress](https://www.aliexpress.com/w/wholesale-grove-vision-ai-v2.html) | Seeed's AI camera board (camera sold separately). About 2,500–3,500 yen (Switch Science and others) |
| [buy:ov5647] | OV5647-62 FOV camera (for Raspberry Pi) | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=OV5647+%E3%82%AB%E3%83%A1%E3%83%A9+%E3%83%A9%E3%82%BA%E3%83%91%E3%82%A4+62%E5%BA%A6) · [AliExpress](https://www.aliexpress.com/w/wholesale-ov5647-62-fov-camera.html) | A camera joined by a ribbon cable. About 8 dollars from Seeed |
| [buy:header] | Pin headers (1 row, 7 pins) | 2 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%94%E3%83%B3%E3%83%98%E3%83%83%E3%83%80+1%E5%88%97+2.54mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-pin-header-2.54mm-single-row.html) | Solder them into the AI camera's XIAO holes |
| [buy:usbc] | USB-C cable and USB charger (5 V, 1 A or more) | 1 set | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=USB-C+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB+%E5%85%85%E9%9B%BB%E5%99%A8+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://www.aliexpress.com/w/wholesale-usb-c-cable-charger-5v.html) | Power for the AI camera. It moves with the head, so use a thin, flexible cable (1 m or more). Use the PC while you build it |
| [buy:jumper-mf] | Male–female jumper wires (30 cm) | 3 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female.html) | Join the AI camera to the Pico. Long enough not to pull when the head moves |
| [buy:headcase] | Small plastic case (bigger than 45×28×26 mm inside, up to about 55×35×35 mm outside) | 1 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%97%E3%83%A9%E3%82%B9%E3%83%81%E3%83%83%E3%82%AF%E3%82%B1%E3%83%BC%E3%82%B9+%E5%B0%8F%E5%9E%8B+%E9%9B%BB%E5%AD%90%E5%B7%A5%E4%BD%9C) · [AliExpress](https://www.aliexpress.com/w/wholesale-small-plastic-project-box.html) | Holds the AI board and camera on the pan-tilt head. Pick a light one. A small case from a 100-yen shop is fine |

### Getting the AI camera ready

[role:sw]

1. Lift the black latch of the AI camera's ribbon socket, push the camera's ribbon cable all the way in with the gold side facing the board, and close the latch
2. Solder the pin headers into the XIAO holes on the back of the board (2 rows of 7) (Chapter 2). Use the printing beside the holes to find **D4 (SDA), D5 (SCL) and GND**
3. Connect it to the PC with USB-C and open [SenseCraft AI](https://sensecraft.seeed.cc/ai/) in Chrome. Choose **Grove Vision AI V2**, press **Connect** and choose the port that appears
4. Choose a ready-made model (such as **Person Detection**, which finds people) and send it. Wait 1–2 minutes without closing the page
5. If the camera's picture appears on the right and a box appears around you, it worked

Do not use the Grove 4-wire socket. Its SDA and SCL work at 5 V, and connecting them to Pico pins can damage the Pico. The SDA and SCL on the XIAO holes are 3.3 V.

### Collecting crow photos

[role:sw]

You make a model that finds only crows by training it yourself. First, collect photos with the AI camera. Connect the AI camera to the PC with USB-C and close the SenseCraft AI page (only one program can use a port at a time).

```python
# ai_photos.py  ― usage: python3 ai_photos.py (stop with Ctrl+C)
import base64
import json
import time
from datetime import datetime
from pathlib import Path

import serial                       # pyserial, installed with apt in Chapter 2

PORT = "/dev/ttyACM0"               # the AI camera's USB. Check with ls /dev/ttyACM* /dev/ttyUSB*
EVERY = 2                           # take a photo every this many seconds
OUT = Path("photos")

OUT.mkdir(exist_ok=True)
with serial.Serial(PORT, 921600, timeout=5) as s:
    s.write(b"AT+BREAK\r\n")        # stop recognising, if it is
    time.sleep(0.5)
    s.reset_input_buffer()
    while True:
        s.write(b"AT+SAMPLE=1\r\n")  # take one photo and send it as a JPEG
        image = None
        t0 = time.time()
        while image is None and time.time() - t0 < 5:
            line = s.read_until(b"}\n").strip()          # messages look like \r{…}\n
            try:
                msg = json.loads(line)
            except ValueError:
                continue
            data = msg.get("data")
            if isinstance(data, dict):
                image = data.get("image")
        if image:
            name = OUT / (datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg")
            name.write_bytes(base64.b64decode(image))
            print(name)
        else:
            print("No photo arrived")
        time.sleep(EVERY)
```

Point it where crows come on the balcony and run it: photos pile up every 2 seconds with names like `photos/20261201-071502.jpg`. Collect 200 or more photos with crows in them. If crows rarely come, add crow photos taken with your phone. Mixing in photos of yourself lets it learn "person" too.

| What appears | Cause and fix |
| --- | --- |
| `could not open port /dev/ttyACM0` | The port name is different. Write the name shown by `ls /dev/ttyACM* /dev/ttyUSB*` into `PORT` |
| `Device or resource busy` | The SenseCraft AI page is open. Close it |
| `No photo arrived` again and again | The AI camera's ribbon cable is loose. Push it back in and plug the USB-C in again |

### Training and putting it in the AI camera

[role:sw]

Seeed's steps (November 2026) use YOLOv8 from ultralytics 8.2.8. Run this version on Python 3.11.

The training tools are installed with exact versions, so they go into an environment separate from the PC's own Python (a virtual environment). First install uv, a tool that can choose the Python version (once only).

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env          # make uv usable in the terminal that is already open
```

If `uv --version` shows `uv` and a version number, it worked.

1. Draw boxes. Open [Label Studio](https://labelstud.io/) with `uvx --python 3.11 label-studio start` (uv installs it in a separate environment and runs it; a page opens in the browser), make an Object Detection project and set the labels to `crow` and `person`. Import the photos and draw a box round each crow and person
2. Choose **YOLO** under **Export**, download it and unpack it into `~/dev/crow-model/data`. You get `images`, `labels` and `classes.txt`. Check that the first line of `classes.txt` is `crow` and the second is `person`
3. Make `data.yaml` in the same folder (`username` is your own name)

```yaml
path: /home/username/dev/crow-model/data
train: images
val: images
names:
  0: crow
  1: person
```

While you have few photos, use the same photos for training and checking (the accuracy comes out higher than it really is).

4. Make a Python 3.11 environment and train

```bash
cd ~/dev/crow-model
uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install ultralytics==8.2.8 "torch<2.6" "torchvision<0.21" ethos-u-vela
yolo train detect model=yolov8n.pt data=data/data.yaml imgsz=192 epochs=100 device=cpu
```

`imgsz=192` is the size of the picture the AI camera looks at (192×192). Do not go above 240×240 on the AI camera. When it finishes, `runs/detect/train/weights/best.pt` appears.

5. Turn it into a form that runs on the AI camera

```bash
yolo export model=runs/detect/train/weights/best.pt format=tflite imgsz=192 int8
curl -LO https://files.seeedstudio.com/sscma/configs/vela_config.ini
vela --accelerator-config ethos-u55-64 --config vela_config.ini --system-config My_Sys_Cfg \
     --memory-mode My_Mem_Mode_Parent --output-dir vela \
     runs/detect/train/weights/best_saved_model/best_full_integer_quant.tflite
```

| File made | When, and what it is |
| --- | --- |
| `runs/detect/train/weights/best.pt` | After training. The model from the point where it scored best |
| `runs/detect/train/weights/best_saved_model/best_full_integer_quant.tflite` | After `yolo export`. The model made smaller by turning its numbers into integers (int8) |
| `vela/best_full_integer_quant_vela.tflite` | After `vela`. The form that runs on the AI camera's NPU (Ethos-U55). This is what you send to the AI camera |

6. Connect to the AI camera on the SenseCraft AI page and press **Upload Custom AI Model**. Enter a name, the file (`…_vela.tflite`) and the classes (`0: crow`, `1: person`) and send it. Show the camera a crow photo: if a `crow` box appears, it worked

### Fitting it to the pan-tilt head

[role:hw]

Put the AI camera (board and camera) in a small case and fit it right above the nozzle. The camera is not left bare: only the lens looks out of a hole in the front of the case. With the case it weighs only about 30 g, so the MG90S servos can still move it.

1. Make a hole for the lens (about 10 mm across) in the middle of the front of the case, and a hole in the back for the wires
2. Fix the AI camera board to the bottom of the case with double-sided tape. Fix the camera inside the front, with double-sided tape, so the lens looks out of the front hole. Check on the SenseCraft AI screen that the picture is not upside down
3. Fix the case on top of the nozzle plate (the tilt servo's bracket) with double-sided tape and a cable tie. Run the nozzle under the case, so that from above the lens and the nozzle sit on one line (in the middle, left to right) and face the same way
4. Make a loose loop of the 3 jumper wires and the USB-C cable behind the pan-tilt, and fix it to the base with a cable tie
5. Before turning the power on, slowly turn the head by hand all the way left, right, up and down, and check that the wires do not pull and the case does not hit anything

Tape over the window in the front of the box (it was for the stage 1 camera) so rain does not get in.

### Connecting it to the Pico

[role:hw]

Remove the OV7670's 18 wires and connect the AI camera's 3. GP12 and GP13 are the pins the camera's SIOD and SIOC used in stage 1.

![Wiring the AI camera to the Pico](images/en/ai-wiring.svg)

![Schematic of the AI camera and the Pico](images/en/ai-sch.svg)

| AI camera (XIAO holes) | Pico | Pin number |
| --- | --- | --- |
| D4 (SDA) | GP12 | 16 |
| D5 (SCL) | GP13 | 17 |
| GND | GND | 38 |

Run the wires through the loop behind the pan-tilt and into the box. The AI camera takes its power from USB-C (the PC while you build it, a USB charger on the balcony).

### The Pico program

[role:both]

1. Make a project with **New C/C++ Project**, set up as in the photo in stage 1's "Making the project". Only ① Name is different: type `crow_ai` (this makes `~/dev/crow_ai`)
2. Add `hardware_i2c` and `hardware_pwm` to `target_link_libraries` in `CMakeLists.txt`

```cmake
target_link_libraries(crow_ai
        pico_stdlib
        hardware_i2c
        hardware_pwm)
```

3. Replace the contents of `crow_ai.cpp` with this program and write it with **Compile → Run (USB)**

```cpp run
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/i2c.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"

// GPs used
const uint PAN = 6, TILT = 7;       // servos (same as stage 1)
const uint PUMP = 22;               // signal of the pump's MOSFET module
const uint VALVE = 26;              // signal of the valve's MOSFET module
const uint SDA = 12, SCL = 13;      // AI camera D4 (SDA) and D5 (SCL)
const uint8_t AI = 0x62;            // the AI camera's I2C address

// Class numbers from training (the order of names in data.yaml)
const int CROW = 0, PERSON = 1;
const int SCORE = 60;               // only aim at crow boxes with at least this confidence (0–100)
const int PERSON_SCORE = 30;        // stop for a person from this confidence (kept low so none are missed)

// Numbers to rewrite after lining up the aim: the middle of the crow in the picture when the water hits it (the picture is 192×192)
const int TX = 96, TY = 118;
const float DEG_PER_PX = 0.25f;     // how many degrees one dot of the picture is (about 0.25 degrees with the OV5647-62)
const float GAIN = 0.6f;            // what share of the gap to move the head each time (below 1 so it does not overshoot)
const int NEAR_PX = 8;              // spray once the crow is within this many dots of TX and TY
const int PAN_MIN = 45, PAN_MAX = 135;
const int TILT_MIN = 60, TILT_MAX = 120;
const int SHOT_MS = 1500, SWEEP = 4, REST_MS = 10000, WAIT_MS = 10000;
const int SETTLE_MS = 300;          // after moving the head, wait until the picture is no longer blurred
const int CHASE_MS = 4000;          // follow the crow for this long at most. If it does not line up, give up and go back to guarding
const int LOOK_MS = 3000;           // while guarding, how long to look in one direction (left, middle, right, middle in turn)
const int CHECK_MS = 60000, RETRY_MS = 10000;   // with no message for this long, check that the camera can see (every RETRY_MS while it cannot)

// ---- Pan-tilt and water (same as stage 1)
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1 count = 1 microsecond
    pwm_set_wrap(slice, 19999);                                   // every 20 ms
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0° → 0.5 ms, 180° → 2.5 ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

void shoot(int p, int t, int ms, int sweep) {
    servo_set(PAN, p);
    servo_set(TILT, t);
    gpio_put(PUMP, 1);
    sleep_ms(300);
    gpio_put(VALVE, 1);
    for (int k = 0; k < ms / 100; k++) {
        servo_set(PAN, limit(p + (k % 2 ? sweep : -sweep), PAN_MIN, PAN_MAX));
        sleep_ms(100);
        watchdog_update();
    }
    gpio_put(VALVE, 0);
    gpio_put(PUMP, 0);
    servo_set(PAN, p);
}

void rest(int ms) {
    for (int t = 0; t < ms; t += 100) {
        sleep_ms(100);
        watchdog_update();
    }
}

// ---- Talking to the AI camera (the same framing as Seeed's library Seeed_Arduino_SSCMA)
// Each time, first send 0x10, a command (1: receive, 2: send, 3: how many characters) and a length (2 bytes)

// Send a command string to the AI camera (starts with AT+… and ends with \r\n)
void ai_write(const char *s) {
    uint8_t buf[4 + 64];
    size_t n = strlen(s);
    if (n > 64) return;
    buf[0] = 0x10; buf[1] = 2; buf[2] = n >> 8; buf[3] = n & 0xFF;
    memcpy(buf + 4, s, n);
    sleep_ms(2);                                  // give the AI camera a moment to be ready
    i2c_write_blocking(i2c0, AI, buf, 4 + n, false);
}

// How many characters the AI camera wants to send. -1 if it does not answer
int ai_available() {
    const uint8_t cmd[6] = {0x10, 3, 0, 0, 0, 0};
    sleep_ms(2);
    if (i2c_write_blocking(i2c0, AI, cmd, 6, false) != 6) return -1;
    uint8_t n[2] = {0, 0};
    sleep_ms(2);
    i2c_read_blocking(i2c0, AI, n, 2, false);
    return (n[0] << 8) | n[1];
}

// Receive len characters (up to 250) from the AI camera
void ai_read(char *out, int len) {
    const uint8_t cmd[6] = {0x10, 1, (uint8_t)(len >> 8), (uint8_t)(len & 0xFF), 0, 0};
    sleep_ms(2);
    i2c_write_blocking(i2c0, AI, cmd, 6, false);
    sleep_ms(2);
    i2c_read_blocking(i2c0, AI, (uint8_t *)out, len, false);
}

// Put one message from the AI camera (shaped \r{…}\n) into msg. 1: done, 0: not complete yet, -1: the AI camera does not answer
char rx[2048];
int rx_len = 0;

int ai_message(char *msg, int size) {
    int n = ai_available();
    if (n < 0) return -1;
    while (n > 0) {
        int k = n < 250 ? n : 250;
        if (rx_len + k >= (int)sizeof(rx)) rx_len = 0;    // throw it away if it overflows
        ai_read(rx + rx_len, k);
        rx_len += k;
        n -= k;
    }
    rx[rx_len] = '\0';
    char *end = strstr(rx, "}\n");
    if (end == nullptr) return 0;
    int len = end + 2 - rx;
    int m = len < size - 1 ? len : size - 1;
    memcpy(msg, rx, m);
    msg[m] = '\0';
    memmove(rx, rx + len, rx_len - len + 1);          // move the rest to the front
    rx_len -= len;
    return 1;
}

// A box: middle (x, y), width and height, confidence (0–100), class number
struct Box {
    int x, y, w, h, score, target;
};

// Read "boxes": [[x, y, w, h, score, target], …] in a message. Returns how many boxes were read
int read_boxes(const char *s, Box *out, int max) {
    const char *p = strstr(s, "\"boxes\"");
    if (p == nullptr || (p = strchr(p, '[')) == nullptr) return 0;
    int n = 0;
    while (n < max) {
        p++;
        while (*p == ' ') p++;
        if (*p != '[') break;                         // ] means no more boxes
        Box b;
        if (sscanf(p + 1, "%d ,%d ,%d ,%d ,%d ,%d", &b.x, &b.y, &b.w, &b.h, &b.score, &b.target) != 6) break;
        out[n++] = b;
        if ((p = strchr(p, ']')) == nullptr) break;   // end of this box
        p++;
        while (*p == ' ') p++;
        if (*p != ',') break;                         // , means another box follows
    }
    return n;
}

// Read the number of "type" (0: reply to a command, 1: recognition result) or "code" (0 means OK) in a message. -1 if missing
int read_int(const char *s, const char *key) {
    const char *p = strstr(s, key);
    int v = -1;
    if (p != nullptr && (p = strchr(p, ':')) != nullptr) sscanf(p + 1, "%d", &v);
    return v;
}

// From a recognition result, put the most confident crow in crow and whether there is a person in person. true if there is a crow
bool pick(const char *msg, Box *crow, bool *person) {
    Box boxes[10];
    int n = read_boxes(msg, boxes, 10);
    bool found = false;
    *person = false;
    for (int i = 0; i < n; i++) {
        if (boxes[i].target == PERSON && boxes[i].score >= PERSON_SCORE) *person = true;
        if (boxes[i].target == CROW && boxes[i].score >= SCORE && (!found || boxes[i].score > crow->score)) {
            *crow = boxes[i];
            found = true;
        }
    }
    return found;
}

// Check that the camera can see. Asked to recognise once, it sends back one result even when nothing is there
bool checking = false;                            // checking now
absolute_time_t asked;                            // when the check was asked for

void check_camera() {
    ai_write("AT+INVOKE=1,0,1\r\n");
    checking = true;
    asked = get_absolute_time();
}

// Guarding mode: keep recognising, and send the results (boxes) only when they change
void watch() {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // throw away earlier messages
    ai_write("AT+INVOKE=-1,1,1\r\n");
}

// Ask it to recognise the picture once, now that the head has stopped. true if a result came
// Use only a result that comes after the reply to the command (earlier results are pictures from before the head moved)
bool look(Box *crow, bool *found, bool *person) {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // throw away messages that piled up
    ai_write("AT+INVOKE=1,0,1\r\n");
    bool replied = false;
    absolute_time_t t0 = get_absolute_time();
    while (absolute_time_diff_us(t0, get_absolute_time()) < 2000 * 1000LL) {
        watchdog_update();
        int got = ai_message(m, sizeof(m));
        if (got < 0) return false;                // the AI camera does not answer
        if (got == 0) {
            sleep_ms(20);
            continue;
        }
        int type = read_int(m, "\"type\"");
        if (type == 0) replied = true;
        if (type == 1 && replied) {
            if (read_int(m, "\"code\"") > 0) return false;   // it could not take a picture
            *found = pick(m, crow, person);
            return true;
        }
    }
    return false;
}

// Turn a gap (in dots) into how far to move the head. No move within NEAR_PX. Always at least 1 degree otherwise
int deg_for(int d) {
    if (abs(d) <= NEAR_PX) return 0;
    int s = (int)(d * DEG_PER_PX * GAIN);
    return s != 0 ? s : (d > 0 ? 1 : -1);
}

// Move the head until the crow is at TX, TY in the picture, then spray
void chase(Box crow, int &pan, int &tilt) {
    absolute_time_t t0 = get_absolute_time();
    while (true) {
        int dx = crow.x - TX, dy = crow.y - TY;
        if (abs(dx) <= NEAR_PX && abs(dy) <= NEAR_PX) {
            printf("spray pan %d tilt %d\n", pan, tilt);
            shoot(pan, tilt, SHOT_MS, SWEEP);
            rest(REST_MS);
            return;
        }
        if (absolute_time_diff_us(t0, get_absolute_time()) > CHASE_MS * 1000LL) {
            printf("Could not line up (outside the head's range, or the crow kept moving)\n");
            return;
        }
        pan = limit(pan - deg_for(dx), PAN_MIN, PAN_MAX);       // crow on the right (larger x): turn right (smaller angle)
        tilt = limit(tilt - deg_for(dy), TILT_MIN, TILT_MAX);   // crow lower down (larger y): turn down
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        printf("follow pan %d tilt %d (gap x %d y %d)\n", pan, tilt, dx, dy);
        rest(SETTLE_MS);
        bool found = false, person = false;
        if (!look(&crow, &found, &person) || !found) {
            printf("Lost the crow\n");
            return;
        }
        if (person) {
            printf("A person is there, so stop\n");
            return;
        }
    }
}

int main() {
    stdio_init_all();
    gpio_init(PUMP);
    gpio_set_dir(PUMP, GPIO_OUT);
    gpio_put(PUMP, 0);
    gpio_init(VALVE);
    gpio_set_dir(VALVE, GPIO_OUT);
    gpio_put(VALVE, 0);
    servo_init(PAN);
    servo_init(TILT);
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    i2c_init(i2c0, 100 * 1000);                   // 100 kHz
    gpio_set_function(SDA, GPIO_FUNC_I2C);
    gpio_set_function(SCL, GPIO_FUNC_I2C);
    gpio_pull_up(SDA);
    gpio_pull_up(SCL);
    sleep_ms(3000);                               // wait for Serial Monitor to connect
    if (watchdog_enable_caused_reboot()) printf("It hung, so it restarted\n");
    while (ai_available() < 0) {
        printf("AI camera not found\n");
        sleep_ms(1000);
    }
    check_camera();                               // first check that it can see (then switch to guarding)
    watchdog_enable(3000, true);                  // restart if watchdog_update() does not come for 3 seconds
    printf("Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard\n");

    static char msg[2048];
    bool guard = false, touched = false;
    absolute_time_t start = get_absolute_time();
    absolute_time_t shown = start;                // when a box was last shown while aiming
    absolute_time_t looked = start;               // when the head was turned to the current direction while guarding
    int spot = 0;                                 // which direction of the look-around
    bool lost = false;                            // the AI camera does not answer (its power went off)
    bool blind = false;                           // cannot see (the ribbon cable came out)
    absolute_time_t heard = start;                // when the last message came from the AI camera
    while (true) {
        watchdog_update();
        int c = getchar_timeout_us(0);
        if (c != PICO_ERROR_TIMEOUT && c != '\r' && c != '\n') {
            touched = true;
            int step = (c >= 'A' && c <= 'Z') ? 5 : 1;
            if (c == 'a' || c == 'A') pan += step;
            if (c == 'd' || c == 'D') pan -= step;
            if (c == 'w' || c == 'W') tilt += step;
            if (c == 's' || c == 'S') tilt -= step;
            pan = limit(pan, PAN_MIN, PAN_MAX);
            tilt = limit(tilt, TILT_MIN, TILT_MAX);
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            if (c == 'f') shoot(pan, tilt, 300, 0);
            if (c == 'g') {
                guard = !guard;
                printf(guard ? "Guarding\n" : "Aim\n");
            } else {
                printf("aim pan %d tilt %d\n", pan, tilt);
            }
        }
        // while connected to a PC over USB (tud_mounted), do not start guarding by itself
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            printf("Guarding\n");
        }
        // While guarding, look around by turning the head left, middle, right, middle (the camera moves with the head)
        if (guard && absolute_time_diff_us(looked, get_absolute_time()) > LOOK_MS * 1000LL) {
            const int spots[4] = {PAN_MIN, (PAN_MIN + PAN_MAX) / 2, PAN_MAX, (PAN_MIN + PAN_MAX) / 2};
            spot = (spot + 1) % 4;
            pan = spots[spot];
            tilt = (TILT_MIN + TILT_MAX) / 2;
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            looked = get_absolute_time();
        }

        int got = ai_message(msg, sizeof(msg));
        if (got < 0) {                                // no I2C answer (its power went off)
            if (!lost) printf("Lost the AI camera\n");
            lost = true;
            sleep_ms(20);
            continue;
        }
        if (lost) {                                   // power is back. It has forgotten the command, so start with a check
            printf("AI camera is back\n");
            rest(3000);                               // wait for it to start up
            lost = false;
            check_camera();
            continue;
        }
        if (got == 0) {                               // no message yet
            if (checking && absolute_time_diff_us(asked, get_absolute_time()) > 3000 * 1000LL) {   // no result after 3 seconds
                if (!blind) printf("AI camera cannot see. Check the ribbon cable\n");
                blind = true;
                checking = false;
                heard = get_absolute_time();
            }
            if (!checking && absolute_time_diff_us(heard, get_absolute_time()) > (blind ? RETRY_MS : CHECK_MS) * 1000LL) check_camera();
            sleep_ms(20);
            continue;
        }
        heard = get_absolute_time();
        if (read_int(msg, "\"code\"") > 0) {          // the AI camera could not take a picture
            if (!blind) printf("AI camera cannot see. Check the ribbon cable\n");
            blind = true;
            checking = false;
            continue;
        }
        if (read_int(msg, "\"type\"") != 1) continue; // a reply to a command, not a recognition result
        if (blind) printf("AI camera can see again\n");
        blind = false;
        if (checking) {                               // the check result came. Switch back to guarding
            checking = false;
            watch();
        }
        Box crow;
        bool person = false;
        if (!pick(msg, &crow, &person)) continue;
        if (!guard) {                                 // while aiming, show it only once a second
            if (absolute_time_diff_us(shown, get_absolute_time()) < 1000 * 1000) continue;
            shown = get_absolute_time();
        }
        printf("crow x %d y %d confidence %d%s\n", crow.x, crow.y, crow.score, person ? " (person too)" : "");
        if (guard && !person) {
            chase(crow, pan, tilt);
            watch();                                  // back to guarding (from the one-off recognitions asked for while following)
            looked = heard = get_absolute_time();
        }
    }
}
```

- When it finds a crow, `chase()` follows it. It multiplies the gap between the middle of the crow box (x, y) and the place where the water hits (`TX`, `TY`) by the angle of one dot of the picture, `DEG_PER_PX`, to get how far to move the head. It does not move the whole way at once, only `GAIN` (60%). After waiting `SETTLE_MS` (0.3 seconds) it looks again with `look()`, and sprays once the gap is within `NEAR_PX` (8 dots)
- `look()` has the camera recognise a picture taken after the head stopped. It sends `AT+INVOKE=1,0,1` (once) and uses only a result that comes after the reply to that command, so it never uses a blurred picture from while the head was moving
- If it has not lined up after `CHASE_MS` (4 seconds) (the crow is outside the head's range, or keeps moving), it gives up and goes back to guarding
- While guarding, every `LOOK_MS` (3 seconds) it turns the head left, middle, right, middle to look around. Because the camera moves with the head, one camera can see a wide area
- With `AT+INVOKE=-1,1,1` in `watch()` the AI camera keeps recognising, and only when the result changes sends a message like `{"type": 1, "name": "INVOKE", … "boxes": [[95, 80, 30, 24, 87, 0]]}`. `-1` means "for ever", the middle `1` means "only when it changes", and the last `1` means "results only, no picture"
- The six numbers of a box are the middle x and y, width, height, confidence (0–100) and class number (0 is crow, 1 is person)
- When there is a person box, it does not spray even if there is a crow (`(person too)` appears). It stops for a person even at a low confidence of `PERSON_SCORE` (30), because spraying a person is worse than missing a crow
- While nothing is there, no messages come. It guards 24 hours a day, so it avoids needless traffic
- Instead, if no message comes for `CHECK_MS` (1 minute), `check_camera()` checks that the camera can see. With `AT+INVOKE=1,0,1` (once, sent even if unchanged), one result comes back even when nothing is there. When it does, the Pico switches back to guarding. If nothing comes within 3 seconds, or `"code"` is not 0 (no picture could be taken), it prints `AI camera cannot see. Check the ribbon cable` and checks again every 10 seconds
- When its power goes off, the AI camera forgets the command. When the Pico gets no I2C answer it prints `Lost the AI camera`, and when the answer comes back it starts with a check
- The watchdog, and not guarding while connected to a PC, work as in stage 1

Once it is written, first check the connection. Open Serial Monitor and show the camera a printed crow photo. If something like `crow x 52 y 47 confidence 82` appears, everything from the AI camera to the Pico is connected.

#### Measuring where the water hits

Measure where in the picture the crow appears when the water hits it (`TX`, `TY`). The picture is 192×192 dots and its middle is (96, 96). Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with it, so the crow appears a little below the middle of the picture.

1. **Print a crow photo** and put it where crows often perch (the handrail, for example)
2. Plug the AC adapter into the socket and connect USB to the PC. Open Serial Monitor
3. Point the nozzle at the printed crow with `a` `d` (left/right) and `w` `s` (up/down). Pressing `f` sprays for just 0.3 seconds, so adjust until it hits the crow
4. When it hits, note down the x and y of the `crow x 98 y 121` shown at that moment
5. Write those numbers into `TX` and `TY` in the program, and write it to the Pico again
6. Start guarding with `g` and move the printed crow a little. If the head turns to the crow and the water hits it, you are done

```cpp
const int TX = 98, TY = 121;        // example of the numbers you noted down
```

#### Reading Serial Monitor

```text
Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard
crow x 52 y 47 confidence 82        ← printed crow put in place
aim pan 96 tilt 84
crow x 98 y 121 confidence 85       ← f hit it. Put this x and y into TX and TY
Guarding
crow x 150 y 90 confidence 74
follow pan 83 tilt 94 (gap x 52 y -31)
follow pan 80 tilt 95 (gap x 21 y -12)
spray pan 80 tilt 95
crow x 101 y 70 confidence 71 (person too)
```

| What appears | Cause and fix |
| --- | --- |
| `AI camera not found` again and again | Check whether SDA (pin 16) and SCL (pin 17) are swapped, the GND, and the AI camera's USB-C power. Make sure you are using the XIAO holes, not the Grove socket |
| Nothing appears (even when you show it a crow) | There is no model in the AI camera. Check on the SenseCraft AI page that a box appears round a crow |
| `Lost the AI camera` | The AI camera's USB-C power went off. Plug it back in: `AI camera is back` appears and it goes back to guarding by itself |
| `AI camera cannot see. Check the ribbon cable` | The camera's ribbon cable came out or is upside down. Unplug the AI camera's USB-C, reseat the ribbon cable, then plug USB-C back in (the AI camera looks for its camera at power-on). When fixed, `AI camera can see again` appears |
| `crow …` appears but the confidence is always low | Not enough training photos. Add photos taken on the balcony and train again |
| People are shown as `crow` too | The class numbers of `crow` and `person` are swapped. Look at the order in `classes.txt` and fix `CROW` and `PERSON` |
| `follow …` appears many times and the head swings back and forth | It moves too far each time. Make `GAIN` smaller (0.4, for example) |
| The head turns away from the crow | The camera is fitted upside down. Refit it so the picture is the right way up on the SenseCraft AI screen |
| `Could not line up` appears often | The crow is outside the head's range (`PAN_MIN` and the others). Turn the box with the ball head so the perch is inside the range |
| `Lost the crow` appears often | The picture is blurred after the head moves. Make `SETTLE_MS` larger (500, for example) |
| The water passes above or below the crow | The crow is at a different distance from when you lined it up (the further, the more the water drops). Line it up again where crows often perch |
| Turning the head pulls the wires | Make the loop behind the pan-tilt bigger |

## Fixing it to the balcony handrail

[role:hw]

![How to fix it to the handrail (seen from the side)](images/en/mount.svg)

1. Drill a 6.5 mm hole in the middle of the bottom of the box
2. Pass the ball head's screw up through the hole and tighten it from inside the box with the washer and nut
3. Fix the pan-tilt to the middle of the box lid with screws or double-sided tape. Pass the servo wires into the box through a small hole in the lid
4. Cut a window in the middle of the front of the box (right below the pan axis) so the stage 1 camera can see out, and fix the camera from inside with double-sided tape. The camera and the pan-tilt sit on one vertical line, so the crow's left-right direction seen by the camera is the direction to turn the head (the stage 2 AI camera goes in the case on the pan-tilt head)
5. Clamp the super clamp onto the handrail, tighten it and attach the ball head. Turn the box so the camera and nozzle face **into your own balcony** (where crows come), and tighten the ball head's knob
6. Pass the safety wire through the handrail and a hole in the box and fasten it
7. Put the pump, valve and plastic bottle on the floor. Fix the tube from the valve along the handrail with cable ties and run it to the nozzle
8. Plug the AC adapter into a socket indoors, and run the wire where rain does not reach it

- Spray water only inside your own balcony. Narrow the head's range with `PAN_MIN` and the others so water does not go to the flat below, next door or the street
- On rainy days, at night and while you are out, unplug it to stop it. Face the box's window and holes down or sideways so rain does not get in
- In blocks of flats, check the building rules on whether you may attach things to the handrail
- You must not hurt or catch crows (Japan's Wildlife Protection and Hunting Management Act). This device is for startling them with water and keeping them away

## Turning it into a product

The shape in this appendix is for checking how it works on your own balcony. To sell it for cattle barns, change these parts.

| Part | Who | This appendix | Product |
| --- | --- | --- | --- |
| Mounting | [role:hw] | Clamp and ball head on a handrail | Brackets (U-bolts and so on) on a barn's posts, beams or scaffold pipes. One person can fit it from a stepladder |
| Look | [role:hw] | Servos, tube and wires are outside | The pan-tilt also goes inside one cover. Only two things come out: the power cable and the hose |
| Camera | [role:both] | Stage 2 has one camera on the pan-tilt head (while the head is turned, it cannot see elsewhere) | A fixed wide-angle camera watches the whole area, and the head camera aims. A Raspberry Pi 5 has two camera sockets. The head camera's cable bends every time the head turns, so limit how far it turns and give the cable a loose loop |
| Pan-tilt | [role:hw] | MG90S | Stepper motors with quiet drivers. Little wears out, and they are less likely to startle cows (waterproof servos wear out their gears) |
| Water | [role:hw] | PET bottle, pump and valve (can also try tap water) | Works with either a water supply or a tank. The unit always sprays through a solenoid valve, and a water supply connects straight to it (no pump, so it lasts longer). Where there is no water supply, a tank-and-pump set connects in its place (the pump runs only when spraying). The program is the same for both. Drain the water after spraying so it does not freeze. A rotary joint where the head turns, so the hose does not crack from bending |
| Power | [role:hw] | AC adapter (indoors) | A waterproof power supply with the PSE mark, from the barn's 100 V |
| Circuit | [role:hw] | Breadboard | One circuit board (drawn in KiCad), with a fuse, protection against wiring the power backwards, and waterproof connectors. A vent in the box (against condensation) and a coating on the board (against rust) |
| Setting the aim | [role:sw] | PC Serial Monitor | A phone screen or buttons |
| What you can see | [role:both] | Serial Monitor | A lamp showing whether it is working (green, red), and a button to press for "stop for 1 hour" when working nearby |
| AI | [role:sw] | Stage 2's Grove Vision AI V2 | The same kind of board with an NPU. The product does not need to record video, so it costs about 20,000 yen less per unit than using a Raspberry Pi 5. Also compare how many years each can be bought. With a Raspberry Pi, make the SD card read-only so a power cut does not break it |
| When connected to a Raspberry Pi 5 | [role:both] | Not connected (the AI camera sends the crow's x,y to the Pico over I2C, and the Pico moves the head to line it up) | The Raspberry Pi decides the angles and sends them to the Pico as one line of text over UART (115200bps), for example `SHOT 96 84 1500`. The Pico receives only angles, and stops by the head's range and the length of the water |

In a barn, dust and cobwebs dirty the camera window, ammonia rusts metal, pressure washers spray water on it, and cows lick and chew things. Make the window removable so it can be wiped, use stainless steel screws, and mount it out of the cows' reach.

Even when making it cheaper, do not cut the fuse, the PSE-marked power supply, the waterproofing or the Pico's safety stops (the head's range and how long it sprays). They protect cows, people and against fire. Nor do you cut things like the vent against condensation or the hose's rotary joint, which cost a few hundred yen and add years of life.

## Summary

- Stage 1 uses only the OV7670 and the Pico. It compares the brightness of 16×16 squares with the last picture and takes the middle of the changed squares as "where it moved"
- In stage 2, the Grove Vision AI V2 in a case on the pan-tilt head sends the Pico the boxes of the crows and people it has learned, over I2C. It sprays only when there is a crow and no person
- The pan-tilt is two servos (GP6, GP7). A 0.5–2.5 ms pulse every 20 ms sets the angle
- In stage 1, measure "this place in the picture is hit at these angles" for two targets, and use a straight line between them to get the angles. Put the camera right below the pan axis. In stage 2 the camera moves with the head, so it moves the head until the crow is at the place in the picture where the water hits (`TX`, `TY`)
- The pump and the valve are 12 V. MOSFET modules (GP22 and GP26) switch them on and off, each with a 1N4007 diode across it. The pump starts first, and the valve opens 0.3 seconds later. The 5 V for the servos and Pico is made from 12 V with a step-down module
- Connect the AI camera to the Pico with the SDA and SCL on the XIAO holes (3.3 V), not the Grove socket (5 V)
- Spray only inside your own balcony, and limit the head's range in the program
- To make it a product, change to brackets for barn posts, one cover, a long-lasting pan-tilt (stepper motors), a solenoid valve that works with a water supply or a tank, a box that does not collect condensation, a circuit board and setting the aim from a phone. Keep stage 2's NPU board for the AI to lower the cost

## Exercises

```quiz
Q: In stage 1, which GP number on the Pico does the camera's D0 connect to?
A: 14 | GP14
E: D0–D7 go to GP14–GP21, eight in a row. If they are not in a row, the library cannot read them.

Q: Of a servo's three wires, which colour goes to a Pico GP?
A: orange | Orange
E: Orange is the signal. Red is 5 V (+) and brown is GND (−); the 5 V comes from the step-down module.

Q: Every how many milliseconds is the pulse that sets a servo's angle sent?
A: 20 | 20ms | 20 ms
E: A 0.5–2.5 ms pulse every 20 ms sets 0–180 degrees by its length. `pwm_set_wrap(slice, 19999)` gives the 20 ms.

Q: In stage 1, into squares of how many dots is the picture divided to compare brightness?
A: 16×16 | 16x16 | 16
E: Comparing dot by dot, small flickers would always count as "moved". A 320×240 picture becomes 20 across × 15 down squares.

Q: To how many volts do you set the step-down module's output before connecting the servos?
A: 5 | 5V | 5.0V | 5.0
E: Before setting, it may give nearly 12 V, which breaks the servos and the Pico. Turn the small screw while measuring with the multimeter.

Q: When spraying, which do you start first, the pump or the valve?
A: pump | the pump
E: Run the pump, and after 0.3 seconds, once the pressure is up, open the valve. When stopping, closing the valve first cuts the water off cleanly. On tap water there is no pump, and the valve alone works the same way.

Q: What is the AI camera's (Grove Vision AI V2) I2C address in hexadecimal?
A: 0x62 | 62
E: The Pico sends AT+… commands to 0x62 and receives the box messages.

Q: In stage 1, if you cut the camera window right below the pan axis, which stops being off: left-right or up-down?
A: left-right | left right | sideways | horizontal
E: The camera and the pan-tilt sit on one vertical line, so the crow's left-right direction seen by the camera is the direction to turn the head, near or far. Up-down is still off by the height between the camera and the nozzle and by how much the water drops, so you line it up with two targets.

Q: In stage 2, when the water hits the crow, does the crow appear above or below the middle of the picture?
A: below | Below | below the middle
E: Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with the nozzle, so the crow appears a little below the middle of the picture. That is why `TY` is larger than 96.

Q: At how many volts do the SDA and SCL of the AI camera's Grove 4-wire socket work?
A: 5V | 5 | 5 V
E: The Grove socket's SDA and SCL work at 5 V. Pico pins take only up to 3.3 V, so connect to the SDA and SCL on the XIAO holes (3.3 V).
```
