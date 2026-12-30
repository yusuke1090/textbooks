# Appendix H. Building a crow-chasing system

[roles]

![Large-billed crow (Osaka)](images/h-crow.jpg)

Build a device that recognises crows with an AI camera, points a nozzle at them and sprays water to chase them away. No PC or Raspberry Pi is needed: it runs on the AI camera and the Pico alone. First, try it fixed to the handrail of your own balcony. It is only water, so it does not hurt the crows, or any cows or people nearby.

The AI camera (Grove Vision AI V2) learns crows and people, so it sprays only crows, and not while a person is in view. You build it in this order: the pan-tilt and water, then the AI camera, then the record, then aiming at crows. The pan-tilt and water can be checked without the AI camera.

## The overall shape

![The finished system in 3D (tap a part for its name and size, 🧩 Exploded to spread out the inside, ▶ Play to watch it spray)](3d/crow.html?en)

```text
AI camera          recognises crows and people and gives their place in the picture (in a case, fitted to the pan-tilt head)
   │ I2C (2 wires)
   ▼
Pico               moves the head until the crow is where the water hits in the picture, then sprays
   ├─ 2 servos           point the nozzle left/right and up/down
   ├─ MOSFET module      runs the 12 V pump to build water pressure (not needed on tap water)
   ├─ MOSFET module      opens the 12 V solenoid valve to spray water
   └─ microSD            writes down what happens (to find out later why it stopped or broke off)
```

The Pico alone cannot run an AI that recognises crows (it has only 264 KB of memory). So an AI camera, whose microcontroller has a chip for AI (an NPU), does the recognising, and the Pico just aims and sprays.

It stands outdoors, so even the prototype is built to take rain. The Pico box sits at the top, and the pan-tilt, camera and nozzle hang upside down below it, so the box is their roof. A roof does not stop rain from the side, splashes or condensation, though, so the boards, camera and pump go in boxes with a rubber gasket (IP65), the servos are waterproof ones, and the wires and hose are gathered into one protective conduit.

## Building it as two people

If you split it into hardware (circuit and body) and software (AI and programs), two people can work at the same time. Each section and thing to buy is marked with who does it. On the textbook site, the buttons at the top show only the hardware or software part.

| Who | What they make | What they buy |
| --- | --- | --- |
| [role:hw] | The pan-tilt and water circuit, the AI camera's wiring and head case, the microSD wiring, waterproofing, fixing it to the handrail | Everything in What you need, plus the jumper wires and head case from the AI camera's list, and everything in the record's list |
| [role:sw] | The AI that recognises crows (train it on published photos and put it in the AI camera) | The AI camera and camera, and the USB-C cable |
| [role:both] | The Pico program (decide together who writes it). Lining up the aim and leaving it on guard | — |

Decide on one home for testing. The balcony tests happen there, so the hardware person takes what they build to that home.

## What you need

[role:hw]

### Pan-tilt and water

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:pico] | Pico | 1 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://www.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | Your current RP2040 one. No wireless needed |
| [buy:breadboard] | Breadboard | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95) · [AliExpress](https://www.aliexpress.com/w/wholesale-half-breadboard-400.html) | The one from Appendix G |
| [buy:ds3218] | DS3218 waterproof servo (the **180°** one) | 2 | [Amazon](https://www.amazon.co.jp/s?k=DS3218+%E9%98%B2%E6%B0%B4+%E3%82%B5%E3%83%BC%E3%83%9C+180%E5%BA%A6) · [AliExpress](https://www.aliexpress.com/w/wholesale-ds3218-waterproof-servo-180.html) | For the pan-tilt. Stands up to rain and spray (IP66). There is also a 270° version, so choose 180°. About 1,500–2,500 yen each (**DS3218 servo 180**) |
| [buy:pantilt-std] | Pan-tilt bracket (aluminium, for standard-size servos) and 25-tooth metal servo horns | 1 set (2 horns) | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%91%E3%83%B3%E3%83%81%E3%83%AB%E3%83%88+%E3%83%96%E3%83%A9%E3%82%B1%E3%83%83%E3%83%88+MG996R+%E3%82%A2%E3%83%AB%E3%83%9F) · [AliExpress](https://www.aliexpress.com/w/wholesale-pan-tilt-bracket-mg996r-25t-horn.html) | A stand that two servos turn left/right and up/down. A set that includes the horns is easiest. About 1,000–1,500 yen (**pan tilt bracket MG996R 25T**) |
| [buy:pump] | 12 V diaphragm pump (RS-385 or similar) | 1 | [Amazon](https://www.amazon.co.jp/s?k=385+%E3%83%80%E3%82%A4%E3%83%A4%E3%83%95%E3%83%A9%E3%83%A0%E3%83%9D%E3%83%B3%E3%83%97+12V) · [AliExpress](https://www.aliexpress.com/w/wholesale-385-diaphragm-pump-12v.html) | Sucks water up and pushes it out. It does not need to sit in the water (self-priming). About 700–1,700 yen (**385 diaphragm pump 12V**) |
| [buy:valve] | 12 V solenoid valve (direct-acting, normally closed; 2W025-08 or similar) | 1 | [Amazon](https://www.amazon.co.jp/s?k=2W025-08+%E9%9B%BB%E7%A3%81%E5%BC%81+12V) · [AliExpress](https://www.aliexpress.com/w/wholesale-2w025-08-solenoid-valve-12v.html) | Opens only while powered and lets the water through. About 1,000–1,500 yen (**2W025-08 12V solenoid valve**) |
| [buy:barb] | Hose barbs (1/4-inch thread → 8 mm tube) and sealing tape | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9B%E3%83%BC%E3%82%B9%E3%83%8B%E3%83%83%E3%83%97%E3%83%AB+1%2F4+8mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-1-4-bsp-hose-barb-8mm.html) | For the valve's two ports. Wrap sealing tape round the thread before tightening |
| [buy:tube-4m] | Silicone tube (8 mm inner, 12 mm outer diameter) | 4 m | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%B3%E3%83%81%E3%83%A5%E3%83%BC%E3%83%96+%E5%86%85%E5%BE%848mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-tube-8mm-id.html) | Joins the pump, valve and nozzle. Choose a soft one (easier for the servos to move) |
| [buy:nozzle] | Nozzle | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E7%9C%9F%E9%8D%AE+%E3%83%8E%E3%82%BA%E3%83%AB+8mm+%E3%83%9B%E3%83%BC%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-brass-nozzle-8mm-hose-barb.html) | Push it into the end of the tube. A metal nozzle with a 1–2 mm hole, or a ballpoint pen barrel |
| [buy:bottle] | 2 L plastic bottle | 1 | — | Holds the water |
| [buy:adapter5a] | 12 V 5 A AC adapter (5.5×2.1 mm plug) and a DC jack screw terminal | 1 set | [Amazon](https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+12V+5A+PSE+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0) · [AliExpress](https://www.aliexpress.com/w/wholesale-dc-female-jack-screw-terminal-5.5x2.1.html) | Power for the pump, valve and servos. They all run at once, hence 5 A. Choose one with the PSE mark |
| [buy:buck5a] | DC-DC step-down module (5 A, with screw terminals; XL4015 or similar) | 1 | [Amazon](https://www.amazon.co.jp/s?k=XL4015+5A+%E9%99%8D%E5%9C%A7+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-xl4015-5a-step-down-module.html) | Makes the 5 V for the servos, AI camera and Pico from 12 V. Each servo draws about 2 A as it starts moving, so a 3 A LM2596 is not enough. About 300 yen |
| [buy:mosfet] | MOSFET module (D4184 or similar) | 2 | [Amazon](https://www.amazon.co.jp/s?k=D4184+MOSFET+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-d4184-mosfet-module.html) | One for the pump and one for the valve. Choose ones that work with a **3.3 V** signal |
| [buy:1n4007] | Diode 1N4007 | 2 | [Amazon](https://www.amazon.co.jp/s?k=1N4007+%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://www.aliexpress.com/w/wholesale-1n4007-diode.html) | One beside the pump and one beside the valve. Protects the Pico from the reverse voltage when they switch off |
| [buy:1n5819] | Schottky diode 1N5819 | 1 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://www.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | From 5 V into the Pico's VSYS. Even with the PC's USB still connected, the two supplies do not fight |
| [buy:cap470] | Electrolytic capacitor 470 µF 16 V | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E8%A7%A3%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+470uF+16V) · [AliExpress](https://www.aliexpress.com/w/wholesale-470uf-16v-electrolytic-capacitor.html) | Between the 5 V + and − rails. Smooths the voltage dip when the servos start moving |
| [buy:jumper-mm] | Jumper wires | About 15 male–male | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | For the servo connectors (female) and the screw terminals |
| [buy:tester] | Multimeter | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-digital-multimeter.html) | To set the step-down module's voltage (Chapter 2) |
| [buy:wattmeter] | DC watt meter (the kind with SOURCE and LOAD wires), plus a DC jack and a DC plug with screw terminals | 1 set | [Amazon](https://www.amazon.co.jp/s?k=DC+%E3%83%AF%E3%83%83%E3%83%88%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC+60V+100A) · [AliExpress](https://www.aliexpress.com/w/wholesale-dc-watt-meter-60v-100a.html) | To measure the energy used in a day ("Measuring the energy used"). Not needed if you will never use solar. About 2,000 yen |

![Servo motor (the photo is the small SG90; the DS3218 is bigger, 40×20×40 mm, with the same three wires)](images/h-servo.jpg)

- A servo has three wires: **orange is the signal, red is + (5 V), brown is − (GND)**. On some, white is the signal and black is −
- Do not choose a MOSFET module with an **IRF520**. With a 3.3 V signal it barely lets current through, and neither the pump nor the valve works
- Choose a **direct-acting** solenoid valve. Cheap plastic ones (pilot-operated) do not open when the water pressure is low

### For fixing it to the handrail

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:clamp-double] | Double super clamp (for cameras, with two jaws) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%80%E3%83%96%E3%83%AB+%E3%82%B9%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF%E3%83%A9%E3%83%B3%E3%83%97) · [AliExpress](https://www.aliexpress.com/w/wholesale-double-super-clamp.html) | One jaw grips the handrail, the other the pipe below. Measure the handrail and choose one that opens wide enough (15–50 mm, for example). About 3,000 yen |
| [buy:post] | Stainless steel pipe (25 mm outside, about 60 cm long) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E4%B8%B8%E3%83%91%E3%82%A4%E3%83%97+25mm+600mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-stainless-steel-pipe-25mm.html) | Stands beside the handrail and holds the box at its top end. Choose solid stainless (a steel pipe with only a stainless skin rusts from the cut ends). A 91 cm one can be used without cutting. About 1,400 yen |
| [buy:saddle] | Pipe saddles (for 25 mm pipe, with a screw on each side, stainless steel) | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%82%B5%E3%83%89%E3%83%AB%E3%83%90%E3%83%B3%E3%83%89+%E4%B8%A1%E3%82%B5%E3%83%89%E3%83%AB+25mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-stainless-pipe-saddle-clamp-25mm.html) | Fix the pipe to the back of the box. "25A" saddles are for 34 mm pipe, so do not mix them up |
| [buy:box-150] | Waterproof box (**IP65**, about 15×15×7 cm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+150x150x70) · [AliExpress](https://www.aliexpress.com/w/wholesale-ip65-junction-box-150x150x70.html) | The "Pico box". One whose lid has a rubber gasket and closes with screws. Holds the breadboard, step-down module and MOSFET modules. It is also the roof over the pan-tilt that hangs below, so do not choose a smaller one. About 1,300 yen |
| [buy:m4] | M4 screws (15 mm long), nuts and wide washers (stainless steel) | 8 sets | [Amazon](https://www.amazon.co.jp/s?k=M4+15mm+%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%81%AD%E3%81%98+%E3%83%8A%E3%83%83%E3%83%88+%E3%83%AF%E3%83%83%E3%82%B7%E3%83%A3%E3%83%BC+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://www.aliexpress.com/w/wholesale-m4-stainless-screw-nut-washer-set.html) | 4 sets for the saddles and 4 for the pan-tilt base, to fix them to the box |
| [buy:safetywire-2] | Safety wire (for cameras) | 2 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%AB%E3%83%A1%E3%83%A9+%E8%90%BD%E4%B8%8B%E9%98%B2%E6%AD%A2%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://www.aliexpress.com/w/wholesale-camera-safety-wire.html) | Tie the box to the handrail, and the pan-tilt head to the box, so nothing falls even if a part comes off |
| [buy:ties] | Cable ties | A few | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99%E6%80%A7) · [AliExpress](https://www.aliexpress.com/w/wholesale-uv-resistant-cable-ties.html) | Fix the conduit and cables to the handrail and the pipe. Black ones that stand up to sunlight |
| [buy:ties-long] | Long cable ties (about 35 cm, black ones that stand up to sunlight) | 4 | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99+370mm+%E9%BB%92) · [AliExpress](https://www.aliexpress.com/w/wholesale-uv-resistant-cable-ties-370mm.html) | Strap the camera's box and the nozzle to the pan-tilt head together (2 are spares) |
| [buy:spacer] | Rubber block (15 mm thick, about 3×4 cm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B4%E3%83%A0%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF+15mm+%E9%BB%92) · [AliExpress](https://www.aliexpress.com/w/wholesale-rubber-block-15mm.html) | Goes between the pan-tilt bracket and the camera's box. About 400 yen |

### For waterproofing

| Bought | Item | How many | Where to buy | Notes |
| --- | --- | --- | --- | --- |
| [buy:waterbox] | Waterproof box (**IP65**, about 20×15×10 cm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+200x150x100) · [AliExpress](https://www.aliexpress.com/w/wholesale-waterproof-junction-box-200x150x100.html) | The "water box". Holds the pump and valve and stands on the floor. With a clear lid you see leaks at once. About 1,500 yen |
| [buy:glands] | Cable glands PG9 (for 4–8 mm cables) and PG16 (for 10–14 mm) | 6 PG9, 1 PG16 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89+PG9+PG16+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://www.aliexpress.com/w/wholesale-pg9-pg16-cable-gland.html) | Parts that fit in a hole in the box and squeeze rubber round the cable. A set of mixed sizes is about 1,000 yen |
| [buy:pf28] | PF conduit 28 (28 mm inside) and a PF conduit connector 28 | 1.5 m, 1 connector | [Amazon](https://www.amazon.co.jp/s?k=PF%E7%AE%A1+28+%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%BF) · [AliExpress](https://www.aliexpress.com/w/wholesale-flexible-corrugated-conduit-28mm.html) | The protective pipe that gathers the wires and hose into one. Choose one for outdoor use that stands up to sunlight. Also in the electrical section of DIY shops. About 1,000 yen |
| [buy:cable4c-35] | Round 4-core cable (VCTF 0.3 mm², about 5 mm thick) | 3.5 m | [Amazon](https://www.amazon.co.jp/s?k=VCTF+0.3sq+4%E8%8A%AF+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-4-core-round-cable-22awg.html) | For the AI camera (60 cm) and for the pump and valve (2.4 m) |
| [buy:cable2c] | Round 2-core cable (VCTF 0.75 mm², about 6.6 mm thick) | From the indoor socket to the box, plus 1 m | [Amazon](https://www.amazon.co.jp/s?k=VCTF+0.75sq+2%E8%8A%AF+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB) · [AliExpress](https://www.aliexpress.com/w/wholesale-2-core-round-cable-18awg.html) | Carries the 12 V from indoors to the box |
| [buy:dcpair] | DC jack and DC plug screw terminals (5.5×2.1 mm) | 1 of each | [Amazon](https://www.amazon.co.jp/s?k=DC%E3%83%97%E3%83%A9%E3%82%B0+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0+5.5x2.1) · [AliExpress](https://www.aliexpress.com/w/wholesale-dc-power-plug-jack-screw-terminal-5.5x2.1.html) | For the two ends of the 12 V cable: the jack indoors, the plug at the box |
| [buy:stepdrill] | Step drill bit (up to about 35 mm) | 1 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%83%89%E3%83%AA%E3%83%AB+35mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-step-drill-bit-35mm.html) | Makes round holes in the boxes: 16 mm for PG9, 22 mm for PG16, 34 mm for the PF conduit connector |
| [buy:sealant] | Self-fusing tape and silicone sealant (oxime or alkoxy type) | 1 of each | [Amazon](https://www.amazon.co.jp/s?k=%E8%87%AA%E5%B7%B1%E8%9E%8D%E7%9D%80%E3%83%86%E3%83%BC%E3%83%97+%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%BC%E3%83%A9%E3%83%B3%E3%83%88+%E8%84%B1%E3%82%A2%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%AB%E5%9E%8B) · [AliExpress](https://www.aliexpress.com/w/wholesale-self-fusing-silicone-tape.html) | Close the gaps. Do not choose sealant that smells of vinegar (acetic type): it rusts metal |
| [buy:rubberwasher-m4] | Rubber washers (for M4, 8 of them) and heat-shrink tubing | 1 set | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B4%E3%83%A0%E3%83%AF%E3%83%83%E3%82%B7%E3%83%A3%E3%83%BC+M4) · [AliExpress](https://www.aliexpress.com/w/wholesale-m4-rubber-washer.html) | Stop water at the screw holes, and cover the soldered joints |
| [buy:silicagel] | Desiccant (silica gel) | 5 packets | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%AB%E3%82%B2%E3%83%AB+%E4%B9%BE%E7%87%A5%E5%89%A4+%E5%B0%8F%E8%A2%8B) · [AliExpress](https://www.aliexpress.com/w/wholesale-silica-gel-packets.html) | Takes the damp out of the boxes, so the front of the lens does not mist up |

## Making the pan-tilt and water

First, make the pan-tilt and water and check them. You do not need the AI camera for this, so it can go on at the same time as training the AI camera.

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

Leave everything without a number as it is (Pico SDK version, Features, the already-ticked Use project name as entry point file name, and Debugger at the bottom). The servos' PWM and the AI camera's I2C are added in step 4.

3. Press **Create** at the very bottom. VS Code reopens in `~/dev/crow`; if `crow.cpp` and `CMakeLists.txt` appear on the left, it worked (the first time takes a few minutes to download the SDK)
4. Add `hardware_pwm` and `hardware_i2c` to `target_link_libraries` in `CMakeLists.txt`

```cmake
target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        hardware_i2c)
```

| Added line | Meaning |
| --- | --- |
| `hardware_pwm` | PWM, which makes the pulses sent to the servos (Chapter 7) |
| `hardware_i2c` | I2C, for talking to the AI camera (used later in "Aiming at crows") |

### Connecting the pan-tilt

[role:hw]

First, connect the two pan-tilt servos. The water (the pump and valve) is connected later, in "Connecting the water", after you have checked that the servos turn.

A Pico pin gives only 3.3 V and a tiny current, so it cannot run the servos, pump or valve directly. The power comes from a 12 V AC adapter and is shared out like this.

| Power | How it is made | What uses it |
| --- | --- | --- |
| 12 V | The AC adapter | The pump and valve (the MOSFET modules switch them on and off) |
| 5 V | The step-down module makes it from 12 V | The two servos, the AI camera and the Pico's VSYS |

First, set the step-down module's output to 5 V. If you connect the servos or the Pico before setting it, nearly 12 V reaches them and they break.

1. Push the AC adapter's plug into the DC jack screw terminal, and fix the terminal's + to the module's IN+ and − to IN−
2. Plug the adapter into the wall, set the multimeter to DC voltage (V⎓) and touch the probes to OUT+ and OUT−
3. Turn the small screw on top of the blue part with a screwdriver. Stop at **5.0 V** (on most modules, turning it left lowers the voltage). If there are two blue parts, it is the one that changes the voltage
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
| Servo red and brown (both servos) | Step-down module OUT+ and OUT− (three wires in each terminal, with the ones to the breadboard) |

1. Unplug USB and unplug the AC adapter from the wall
2. Connect the step-down module's OUT+ to the bottom + rail and OUT− to the bottom − rail (fix male–male wires in the screw terminals and push them in). Also push the capacitor in between the + and − rails
3. Connect the bottom − rail to the pin 38 column (hole i). Push the 1N5819 diode in with the side without the band in the bottom + rail and the banded side in the pin 39 (VSYS) column
4. Push three male–male wires into each servo connector (female) to extend it. Put the pan servo's orange in the pin 9 (GP6) column and the tilt servo's orange in the pin 10 (GP7) column (holes a or b). Screw the two reds into the step-down module's OUT+ and the two browns into OUT−, together with the wires from step 2

![Video: wiring the pan-tilt, up to the servos turning](videos/en/servo-wiring.mp4)

- Do not push the servos' red and brown into the breadboard rails. Each servo draws about 2 A as it starts moving, and the breadboard's thin springs get hot
- Do not take the servos' 5 V from the Pico's 3V3 or VBUS. Servos draw a large current when they start moving, and the Pico stops
- Join the GNDs (Pico, servos, step-down module). If they are not joined, the servos cannot read the signal

### Checking the pan-tilt

[role:hw]

Replace the contents of `crow.cpp` with the next program. It moves the head with keys and sprays water, to check the pan-tilt and water. You replace it with the real crow-aiming program later, in "Aiming at crows".

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/pwm.h"

// GPs we connected
const uint PAN = 6;                 // pan servo (orange wire)
const uint TILT = 7;                // tilt servo
const uint PUMP = 22;               // signal of the pump's MOSFET module
const uint VALVE = 26;              // signal of the valve's MOSFET module
const int PAN_MIN = 45, PAN_MAX = 135;      // angles the head may turn to; narrow them so water stays inside your balcony
const int TILT_MIN = 60, TILT_MAX = 120;
const bool PAN_FLIP = true, TILT_FLIP = true;   // hung upside down, the servos turn the other way

// Servo: send a 0.5–2.5 ms pulse every 20 ms, and its length sets the angle (0–180 degrees)
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1 count = 1 microsecond
    pwm_set_wrap(slice, 19999);                                   // every 20 ms
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    if (pin == PAN ? PAN_FLIP : TILT_FLIP) deg = 180 - deg;       // undo hanging upside down
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0 degrees → 0.5 ms, 180 degrees → 2.5 ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

// spray water for ms milliseconds
void shoot(int ms) {
    gpio_put(PUMP, 1);                 // the MOSFET lets current through and the pump runs (not connected on tap water)
    sleep_ms(300);                     // wait for the pressure to rise
    gpio_put(VALVE, 1);                // the valve opens and water comes out
    sleep_ms(ms);
    gpio_put(VALVE, 0);                // closing the valve first cuts the water off cleanly
    gpio_put(PUMP, 0);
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
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;   // face the middle first
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    sleep_ms(3000);                    // wait for Serial Monitor to connect
    printf("Check: a d left/right, w s up/down (capitals = 5 degrees), f water\n");
    while (true) {
        int c = getchar_timeout_us(100 * 1000);        // a key from Serial Monitor (the newline from Enter is ignored)
        if (c == PICO_ERROR_TIMEOUT || c == '\r' || c == '\n') continue;
        int step = (c >= 'A' && c <= 'Z') ? 5 : 1;
        if (c == 'a' || c == 'A') pan += step;
        if (c == 'd' || c == 'D') pan -= step;
        if (c == 'w' || c == 'W') tilt += step;
        if (c == 's' || c == 'S') tilt -= step;
        pan = limit(pan, PAN_MIN, PAN_MAX);
        tilt = limit(tilt, TILT_MIN, TILT_MAX);
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        if (c == 'f') shoot(300);                     // just 0.3 seconds
        printf("aim pan %d tilt %d\n", pan, tilt);
    }
}
```

- In the real thing the pan-tilt hangs upside down below the box. Upside down, the servos turn the other way, so `servo_set()` mirrors the angle while `PAN_FLIP` and `TILT_FLIP` are `true`
- `servo_set()` turns an angle into the length of the pulse sent every 20 ms. `limit()` keeps the head inside `PAN_MIN`–`PAN_MAX` and the others
- `shoot()` runs the pump and opens the valve 0.3 seconds later, once the pressure is up. When stopping, it closes the valve first

1. Turn the pan-tilt upside down, as it will be in the real thing. Fix its base firmly with cable ties under a board that sticks out from the edge of a table
2. Plug the AC adapter into the wall, connect USB to the PC and write the program with **Compile → Run (USB)**
3. Open Serial Monitor. Every key is typed in the input box at the bottom and sent with Enter
4. Sending `A` (capital) turns the pan servo, and `W` turns the tilt servo, 5 degrees at a time

The DS3218 is strong, so while the power is on, keep your fingers out of the pan-tilt bracket.

```text
Check: a d left/right, w s up/down (capitals = 5 degrees), f water
aim pan 95 tilt 90              ← sent A (the pan servo turns)
aim pan 95 tilt 95              ← sent W (the tilt servo turns)
```

If the two servos turn a little each time you send a key, it worked. Also look forward from behind the pan-tilt and check that `a` turns it left and `w` turns it up. If left and right are swapped, change `PAN_FLIP` to `false`; if up and down are swapped, change `TILT_FLIP` to `false`, and write the program again. Make the same change later in the real program. If you leave it, the head turns away from the crow.

| What appears | Cause and fix |
| --- | --- |
| `aim …` appears but the servos do not move | Check the AC adapter, the step-down module's 5 V, the way round of the servos' red and brown, and the GND link (bottom − rail ↔ pin 38) |
| The Pico restarts when a servo moves (`Check: …` appears again) | The 5 V is dipping. Add the electrolytic capacitor. Measure with the multimeter that the step-down module's output is 5.0 V |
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
6. Join the tubes in this order: bottle → pump → valve → nozzle. The inlet tube goes down to the bottom of the bottle. Fix the nozzle to the tilt servo's bracket with a cable tie. Keep the valve near the pump (on the pan-tilt its weight makes the head shake)

![Video: wiring the water, up to water coming out](videos/en/pump-wiring.mp4)

- If the 1N4007 diode is the wrong way round, it shorts the adapter. If the pump does not run and the diode gets hot, unplug at once and turn the diode round
- Which side of the pump is the inlet is shown by an arrow or IN/OUT on its body. Connect the valve so that the water flows the way the arrow on its body points (the wrong way round, it leaks even when closed)
- If there is a tap on the balcony, you can connect a hose from the tap to the valve instead of the pump and bottle (the same layout as a farm with a water supply). Tap pressure pushes silicone tube off, so use pressure hose (about 8 mm inside, 13 mm outside) from the tap to the valve and tighten each joint with a hose clamp. Turn the tap off when not in use

Put a bucket or a bowl in front of the nozzle and check that water comes out. You do not need to write the program again.

1. Plug the AC adapter into the wall and connect USB to the PC
2. Open Serial Monitor
3. Send `f`

```text
Check: a d left/right, w s up/down (capitals = 5 degrees), f water
aim pan 90 tilt 90              ← sent f (water for 0.3 seconds)
```

If the pump runs, the valve opens with a click, and water comes out of the nozzle for 0.3 seconds, it worked. At first, send `f` a few times until the water has climbed up the tube.

| What appears | Cause and fix |
| --- | --- |
| The pump does not run when you send `f` | The 1N4007 diode is the wrong way round. Check the pump MOSFET module's signal (pin 29) and GND (pin 28). The tube does not reach the water in the bottle |
| The pump runs but no water comes out | If the valve does not click, check the valve MOSFET module's signal (pin 31), GND and VIN wires. If it clicks, the pump's inlet and outlet are swapped round, or the valve's arrow points the wrong way |
| Water keeps trickling after it stops | The valve's arrow points the wrong way |

## Making the AI camera

The camera is the **Grove Vision AI V2**, which has a chip for AI. **Put it in a small waterproof box with a clear lid, fitted to the pan-tilt head right above the nozzle**. The AI camera finds "crow boxes" and "person boxes" and sends them to the Pico over I2C. The Pico moves the head until the crow is at "the place where the water hits" in the picture, and then sprays. It does not spray while a person is in view.

Because the camera moves with the nozzle, you get these benefits:

- You line up the aim only once, with one printed crow photo ("Measuring where the water hits")
- The camera always sees where the water goes. If a person is where it would spray, they show up in the picture, so it can stop
- By turning the head, one camera can watch a wide area. While guarding, it looks around by turning the head left, middle and right

On the other hand, while the head is turned one way, it cannot see anywhere else. For the product, you decide whether to add a fixed camera that watches the whole area ("Turning it into a product").

### What to buy

| Bought | Item | How many | Who | Where to buy | Notes |
| --- | --- | --- | --- | --- | --- |
| [buy:grove-ai] | Grove Vision AI V2 kit (**Vision AI Kit C3**) | 1 | [role:sw] | [AliExpress](https://www.aliexpress.com/item/1005007053329872.html) | Seeed's official store. Pick **Vision AI Kit C3** as the color. It has the AI camera board, the camera (OV5647-62 FOV) and the ribbon cable, so no camera needs to be bought separately (a XIAO ESP32C3 comes too, but is not used). 5,105 yen (December 2026) |
| [buy:usbc] | USB-C cable (one that carries data) | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=USB-C+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB+%E3%83%87%E3%83%BC%E3%82%BF%E8%BB%A2%E9%80%81) · [AliExpress](https://www.aliexpress.com/w/wholesale-usb-c-data-cable.html) | Only for connecting to the PC (sending the model, measuring distance). On guard, the power comes from the 5 V inside the box, so no charger is needed |
| [buy:jumper-mm4] | Male–male jumper wires | 4 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | Cut them in half and fit them to the two ends of the 4-core cable (the AI camera's socket on the back is female, so both ends are male) |
| [buy:headcase-ip65] | Small waterproof box with a clear lid (**IP65**, about 6.3×5.8×3.5 cm) | 1 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+%E9%80%8F%E6%98%8E+63x58x35) · [AliExpress](https://www.aliexpress.com/w/wholesale-clear-cover-waterproof-box-63x58x35.html) | Holds the AI board and camera, fitted to the pan-tilt head. The camera looks through the clear lid, so no lens hole is needed. About 500–1,000 yen |

### Getting the AI camera ready

[role:sw]

The kit has 4 things in it.

| In the kit | What it is | Used? |
| --- | --- | --- |
| Blue board (Grove Vision AI V2) | The AI camera itself. It finds crows and people in the camera's pictures. On its back are black female XIAO sockets | Yes |
| Small green board (OV5647-62) | The camera. The side with the lens faces forward | Yes |
| Ribbon cable (blue at both ends) | Joins the camera to the blue board | Yes |
| Small board in a round case (XIAO ESP32C3) | A small microcontroller with Wi-Fi. It plugs into the socket on the blue board's back to receive what was found | No. The Pico receives the results, and the wires to the Pico go into the socket on the back |

![Video: connecting the camera to the AI camera board with the ribbon cable](videos/en/camera-ribbon.mp4)

1. Connect the camera with the ribbon cable (with the USB-C unplugged). On the AI camera board's socket (the end opposite the USB-C), lift the black latch, push the ribbon all the way in with its blue side up, and close the latch. On the camera board's socket (on the edge of its back), pull the black bar out 1–2 mm by both ends, push the ribbon all the way in with its blue side facing away from the board, and push the bar back. On both, the metal lines face the board. The blue part stiffens the end of the ribbon, so do not peel it off. If a light tug does not pull it out, it is in
2. The black XIAO sockets on the back of the board (female, 2 rows of 7) are already fitted, so no soldering is needed. Use the printing on the board to find **D4 (SDA), D5 (SCL), GND and 5V** (5V is at the end of a row, next to GND)
3. On Ubuntu, make the AI camera usable without sudo (once only). A line for the AI camera has been added to the udev rule from Step 3 of Chapter 3, so install it again

```bash
cd ~/apps/pico-studio
git pull
sudo cp 70-pico-studio.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules
```

4. Connect the AI camera to the PC with USB-C (if it was connected before Step 3, unplug it and plug it back in) and type `ls /dev/ttyACM*`. If `/dev/ttyACM0` appears, the PC has found the AI camera. With the Pico connected too, it may be `/dev/ttyACM1` (then change `PORT` in the programs below). If nothing appears, check that the cable is not a charge-only one
5. Make the `camera_check.py` below in `~/dev/crow-model` (make the folder with `mkdir -p ~/dev/crow-model`), `cd ~/dev/crow-model`, then type `python3 camera_check.py`. It gets one picture even with no model in the camera

```python
# camera_check.py  ― usage: python3 camera_check.py (checks that the AI camera board and camera work; no model needed)
import base64
import json
import sys
import time

import serial                       # the pyserial installed with apt in Chapter 3

PORT = "/dev/ttyACM0"               # the AI camera's USB. Check with ls /dev/ttyACM*


def ask(s, cmd, kind=0):
    """Send an AT command and return the data of its reply. kind 0 is the reply to the command, 1 is the captured result"""
    s.reset_input_buffer()
    s.write((cmd + "\r\n").encode())
    name = cmd[3:].split("=")[0]
    end = time.time() + 5
    while time.time() < end:
        try:
            msg = json.loads(s.readline())
        except ValueError:                               # a line that is not a reply, or was cut off
            continue
        if msg.get("name") == name and msg.get("type") == kind:
            if msg.get("code") != 0:
                sys.exit(f"{cmd} failed: {msg}")
            return msg["data"]
    sys.exit(f"No reply to {cmd}")


with serial.Serial(PORT, 921600, timeout=1) as s:
    s.write(b"AT+BREAK\r\n")                             # stop guarding if it is running
    time.sleep(0.3)
    version = ask(s, "AT+VER?")
    print(f"AI camera: {ask(s, 'AT+NAME?')} (software {version['software']})")
    photo = ask(s, "AT+SAMPLE=1", kind=1)                # have it take one picture
    with open("camera.jpg", "wb") as f:
        f.write(base64.b64decode(photo["image"]))
    w, h = photo["resolution"]
    print(f"Saved the picture to camera.jpg ({w}×{h})")
```

If these 2 lines appear, it worked. Open the picture with `xdg-open camera.jpg` and check that what is in front of the camera is in it. The software version may differ depending on when you bought it.

```text
AI camera: Grove Vision AI V2 (software 2025.01.02)
Saved the picture to camera.jpg (240×240)
```

| File made | When and what |
| --- | --- |
| `camera.jpg` | Overwritten each time you run `camera_check.py`. The picture the AI camera took (240×240 dots) |

| What appears | Cause and fix |
| --- | --- |
| `Permission denied: '/dev/ttyACM0'` | The udev rule is not installed. Do Step 3 and plug the USB-C in again |
| `No such file or directory: '/dev/ttyACM0'` | The port name is different. Write the name shown in Step 4 into `PORT` |
| `No module named 'serial'` | pyserial is not installed. `sudo apt install python3-serial` (Step 3 of Chapter 3) |
| `No reply to AT+VER?` | Another program (such as `view.py`, made later) is reading the same port. Stop it, then run this again. If it still appears, plug the USB-C in again |
| `AT+SAMPLE=1 failed` or `No reply to AT+SAMPLE=1` | The camera cannot take pictures. The ribbon cable is loose or upside down. Unplug the USB-C and redo Step 1 |

Do not use the Grove 4-wire socket. Its SDA and SCL work at 5 V, and connecting them to Pico pins can damage the Pico. The SDA and SCL on the XIAO holes are 3.3 V.

SenseCraft AI in Chrome ([its page](https://sensecraft.seeed.cc/ai/device/local/36)) can also load ready-made models and show the pictures, but this book does it in the terminal. Trying other models then takes the same commands.

### Getting crow photos ready

[role:sw]

You make a model that finds only crows by training it yourself. For the training photos, use photos with boxes round crows and people that are published on [Roboflow Universe](https://universe.roboflow.com/search?q=crow). Collect and box photos yourself only when the published ones are not enough ("Adding photos it missed").

| Dataset | Photos | Class names | What is in them |
| --- | --- | --- | --- |
| [crow-d1qz0](https://universe.roboflow.com/crowshooter/crow-d1qz0) (CrowShooter) | 1,630 | `crow` | Crows in trees and on the ground |
| [crow-3punp](https://universe.roboflow.com/crow-zcym5/crow-3punp) | 1,556 | `0`, `crow` | Crows lined up on wires. The `0` boxes are crows too |
| [crow-a8zp8](https://universe.roboflow.com/crow-mcm8j/crow-a8zp8) | 1,000 | `crow` | Crows. There are 39 photos with no box, but they have crows in them, so they are not used |
| [crow-detection-xxwmt](https://universe.roboflow.com/crows/crow-detection-xxwmt) | 1,000 | `Dakheel - v1 …` | Mostly crows with grey necks. An odd name, but the boxes are crows |
| [Human Or Not Human](https://universe.roboflow.com/dataset-cbmvw/human-or-not-human-opsok) | 2,042 | `Human` | People on streets and in shops, seen by security cameras |
| [People](https://universe.roboflow.com/school-moslk/people-jinpn) | 9,245 | `Non-Violence`, `Violence` | People in rooms and corridors, seen by ceiling cameras. Made for spotting violence, but the boxes are one person each. Frames of 5 videos, so only 500 are used |

The photo counts are for v1 in December 2026, and include the training photos multiplied by flipping and rotating. All six are **CC BY 4.0**. If you show the makers' names and links, you can use them in a product too. People are learnt so that it does not spray when someone is there. Some datasets of people (People Detection and others) have photos mixed in that are for non-commercial use only, so check the licence when you add one. When there are too few photos of small, distant crows or of birds that are not crows (pigeons, sparrows), add [Crow counter v2](https://universe.roboflow.com/workspace-zuexi/crow-counter-v2) or [Crow Detection](https://universe.roboflow.com/codingfdefense/crow-detection-fn08n) (codingFdefense) too.

1. Make a [Roboflow](https://app.roboflow.com/) account (free)
2. Open a link in the table, choose the newest version on the **Dataset** tab and press **Download Dataset**
3. Choose **YOLOv8** as the format, choose **Download zip to computer** and press **Continue**. A zip with a name like `Crow.v1i.yolov8.zip` arrives in your downloads folder. YOLOv8 is the name of the way the boxes are written, and you choose it when training with YOLOX too
4. Move the six zips to `~/dev/crow-model/datasets` (make the folder). They can stay as zips or be unpacked folders

Draw the boxes on a photo to see how they are put on. Make the `boxes.py` below in `~/dev/crow-model` and type `python3 boxes.py datasets/Crow.v1i.yolov8.zip`. It picks one photo in the zip and makes `boxes.jpg` with the boxes and class names drawn on it (overwritten each time). For a folder the zip was unpacked into, write the folder instead of the zip (put it in `"` if its name has spaces). With just the path of one photo in the folder, it draws that photo (`python3 boxes.py datasets/Crow.v1i.yolov8/train/images/Image_1283_jpg.rf.778777beea190754aa7087030aa12b63.jpg`).

```python
# boxes.py  ― usage: python3 boxes.py datasets/Crow.v1i.yolov8.zip (an unpacked folder, or the path of one photo in it, is fine too; add a photo name after it for that photo)
import ast
import io
import random
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

COLORS = ["red", "lime", "cyan", "yellow", "magenta", "orange"]   # box colour for each class number


def names_in(text):
    """Read names in data.yaml (same as make_data.py)"""
    lines = re.split(r"^names:", text, flags=re.M)[1].splitlines()
    if lines[0].strip():
        return ast.literal_eval(lines[0].strip())
    names = []
    for line in lines[1:]:
        if not line.startswith((" ", "-")):
            break
        names.append(line.split(":", 1)[-1].strip(" -'\""))
    return names


src = Path(sys.argv[1]).resolve()
if src.suffix.lower() in (".jpg", ".jpeg", ".png"):  # one photo: boxes in ../labels with the same name, names in data.yaml above
    root = next(p for p in src.parents if (p / "data.yaml").exists())
    files = ["data.yaml", str(src.relative_to(root)),
             str((src.parent.parent / "labels" / f"{src.stem}.txt").relative_to(root))]
    read = lambda n: (root / n).read_bytes()
elif src.is_dir():                                  # a folder the zip was unpacked into
    files = [str(p.relative_to(src)) for p in src.rglob("*") if p.is_file()]
    read = lambda n: (src / n).read_bytes()
else:                                               # the zip as it is
    z = zipfile.ZipFile(src)
    files = z.namelist()
    read = z.read
names = names_in(read(next(n for n in files if n.endswith("data.yaml"))).decode())
labels = [n for n in files if Path(n).parent.name == "labels" and n.endswith(".txt")
          and (len(sys.argv) < 3 or Path(n).stem.startswith(Path(sys.argv[2]).stem))]
if not labels:
    sys.exit("No photo with that name (see the names in images)")
label = Path(random.choice(labels))                 # with no name, a different photo each time
photo = next(n for n in files if Path(n).parent == label.parent.parent / "images" and Path(n).stem == label.stem)

im = Image.open(io.BytesIO(read(photo))).convert("RGB")
W, H = im.size
draw = ImageDraw.Draw(im)
rows = [line.split() for line in read(str(label)).decode().splitlines() if line.strip()]
print(f"{photo} ({W}×{H})")
for c, *v in rows:
    c, v = int(c), [float(a) for a in v]
    if len(v) > 4:                                  # a polygon box becomes the rectangle around it
        x, y = v[0::2], v[1::2]
        v = [(min(x) + max(x)) / 2, (min(y) + max(y)) / 2, max(x) - min(x), max(y) - min(y)]
    x, y, w, h = v                                  # centre, width and height (as parts of the photo's width and height)
    box = [round((x - w / 2) * W), round((y - h / 2) * H), round((x + w / 2) * W), round((y + h / 2) * H)]
    draw.rectangle(box, outline=COLORS[c % len(COLORS)], width=3)
    draw.text((box[0] + 4, box[1] + 2), names[c], fill=COLORS[c % len(COLORS)])
    print(f"  {c} {names[c]}  top left ({box[0]}, {box[1]})  bottom right ({box[2]}, {box[3]})")
im.save("boxes.jpg")
print(f"Drew on boxes.jpg ({len(rows)} boxes)")
```

If it works, it shows the photo's name and size (width × height in dots), then one line for each box. A box line shows, from the left, the class number and name, then the top left and bottom right points of the box (in dots).

```text
train/images/Image_1283_jpg.rf.778777beea190754aa7087030aa12b63.jpg (640×640)
  0 crow  top left (196, 194)  bottom right (410, 415)
Drew on boxes.jpg (1 boxes)
```

Open it with `xdg-open boxes.jpg` and see whether the boxes fit around the crows and people. Each run shows a different photo, so look 5 to 10 times for each zip. To see the same photo again, add the name in the first line (`python3 boxes.py datasets/Crow.v1i.yolov8.zip Image_1283_jpg.rf.778777beea190754aa7087030aa12b63`). With only the start of a name, it picks from the photos that start with it.

| What you see | Cause and fix |
| --- | --- |
| The name is not `crow` (`0`, `Dakheel - v1 2023-06-28 8-30am` and so on) | The name its maker gave. If the boxes are crows, add it to `RENAME` in `make_data.py` below (if not, those boxes are dropped; the three in the table are already there) |
| Boxes on things that are not crows, or crows with no box | Wrong boxes. If there are many, do not use that dataset |
| `No module named 'PIL'` | The tool that reads photos is missing. Install it with `sudo apt install python3-pil` |
| `can't open file '…/boxes.py'` | You typed it in a folder without `boxes.py`. Type `cd ~/dev/crow-model` first |

### Training and putting it in the AI camera

[role:sw]

Training uses **YOLOX-Nano**, the smallest model of Megvii's **YOLOX**. Its licence is **Apache-2.0**, so you can put it in a product without publishing your programs; you only print the licence text in the user manual. The widely used YOLO from Ultralytics (YOLOv8 and others) is AGPL: putting it in a product means publishing all the programs or buying a paid licence.

YOLOX is not in Seeed's steps, so when converting it, you shape it into what the AI camera firmware reads (an output shaped like YOLOv8's). Training needs an **NVIDIA GPU** (YOLOX's training command only runs on a GPU).

The training tools are installed with exact versions, so they go into an environment separate from the PC's own Python (a virtual environment). First install uv, a tool that can choose the Python version (once only).

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env          # make uv usable in the terminal that is already open
```

If `uv --version` shows `uv` and a version number, it worked.

1. Make a Python 3.12 environment and install the training tools

```bash
cd ~/dev/crow-model
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install torch==2.11.0 torchvision --index-url https://download.pytorch.org/whl/cu128
git clone https://github.com/Megvii-BaseDetection/YOLOX.git
uv pip install --no-deps --no-build-isolation -e ./YOLOX
uv pip install loguru thop ninja tabulate pycocotools tensorboard "onnx2tf[tensorflow]==2.6.9" ethos-u-vela pyserial==3.5 xmodem==0.4.7
python3 -c "import torch; print(torch.cuda.is_available())"
```

If the last line shows `True`, the GPU can be used. The downloads come to several GB, and `.venv` grows to about 9 GB. `pyserial` and `xmodem` are for writing the model to the AI camera and looking at its pictures (Steps 9 and 10).

| What appears | Cause and fix |
| --- | --- |
| `False` | The GPU cannot be used. See whether `nvidia-smi` shows the GPU's name. If not, install the NVIDIA driver |
| `No solution found` with `Python>=3.12` | The environment is not 3.12. Delete it with `rm -rf .venv` and start again from `uv venv --python 3.12 .venv` |

2. Make the `make_data.py` below in `~/dev/crow-model` and type `python3 make_data.py datasets/*`. It renumbers the class numbers, which differ from dataset to dataset, to `crow` (0) and `person` (1), and puts the photos and boxes in `data` in the form YOLOX reads

```python
# make_data.py  ― usage: python3 make_data.py datasets/* (zips or unpacked folders)
import ast
import io
import json
import random
import re
import shutil
import sys
import zipfile
from pathlib import Path

from PIL import Image               # reads the photo size (comes with torchvision)

CROW, PERSON = 0, 1                 # class numbers for training. Boxes from every dataset are renumbered to these
CLASSES = {                         # class name → training class (used for every dataset)
    "crow": CROW, "crows": CROW,
    "person": PERSON, "persons": PERSON, "people": PERSON, "human": PERSON,
    "pedestrian": PERSON, "pedestrians": PERSON,
}
RENAME = {                          # extra names for one dataset (project in data.yaml → {name: class})
    "crow-3punp": {"0": CROW},                                  # the "0" boxes were crows too
    "crow-detection-xxwmt": {"dakheel - v1 2023-06-28 8-30am": CROW},  # an odd name, but the boxes are crows
    "people-jinpn": {"non-violence": PERSON, "violence": PERSON},   # made for spotting violence, but the boxes are one person each
}
MAX = 2000                          # photos to use from one dataset (more makes training longer)
FEWER = {"people-jinpn": 500}       # datasets to use fewer of than MAX (frames of 5 videos, so few scenes)
OUT = Path("data")


class Folder:
    """Read an unpacked folder the same way as a zip"""

    def __init__(self, path):
        self.path = path

    def namelist(self):
        return [p.relative_to(self.path).as_posix() for p in self.path.rglob("*") if p.is_file()]

    def read(self, name):
        return (self.path / name).read_bytes()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


def names_in(text):
    """Read names in data.yaml (either ['crow', 'pigeon'] or lines of 0: crow)"""
    lines = re.split(r"^names:", text, flags=re.M)[1].splitlines()
    if lines[0].strip():
        return ast.literal_eval(lines[0].strip())
    names = []
    for line in lines[1:]:
        if not line.startswith((" ", "-")):
            break
        names.append(line.split(":", 1)[-1].strip(" -'\""))
    return names


shutil.rmtree(OUT, ignore_errors=True)
(OUT / "annotations").mkdir(parents=True)
coco = {split: {"images": [], "annotations": [],
                "categories": [{"id": CROW + 1, "name": "crow"}, {"id": PERSON + 1, "name": "person"}]}
        for split in ("train", "val")}
credits = []
for k, path in enumerate(map(Path, sys.argv[1:])):
    with Folder(path) if path.is_dir() else zipfile.ZipFile(path) as z:
        files = z.namelist()
        meta = next((n for n in files if n.endswith("data.yaml")), None)
        project = path.name
        if meta:                                        # a Roboflow dataset
            text = z.read(meta).decode()
            names = names_in(text)
            found = {key: re.search(rf"{key}:\s*(.+)", text) for key in ("project", "url", "license")}
            project = found["project"][1].strip() if found["project"] else project
            credits.append(f"{project}: " + "  ".join(found[key][1].strip() if found[key] else "?"
                                                     for key in ("url", "license")))
        else:                                           # a Label Studio zip (your own photos)
            names = z.read(next(n for n in files if n.endswith("classes.txt"))).decode().splitlines()
        rename = {**CLASSES, **RENAME.get(project, {})}
        table = [rename.get(n.strip().lower()) for n in names]   # dataset number → training number (None if unknown)
        photos = {(Path(n).parent.parent, Path(n).stem): n for n in files
                  if Path(n).parent.name == "images" and Path(n).suffix.lower() in (".jpg", ".jpeg", ".png")}
        labels = sorted(n for n in files if Path(n).parent.name == "labels" and n.endswith(".txt"))
        random.Random(0).shuffle(labels)
        used, boxes, empty = 0, [0, 0], 0
        for n in labels:
            if used == FEWER.get(project, MAX):
                break
            p = Path(n)
            photo = photos.get((p.parent.parent, p.stem))
            if photo is None:
                continue
            lines = [line.split() for line in z.read(n).decode().splitlines() if len(line.split()) >= 5]
            if meta and not lines:                      # skip photos with no box at all in published datasets (boxes get missed)
                empty += 1
                continue
            rows = []
            for v in lines:
                c = table[int(v[0])]
                if c is None:                           # drop boxes of unused classes (pigeons, cars…)
                    continue
                v = [float(a) for a in v[1:]]
                if len(v) > 4:                          # turn a polygon into the box round it
                    x, y = v[0::2], v[1::2]
                    v = [(min(x) + max(x)) / 2, (min(y) + max(y)) / 2, max(x) - min(x), max(y) - min(y)]
                rows.append((c, *v))
                boxes[c] += 1
            split = "val" if p.parent.parent.name in ("valid", "test") else "train"
            data = z.read(photo)
            w, h = Image.open(io.BytesIO(data)).size
            name = f"{k}-{used}{Path(photo).suffix.lower()}"   # dataset number-photo number
            (OUT / f"{split}2017").mkdir(exist_ok=True)
            (OUT / f"{split}2017" / name).write_bytes(data)
            images, anns = coco[split]["images"], coco[split]["annotations"]
            images.append({"id": len(images) + 1, "file_name": name, "width": w, "height": h, "source": project})
            for c, x, y, bw, bh in rows:                # box: from centre and size (0–1) to top left and size (dots)
                anns.append({"id": len(anns) + 1, "image_id": len(images), "category_id": c + 1,
                             "bbox": [(x - bw / 2) * w, (y - bh / 2) * h, bw * w, bh * h],
                             "area": bw * w * bh * h, "iscrowd": 0})
            used += 1
    print(f"{project}: {used} photos ({boxes[0]} crow boxes, {boxes[1]} person boxes)" + (f", {empty} photos with no box not used" if empty else ""))
    print("    renumbered: " + ", ".join(f"{i} '{n}' → {['crow', 'person'][c] if c is not None else 'dropped'}"
                                   for i, (n, c) in enumerate(zip(names, table))))

for split in coco:
    (OUT / "annotations" / f"{split}.json").write_text(json.dumps(coco[split]))
(OUT / "credits.txt").write_text("\n".join(credits) + "\n")
print(f"Made data ({len(coco['train']['images'])} for training, {len(coco['val']['images'])} for checking)")
```

If it works, it shows the photos and boxes used from each dataset, and how the class numbers were renumbered.

```text
crow-d1qz0: 1630 photos (2320 crow boxes, 0 person boxes)
    renumbered: 0 'crow' → crow
crow-detection-xxwmt: 1000 photos (1570 crow boxes, 0 person boxes)
    renumbered: 0 'Dakheel - v1 2023-06-28 8-30am' → crow
crow-3punp: 1556 photos (2226 crow boxes, 0 person boxes)
    renumbered: 0 '0' → crow, 1 'crow' → crow
crow-a8zp8: 961 photos (1395 crow boxes, 0 person boxes), 39 photos with no box not used
    renumbered: 0 'crow' → crow
human-or-not-human-opsok: 2000 photos (0 crow boxes, 3973 person boxes)
    renumbered: 0 'Human' → person
people-jinpn: 500 photos (0 crow boxes, 2496 person boxes)
    renumbered: 0 'Non-Violence' → person, 1 'Violence' → person
Made data (5975 for training, 1672 for checking)
```

A `renumbered` line shows which training class each class number and name of the dataset became. If a crow dataset shows `→ dropped`, look at that class with `boxes.py`, and if it is crows, add it to `RENAME`. The key of `RENAME` is the name at the start of the line (`project` in `data.yaml`). From a dataset with more than 2,000 photos, only the 2,000 of `MAX` are used (for those in `FEWER`, that number). Photos with no box at all in published datasets are not used (the 39 in crow-a8zp8 had crows but no boxes). Photos you boxed yourself (Label Studio) are used even with no box.

| File made | When, and what it is |
| --- | --- |
| `data/train2017` | Photos used for training (2017 is the fixed name YOLOX reads) |
| `data/val2017` | Photos for checking after training (Roboflow's valid and test) |
| `data/annotations/train.json`, `val.json` | The boxes in each photo (x and y of the top left, width, height, in dots) and the class names |
| `data/credits.txt` | Links and licences of the datasets used. For a product, put this in the user manual |

3. Look for missing boxes. Some of the published photos have people in them with no box (people caught in crow photos, or people photos where only some of the people have boxes). Learning from them as they are teaches it that those people are not people, so find them with a model already trained on COCO (`yolox_nano.pth`, which knows people) and take them out of training. Make the `check_labels.py` below in `~/dev/crow-model` and type this

```bash
curl -LO https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_nano.pth
python3 check_labels.py
```

```python
# check_labels.py  ― usage: python3 check_labels.py (after make_data.py; takes photos with an unboxed person out of training)
import json
from pathlib import Path

import cv2
import numpy as np
import torch
from yolox.data.data_augment import ValTransform
from yolox.exp import get_exp
from yolox.utils import postprocess

SCORE = 0.7                         # how sure the COCO model is that it is a person; above this with no box, the photo goes
SIZE = 416                          # the photo size yolox_nano.pth learnt on
D = Path("data")

model = get_exp(None, "yolox-nano").get_model().eval()   # the model learnt on COCO's 80 kinds (0 is person)
model.load_state_dict(torch.load("yolox_nano.pth", map_location="cpu")["model"])
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
prep = ValTransform(legacy=False)


def iou(a, b):                      # overlap of two boxes given by top-left and bottom-right points
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    inter = max(w, 0) * max(h, 0)
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter + 1e-9)


skipped = []
for split, folder in (("train", "train2017"), ("val", "val2017")):
    path = D / "annotations" / f"{split}.json"
    data = json.loads(path.read_text())
    boxes = {i["id"]: [] for i in data["images"]}
    for a in data["annotations"]:
        x, y, w, h = a["bbox"]
        boxes[a["image_id"]].append((x, y, x + w, y + h))
    bad = set()
    for start in range(0, len(data["images"]), 32):            # look at 32 photos at a time
        batch = data["images"][start:start + 32]
        photos = [cv2.imread(str(D / folder / i["file_name"])) for i in batch]
        x = torch.from_numpy(np.stack([prep(p, None, (SIZE, SIZE))[0] for p in photos])).float().to(device)
        with torch.no_grad():
            found = postprocess(model(x), 80, SCORE, 0.45)
        for image, photo, f in zip(batch, photos, found):
            if f is None:
                continue
            r = min(SIZE / photo.shape[0], SIZE / photo.shape[1])  # how much it was shrunk to 416
            for v in f.cpu().numpy():
                person = [t / r for t in v[:4]]
                if int(v[6]) == 0 and all(iou(person, b) < 0.3 for b in boxes[image["id"]]):
                    bad.add(image["id"])
                    skipped.append(f"{image['file_name']}\t{image.get('source', '?')}\t{v[4] * v[5]:.2f}")
                    break
    data["images"] = [i for i in data["images"] if i["id"] not in bad]
    data["annotations"] = [a for a in data["annotations"] if a["image_id"] not in bad]
    path.write_text(json.dumps(data))
    print(f"{split}: took out {len(bad)} photos with an unboxed person ({len(data['images'])} left)")

(D / "skipped.txt").write_text("\n".join(skipped) + "\n")
count = {}
for line in skipped:
    count[line.split("\t")[1]] = count.get(line.split("\t")[1], 0) + 1
for name, n in count.items():
    print(f"    {name}: {n}")
```

If it works, it shows how many photos it took out, for each dataset (about 30 seconds on an RTX 5060).

```text
train: took out 41 photos with an unboxed person (5934 left)
val: took out 27 photos with an unboxed person (1645 left)
    crow-d1qz0: 9
    crow-detection-xxwmt: 5
    crow-a8zp8: 4
    human-or-not-human-opsok: 49
    people-jinpn: 1
```

There are many from `human-or-not-human-opsok` because some of its photos have boxes on only some of the people. The names of the photos taken out are in `data/skipped.txt`, so open a few, like `xdg-open data/train2017/0-1285.jpg`, and see whether there is a person with no box. People in costumes or pictures go too, but there are few of them, so it does not matter. When you run `make_data.py` again, run this again too (`data` is made afresh).

| File made | When and what |
| --- | --- |
| `yolox_nano.pth` | After `curl`. A model Megvii trained on COCO (photos of 80 kinds of thing). Training in step 5 starts from it too |
| `data/skipped.txt` | The name, dataset and person score of each photo taken out (one per line) |

| What you see | Cause and fix |
| --- | --- |
| `No module named 'yolox'` | You are not in the environment with the training tools. Type `source .venv/bin/activate` first |
| `No such file or directory: 'yolox_nano.pth'` | You did not type `curl`, or typed it in another folder. `cd ~/dev/crow-model` and start from `curl` |

4. Make the `crow_exp.py` below (the training settings) in `~/dev/crow-model`

```python
# crow_exp.py  ― YOLOX training settings (the smallest YOLOX-Nano, learning on 192×192 photos)
import torch.nn as nn
from yolox.exp import Exp as BaseExp


class Exp(BaseExp):
    def __init__(self):
        super().__init__()
        self.num_classes = 2                        # 0: crow, 1: person
        self.depth, self.width = 0.33, 0.25         # the size of YOLOX-Nano
        self.input_size = self.test_size = (192, 192)  # the picture size the AI camera looks at
        self.multiscale_range = 2                   # during training, also learn at sizes 128–256
        self.mosaic_prob, self.mosaic_scale = 0.5, (0.5, 1.5)
        self.enable_mixup = False
        self.act = "relu"                           # ReLU, which holds up when turned into int8
        self.data_dir = "data"
        self.train_ann, self.val_ann = "train.json", "val.json"
        self.max_epoch = 100                        # times to go through all the photos
        self.exp_name = "crow"                      # training results go in YOLOX_outputs/crow

    def get_model(self):
        from yolox.models import YOLOX, YOLOPAFPN, YOLOXHead
        if "model" not in self.__dict__:
            ch = [256, 512, 1024]
            backbone = YOLOPAFPN(self.depth, self.width, in_channels=ch, act=self.act, depthwise=True)
            head = YOLOXHead(self.num_classes, self.width, in_channels=ch, act=self.act, depthwise=True)
            self.model = YOLOX(backbone, head)
            for m in self.model.modules():
                if isinstance(m, nn.BatchNorm2d):
                    m.eps, m.momentum = 1e-3, 0.03
            self.model.head.initialize_biases(1e-2)
        return self.model
```

The 192 in `input_size` is the size of the picture the AI camera looks at (192×192).

5. Train

```bash
python3 -m yolox.tools.train -f crow_exp.py -d 1 -b 32 --fp16 -c yolox_nano.pth
```

It starts from the `yolox_nano.pth` downloaded in step 3 (a model trained on COCO), so it learns quickly. On an RTX 5060 (laptop), 5,900 photos took about 27 minutes. More photos take longer.

Lines like these appear on screen (a part; the numbers are examples).

```text
2026-12-26 06:40:45 | WARNING  | yolox.utils.checkpoint:24 - Shape of head.cls_preds.0.weight in checkpoint is torch.Size([80, 64, 1, 1]), while shape of head.cls_preds.0.weight in model is torch.Size([2, 64, 1, 1]).
2026-12-26 06:54:11 | INFO     | yolox.core.trainer:270 - epoch: 47/100, iter: 30/186, gpu mem: 511Mb, mem: 7.1Gb, iter_time: 0.078s, data_time: 0.001s, total_loss: 3.5, iou_loss: 1.9, l1_loss: 0.0, conf_loss: 1.1, cls_loss: 0.5, lr: 2.517e-03, size: 128, ETA: 0:14:56
per class AP:
| class   | AP     | class   | AP     |
|:--------|:-------|:--------|:-------|
| crow    | 66.790 | person  | 26.642 |
2026-12-26 07:07:50 | INFO     | yolox.core.trainer:200 - Training of experiment is done and the best AP is 46.72
```

| What appears | Meaning |
| --- | --- |
| The `Shape of head.cls_preds.0.weight …` WARNINGs | The last layer, which told 80 kinds apart, was remade for 2 kinds (crow and person). No problem |
| `epoch: 47/100` | How many times it has gone through all the photos. It ends at 100. `ETA` is the time left |
| `total_loss` | How big the mistakes are. It gets smaller bit by bit |
| The `per class AP` table | Every 10 epochs, the score on the checking photos (0–100, bigger is better) |
| `Training of experiment is done` | Training has finished |

| What appears | Cause and fix |
| --- | --- |
| `CUDA out of memory` | The GPU ran out of memory. Change `-b 32` to `-b 16` |
| `No such file or directory: 'data/annotations/train.json'` | You typed it outside `~/dev/crow-model`. Run `cd ~/dev/crow-model` first |

| File made | When, and what it is |
| --- | --- |
| `YOLOX_outputs/crow/best_ckpt.pth` | The model from the point in training where it scored best on the checking photos |
| `YOLOX_outputs/crow/train_log.txt` | The same record as shown on screen |

6. Make the `export.py` below and type `python3 export.py`. It fits the input to the AI camera's photos (RGB in 0–1) and the output to what the AI camera firmware reads (1 × 6 × 756, the same as YOLOv8), and turns the numbers into integers (int8)

```python
# export.py  ― usage: python3 export.py (after training; makes an int8 TFLite that runs on the AI camera)
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
import torch
import torch.nn.functional as F
from yolox.exp import get_exp
from yolox.utils import fuse_model

SIZE = 192                                          # same as input_size in crow_exp.py
CKPT = "YOLOX_outputs/crow/best_ckpt.pth"            # the model that scored best in training

model = get_exp("crow_exp.py").get_model().eval()
model.load_state_dict(torch.load(CKPT, map_location="cpu", weights_only=False)["model"])

# Input: the AI camera feeds RGB in 0–1, but YOLOX learnt on BGR in 0–255.
# Replace the first Focus (splits every other dot into four and stacks them) and its 3×3 convolution
# with one 6×6 convolution that computes the same, multiply the weights by 255 and reorder BGR to RGB
# (the NPU is poor at taking every other dot)
stem = model.backbone.backbone.stem.conv
w = stem.conv.weight.data                           # out × 12 (four × BGR) × 3 × 3
kernel = torch.zeros(w.shape[0], 3, 6, 6)
for g, (dy, dx) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
    for c in range(3):
        kernel[:, 2 - c, dy::2, dx::2] = w[:, g * 3 + c] * 255
stem.conv = torch.nn.Conv2d(3, w.shape[0], 6, 2, 2, bias=False)
stem.conv.weight.data = kernel
model.backbone.backbone.stem = stem
fuse_model(model)


class Camera(torch.nn.Module):
    """Make the output the YOLOv8 shape the AI camera firmware reads (1 × (4 + classes) × 756).
    In int8, numbers joined together share one scale, so boxes and scores are both put in 0–1 before joining"""

    def __init__(self, model):
        super().__init__()
        self.model = model

    def forward(self, x):
        head, outs = self.model.head, []
        for k, f in enumerate(self.model.backbone(x)):    # grids at 1/8, 1/16 and 1/32 of the photo
            stride = head.strides[k]
            f = head.stems[k](f)
            reg_feat = head.reg_convs[k](f)
            obj = head.obj_preds[k](reg_feat).flatten(2).sigmoid()       # how sure something is there
            cls = head.cls_preds[k](head.cls_convs[k](f)).flatten(2).sigmoid()  # how sure it is of each class
            n, s = SIZE // stride, stride / SIZE
            gy, gx = torch.meshgrid(torch.arange(n), torch.arange(n), indexing="ij")
            pos = torch.stack([gx, gy]).reshape(1, 2, -1).float() * s    # grid cell position (0–1)
            p = head.reg_preds[k]                         # split the convolution giving the box x, y, width, height in two
            xy = (F.conv2d(reg_feat, p.weight[:2] * s, p.bias[:2] * s).flatten(2) + pos).clamp(0, 1)
            wh = F.conv2d(reg_feat, p.weight[2:], p.bias[2:] + math.log(s)).flatten(2).clamp(max=0).exp()
            outs.append(torch.cat([xy, wh, obj * cls], 1))  # box centre, width and height, scores (all 0–1)
        return torch.cat(outs, 2)


torch.onnx.export(Camera(model), torch.zeros(1, 3, SIZE, SIZE), "crow.onnx", opset_version=13,
                  input_names=["images"], output_names=["output"], dynamo=False)

# Turn the numbers into integers (int8). 200 checking photos decide the range of each number
photos = sorted(Path("data/val2017").iterdir())[:200]
calib = [cv2.resize(cv2.imread(str(p)), (SIZE, SIZE))[:, :, ::-1] / 255 for p in photos]
np.save("calib.npy", np.array(calib, dtype=np.float32))
subprocess.run(["onnx2tf", "-i", "crow.onnx", "-o", "crow_tflite", "-tb", "tf_converter", "-oiqt",
                "-cind", "images", "calib.npy", "[[[[0,0,0]]]]", "[[[[1,1,1]]]]",
                "-v", "error"], check=True)
print("Made crow_tflite/crow_full_integer_quant.tflite")
```

It takes about a minute. Lines such as a `DeprecationWarning` (a note that an old way of exporting is used) appear along the way; if it ends with `Made crow_tflite/crow_full_integer_quant.tflite`, it worked.

7. Make the `check.py` below and type `python3 check.py`. It counts the crows in the checking photos, read the way the AI camera reads them, and compares with the model before turning it into integers

```python
# check.py  ― usage: python3 check.py (counts crows in the checking photos, read the way the AI camera reads)
import json

import cv2
import numpy as np
import onnxruntime
from ai_edge_litert.interpreter import Interpreter

SIZE = 192
SCORE = 60                          # same as SCORE in the Pico program (only count boxes at or above this)
CROW = 0


def iou(a, b):
    w = min(a[0] + a[2] / 2, b[0] + b[2] / 2) - max(a[0] - a[2] / 2, b[0] - b[2] / 2)
    h = min(a[1] + a[3] / 2, b[1] + b[3] / 2) - max(a[1] - a[3] / 2, b[1] - b[3] / 2)
    inter = max(w, 0) * max(h, 0)
    return inter / (a[2] * a[3] + b[2] * b[3] - inter + 1e-9)


def boxes_of(v):
    """Read like the AI camera firmware (YOLOv8 in SSCMA-Micro): 6 × 756 → (x, y, w, h, score, class)"""
    found = []
    for i in np.flatnonzero(v[4:].max(0) * 100 > SCORE):
        found.append((*v[:4, i] * SIZE, v[4:, i].max() * 100, v[4:, i].argmax()))
    found.sort(key=lambda b: -b[4])
    kept = []
    for b in found:                                 # of boxes of one class overlapping more than 45%, drop the less sure one
        if all(b[5] != k[5] or iou(b, k) <= 0.45 for k in kept):
            kept.append(b)
    return kept


tflite = Interpreter("crow_tflite/crow_full_integer_quant.tflite")
tflite.allocate_tensors()
inp, out = tflite.get_input_details()[0], tflite.get_output_details()[0]
scale, zero = out["quantization"]
onnx = onnxruntime.InferenceSession("crow.onnx")

data = json.load(open("data/annotations/val.json"))
truth = {}
for a in data["annotations"]:
    if a["category_id"] == CROW + 1:
        truth.setdefault(a["image_id"], []).append(a["bbox"])
count = {"Decimal model (crow.onnx)": [0, 0], "AI camera form (int8)": [0, 0]}
crows = 0
for image in data["images"]:
    photo = cv2.resize(cv2.imread("data/val2017/" + image["file_name"]), (SIZE, SIZE))[:, :, ::-1]
    sx, sy = SIZE / image["width"], SIZE / image["height"]
    real = [((x + w / 2) * sx, (y + h / 2) * sy, w * sx, h * sy) for x, y, w, h in truth.get(image["id"], [])]
    crows += len(real)
    tflite.set_tensor(inp["index"], (photo.astype(np.int16) - 128).astype(np.int8)[None])  # same as the firmware
    tflite.invoke()
    results = {
        "Decimal model (crow.onnx)": onnx.run(None, {"images": np.ascontiguousarray(photo.transpose(2, 0, 1)[None]) / np.float32(255)})[0][0],
        "AI camera form (int8)": (tflite.get_tensor(out["index"])[0].astype(np.float32) - zero) * scale,
    }
    for name, v in results.items():
        mine = [b for b in boxes_of(v) if b[5] == CROW]
        count[name][0] += sum(any(iou(b, r) >= 0.5 for b in mine) for r in real)   # crows found
        count[name][1] += sum(all(iou(b, r) < 0.5 for r in real) for b in mine)    # boxes where there is no crow

print(f"{len(data['images'])} checking photos, {crows} crows")
for name, (hit, wrong) in count.items():
    print(f"{name}: found {hit}, wrong {wrong}")
```

If it works, it shows something like this (the numbers are examples).

```text
1645 checking photos, 1687 crows
Decimal model (crow.onnx): found 1386, wrong 84
AI camera form (int8): found 1362, wrong 103
```

| Numbers shown | What to do |
| --- | --- |
| The AI camera form finds 90% or more of what the decimal model finds | Turning it into integers did not break it. Go on |
| The AI camera form finds far fewer than the decimal model | It broke when turned into integers. Check that `crow_exp.py` has `self.act = "relu"`, and train again |

8. Turn it into a form that runs on the AI camera's NPU

```bash
curl -LO https://files.seeedstudio.com/sscma/configs/vela_config.ini
vela --accelerator-config ethos-u55-64 --config vela_config.ini --system-config My_Sys_Cfg \
     --memory-mode My_Mem_Mode_Parent --output-dir vela crow_tflite/crow_full_integer_quant.tflite
```

If these two lines are in what appears, it worked. If `CPU operators` is not 0, it will not run on the AI camera (the firmware's CPU can run only a few kinds of calculation).

```text
CPU operators = 0 (0.0%)
NPU operators = 203 (100.0%)
```

| File made | When, and what it is |
| --- | --- |
| `crow.onnx` | After `export.py`. The decimal model in a form other tools can read (ONNX) |
| `crow_tflite/crow_full_integer_quant.tflite` | After `export.py`. The model made smaller by turning its numbers into integers (int8) |
| `vela/crow_full_integer_quant_vela.tflite` | After `vela`. The form that runs on the AI camera's NPU (Ethos-U55). This is what you send to the AI camera |

9. Write the model to the AI camera. Make the `flash_model.py` below in `~/dev/crow-model`. Connect the AI camera with USB-C and, still in the training environment, type `python3 flash_model.py vela/crow_full_integer_quant_vela.tflite`. When `→ Press the board's reset button once` appears, press the reset button on the AI camera board once only, within 60 seconds. It ends in about a minute and a half

```python
# flash_model.py  ― usage: python3 flash_model.py vela/crow_full_integer_quant_vela.tflite (in the training environment)
# Writes a model to the AI camera, stores its name and classes, and checks it by running it 5 times.
# The order of sending is the same as Himax's xmodem_send.py (MIT): where-to-write notice → model → restart
# https://github.com/HimaxWiseEyePlus/Seeed_Grove_Vision_AI_Module_V2/tree/main/xmodem
import argparse
import base64
import hashlib
import io
import json
import sys
import time
from pathlib import Path

import serial
import xmodem

PORT = "/dev/ttyACM0"               # the AI camera's USB
ADDRESS = 0x400000                  # where the AI camera's software reads the model (address 4194304 in AT+MODEL?)
READY = b"Send data using the xmodem protocol from your terminal"
AGAIN = b"Do you want to end file transmission and reboot system? (y)"


def read_json(s):
    """Read one line as JSON. None for a line that is not a reply, or was cut off"""
    try:
        return json.loads(s.readline())
    except ValueError:
        return None


def at(s, cmd, wait=3.0):
    """Send one AT command and return its reply. Guarding results that arrive meanwhile are dropped"""
    s.timeout = 0.5
    s.reset_input_buffer()
    s.write((cmd + "\r\n").encode())
    name = cmd[3:].split("=")[0]
    end = time.time() + wait
    while time.time() < end:
        msg = read_json(s)
        if msg and msg.get("name") == name and msg.get("type") == 0:
            return msg
    return None


def wait_for(s, text, seconds):
    """Wait until a line with text arrives. False if it does not"""
    s.timeout = 1
    end = time.time() + seconds
    while time.time() < end:
        if text in s.readline():
            return True
    return False


def enter_xmodem(s):
    """Have the board restarted with the reset button, and send "1" right after it wakes, to put it in writing mode"""
    print("→ Press the board's reset button once (only once; pressing twice leaves writing mode)")
    s.timeout = 0.05
    buf, end = b"", time.time() + 60
    while time.time() < end:
        buf = (buf + s.read(256))[-400:]
        if READY in buf:
            return True
        s.write(b"1\r")
    return False


def quiet(s, gap=0.5, longest=5):
    """Read and throw away the board's text until it stops. Starting to send in the middle of it makes xmodem take the text for signals and fail"""
    s.timeout = gap
    end = time.time() + longest
    while s.read(256) and time.time() < end:
        pass


def send(modem, name, data, packet=128):
    """Send with xmodem, showing progress every 10%"""
    total, shown = -(-len(data) // packet), [-1]

    def progress(n, ok, err):
        p = n * 10 // total
        if p != shown[0]:
            shown[0] = p
            print(f"\r  {name}: {p * 10}% (errors {err})", end="", flush=True)
    ok = modem.send(io.BytesIO(data), callback=progress)
    print()
    return ok


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("--name", default="crow (YOLOX-Nano 192)")
    p.add_argument("--classes", nargs="+", default=["crow", "person"])
    a = p.parse_args()
    model = Path(a.model).resolve()
    data = model.read_bytes()
    print(f"Model {model.name} ({len(data) / 1024:.0f} KB), classes {a.classes}")

    try:
        s = serial.Serial(PORT, 921600, timeout=0.5)
    except serial.SerialException as e:
        sys.exit(f"Cannot open {PORT} (check that view.py or anything else does not have it open): {e}")
    at(s, "AT+BREAK")                                          # stop guarding if it is running

    if not enter_xmodem(s):
        sys.exit("Did not enter writing mode within 60 seconds. Run it again and press the reset button")
    print("Entered writing mode")
    time.sleep(1)                                              # from here on, the same order as xmodem_send.py
    s.reset_input_buffer()
    s.write(b"1\r")
    time.sleep(1)
    s.reset_input_buffer()
    s.write(b"n\r")
    quiet(s)                                                   # wait for the text to stop
    s.timeout = 60
    modem = xmodem.XMODEM(getc=lambda n, timeout=1: s.read(n), putc=lambda d, timeout=1: s.write(d), mode="xmodem")
    head = bytes([0xC0, 0x5A, *ADDRESS.to_bytes(4, "little"), *(0).to_bytes(4, "little"), 0x5A, 0xC0]) + b"\xff" * 116
    if not send(modem, f"Where-to-write notice ({ADDRESS:#x})", head):
        sys.exit("Could not send the where-to-write notice. The board is unchanged. Try again")
    if not wait_for(s, AGAIN, 30):
        sys.exit("The next signal did not come from the board")
    time.sleep(1)
    s.reset_input_buffer()
    s.write(b"n\r")
    quiet(s)                                                   # wait for the text to stop
    s.timeout = 60
    if not send(modem, "Model", data):
        sys.exit("Could not send the model. Write it again (the old model may be gone)")
    if not wait_for(s, AGAIN, 60):
        sys.exit("The end-of-writing signal did not come")
    s.write(b"y\r")                                            # done writing. Restart the board
    print("Done writing. Restarting the board")

    time.sleep(3)
    info = {"model_id": model.stem, "version": time.strftime("%Y-%m-%d", time.localtime(model.stat().st_mtime)),
            "model_name": a.name, "model_format": "tfLite", "task": "1", "author": "makini-co", "classes": a.classes,
            "arguments": {"task": "detect", "size": round(len(data) / 1024, 2), "conf": 60, "iou": 45},
            "checksum": hashlib.md5(data).hexdigest()}
    msg = at(s, 'AT+INFO="' + base64.b64encode(json.dumps(info, separators=(",", ":")).encode()).decode() + '"')
    print("Stored the name and classes" if msg and msg["code"] == 0 else f"AT+INFO failed: {msg}")

    s.timeout = 1
    s.reset_input_buffer()
    s.write(b"AT+INVOKE=5,0,1\r\n")                            # run it 5 times (without sending pictures)
    k, end = 0, time.time() + 15
    while k < 5 and time.time() < end:
        msg = read_json(s)
        if not msg or msg.get("name") != "INVOKE":
            continue
        if msg.get("code") != 0:
            print(f"  Cannot run it: {msg}")
            break
        if msg.get("type") == 1:
            k += 1
            d = msg["data"]
            boxes = [f"{a.classes[b[5]] if b[5] < len(a.classes) else b[5]} {b[4]}" for b in d["boxes"]]
            print(f"  run {k}: inference {d['perf'][1]} ms, boxes {boxes or 'none'}")
    s.close()


if __name__ == "__main__":
    main()
```

The way it sends is the same as [xmodem_send.py](https://github.com/HimaxWiseEyePlus/Seeed_Grove_Vision_AI_Module_V2/tree/main/xmodem) (MIT) by Himax, who make the AI camera's chip. Sending `1` just after a reset makes the board wait in writing mode (xmodem), so the program sends a notice of where to write (0x400000, where the AI camera's software reads the model) and then the model. After writing, it stores the model's name and classes with `AT+INFO` and checks the model by running it 5 times.

If 5 lines like the ones below appear after `Done writing` and `Stored the name and classes`, it worked. Inference (the time to examine one picture) is about 35 ms. With no crow or person in front of the camera, the boxes are `none`.

```text
Model crow_full_integer_quant_vela.tflite (919 KB), classes ['crow', 'person']
→ Press the board's reset button once (only once; pressing twice leaves writing mode)
Entered writing mode
  Where-to-write notice (0x400000): 100% (errors 0)
  Model: 100% (errors 0)
Done writing. Restarting the board
Stored the name and classes
  run 1: inference 36 ms, boxes none
  run 2: inference 35 ms, boxes none
  run 3: inference 35 ms, boxes none
  run 4: inference 35 ms, boxes none
  run 5: inference 35 ms, boxes none
```

| What appears | Cause and fix |
| --- | --- |
| `Did not enter writing mode within 60 seconds` | The reset button was not pressed. Run it again and press it after the `→` line appears |
| `Could not send the where-to-write notice` | The reset button was pressed twice, which leaves writing mode. The board is unchanged. Run it again and press once |
| `Could not send the model` | The USB-C came out while sending, or the board restarted. Run it again (the old model may be gone, but writing again brings it back) |
| `Cannot open /dev/ttyACM0` | It is not connected, or the udev rule is not installed (Steps 3 and 4 of "Getting the AI camera ready") |
| `No module named 'xmodem'` | You are not in the training environment (`source .venv/bin/activate`), or `xmodem` was not installed in Step 1 |
| `AT+INFO failed` | The writing is done. Run it again and the name and classes go in too |

10. Look at the pictures and boxes. Make the `view.py` below in `~/dev/crow-model` and, still in the training environment, type `python3 view.py`. The AI camera's picture appears in a window at 3 times the size (720×720), with a box and score round each thing it finds (`crow` in red, `person` in yellow). Print a crow photo or show one on a phone screen to the camera: if a `crow` box appears, it worked. **q** ends it, and **s** saves that picture to `shots/`

```python
# view.py  ― usage: python3 view.py (in the training environment. Shows a window. q ends, s saves that picture to shots/)
#                  python3 view.py --save 20 (no window; saves 20 pictures with boxes drawn to shots/)
# Shows the AI camera's pictures and boxes. Class names are the ones stored by flash_model.py (AT+INFO).
import argparse
import base64
import json
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import serial

PORT = "/dev/ttyACM0"               # the AI camera's USB
COLORS = [(0, 0, 255), (0, 200, 255), (255, 128, 0), (0, 200, 0)]   # crow is red, person is yellow (BGR)
SHOTS = Path("shots")


def read_json(s):
    """Read one line as JSON. None for a line that is not a reply, or was cut off"""
    try:
        return json.loads(s.readline())
    except ValueError:
        return None


def classes(s):
    """The class names stored in the AI camera"""
    s.reset_input_buffer()
    s.write(b"AT+INFO?\r\n")
    end = time.time() + 3
    while time.time() < end:
        msg = read_json(s)
        if msg and msg.get("name") == "INFO?":
            try:
                return json.loads(base64.b64decode(msg["data"]["info"]))["classes"]
            except (KeyError, ValueError, TypeError):
                return []
    return []


def draw(img, boxes, names, scale):
    """Draw boxes [centre x, centre y, width, height, score, class] on the picture enlarged scale times"""
    img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
    for cx, cy, w, h, score, c in boxes:
        x, y = int((cx - w / 2) * scale), int((cy - h / 2) * scale)
        color = COLORS[c % len(COLORS)]
        cv2.rectangle(img, (x, y), (x + int(w * scale), y + int(h * scale)), color, 2)
        label = f"{names[c] if c < len(names) else c} {score}"
        cv2.putText(img, label, (x + 4, max(y - 6, 16)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return img


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--save", type=int, default=0, help="save this many pictures to shots/ without a window")
    p.add_argument("--scale", type=int, default=3, help="how many times to enlarge the picture (240×240, so 3 gives 720)")
    a = p.parse_args()

    s = serial.Serial(PORT, 921600, timeout=1)
    s.write(b"AT+BREAK\r\n")                                  # stop guarding if it is running
    time.sleep(0.3)
    names = classes(s)
    print(f"Classes {names or '(no names)'}")
    s.reset_input_buffer()
    s.write(b"AT+INVOKE=-1,0,0\r\n")                          # keep running, and have it send pictures too
    SHOTS.mkdir(exist_ok=True)
    n, t0 = 0, time.time()
    try:
        while True:
            msg = read_json(s)
            if msg and msg.get("name") == "INVOKE" and msg.get("code") != 0:
                sys.exit(f"Cannot run it (there may be no model): {msg}")
            if not msg or msg.get("name") != "INVOKE" or msg.get("type") != 1 or "image" not in msg["data"]:
                continue
            d = msg["data"]
            jpg = np.frombuffer(base64.b64decode(d["image"]), np.uint8)
            img = cv2.imdecode(jpg, cv2.IMREAD_COLOR)        # turn the JPEG sent as text back into a picture
            if img is None:
                continue
            n += 1
            shown = draw(img, d["boxes"], names, a.scale)
            if a.save:
                path = SHOTS / f"{time.strftime('%Y%m%d-%H%M%S')}-{n:03d}.jpg"
                cv2.imwrite(str(path), shown)
                print(f"picture {n}: inference {d['perf'][1]} ms, boxes {d['boxes']} → {path}")
                if n >= a.save:
                    break
                continue
            cv2.putText(shown, f"{n / (time.time() - t0):.0f} fps  q: end  s: save", (8, shown.shape[0] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.imshow("AI camera", shown)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q") or cv2.getWindowProperty("AI camera", cv2.WND_PROP_VISIBLE) < 1:
                break
            if key == ord("s"):
                path = SHOTS / f"{time.strftime('%Y%m%d-%H%M%S')}.jpg"
                cv2.imwrite(str(path), shown)
                print(f"Saved: {path}")
    except KeyboardInterrupt:
        pass
    finally:
        s.write(b"AT+BREAK\r\n")                              # stop guarding and end
        s.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
```

The terminal shows the line below first, and after that everything is in the window. The `fps` at the bottom left of the window is how many pictures it examines a second (about 10).

```text
Classes ['crow', 'person']
```

When you cannot open a window (when connected over ssh, for example), type `python3 view.py --save 5` to save 5 pictures with boxes drawn to `shots/`.

```text
Classes ['crow', 'person']
picture 1: inference 35 ms, boxes [] → shots/20261230-125102-001.jpg
picture 2: inference 36 ms, boxes [] → shots/20261230-125102-002.jpg
picture 3: inference 36 ms, boxes [] → shots/20261230-125102-003.jpg
picture 4: inference 36 ms, boxes [] → shots/20261230-125102-004.jpg
picture 5: inference 36 ms, boxes [] → shots/20261230-125102-005.jpg
```

The numbers of a box are, from the left, the box's centre x and y, width and height (in the AI camera's 240×240 dots), score and class number (0 is crow, 1 is person). With nothing in front of the camera it is `[]`.

| File made | When and what |
| --- | --- |
| `shots/20261230-124604.jpg` | When you press **s** in the window. The picture with boxes drawn (720×720) |
| `shots/20261230-124604-001.jpg` … | With `--save`. Each picture gets a number |

| What appears | Cause and fix |
| --- | --- |
| `Cannot run it (there may be no model)` | There is no model in the AI camera. Redo Step 9 |
| `Classes (no names)` | A model put in without `flash_model.py` (one from SenseCraft AI, for example). The boxes show class numbers instead of names |
| `QFontDatabase: Cannot find font directory` or `Ignoring XDG_SESSION_TYPE=wayland` | Nothing to worry about. OpenCV draws the window's text, so the window still appears |

The published photos differ from the AI camera's photos in distance, brightness and look. Whether they are enough is measured in the next section, "Checking distance and darkness".

### Checking distance and darkness

[role:sw]

Before fitting it to the pan-tilt, measure how many metres away it can find a crow, using only the AI camera and the PC. You can do this even if the pan-tilt is not ready yet. This is where you find out whether this camera is good enough.

The picture the AI camera uses for recognising is small, 192×192 dots, so a distant crow appears very small (the figure below is drawn from a calculation).

![The farther the crow, the smaller it is in the picture](images/en/crow-size.svg)

1. Print a crow photo so that it is about **55 cm** from the tip of the beak to the tip of the tail (join two A3 sheets). Stick it on cardboard and cut out the crow shape. You use this board again in "Measuring where the water hits"
2. Take the AI camera and the PC to an open place (a car park, for example) and fix the AI camera on a stand. Put the board sideways **3 m** from the camera
3. Make the `ai_range.py` below in `~/dev/crow-model`. If `view.py` is running, stop it (**q**), then type `python3 ai_range.py 3m` (in or out of the training environment)
4. Move the board to 5 m, 7 m and 10 m and measure the same way (`python3 ai_range.py 5m` …)
5. Measure 5 m and 10 m around sunrise or sunset too (`python3 ai_range.py 5m-dawn` …). Crows come from early in the morning

```python
# ai_range.py  ― usage: python3 ai_range.py 10m (the last word goes into the printed line and the photo's name)
import base64
import json
import sys
import time

import serial                       # pyserial, installed with apt in Chapter 3

PORT = "/dev/ttyACM0"               # the AI camera's USB. Check with ls /dev/ttyACM* /dev/ttyUSB*
SHOTS = 20                          # how many pictures to check
SCORE = 60                          # same as SCORE in the Pico program (only boxes at or above this count)
CROW = 0                            # class number (0: crow in data.yaml)

name = sys.argv[1]
done, found = 0, []                 # pictures checked, and (score, width, height) of each crow found
with serial.Serial(PORT, 921600, timeout=5) as s:
    s.write(b"AT+BREAK\r\n")        # stop recognising, if it is
    time.sleep(0.5)
    s.reset_input_buffer()
    while done < SHOTS:
        s.write(b"AT+INVOKE=1,0,0\r\n")                 # check one picture and send the photo too
        data, t0 = None, time.time()
        while data is None and time.time() - t0 < 5:
            try:
                msg = json.loads(s.read_until(b"}\n").strip())
            except ValueError:
                continue
            if msg.get("type") == 1:                     # a recognition result (type 0 is a reply to a command)
                data = msg.get("data")
        if not isinstance(data, dict):
            sys.exit("No result arrived")
        done += 1
        if done == 1 and data.get("image"):              # keep the first photo
            with open(f"range-{name}.jpg", "wb") as f:
                f.write(base64.b64decode(data["image"]))
        crows = [b for b in data.get("boxes", []) if b[5] == CROW and b[4] >= SCORE]
        if crows:
            x, y, w, h, score, target = max(crows, key=lambda b: b[4])
            found.append((score, w, h))

print(f"{name}: found in {len(found)} of {SHOTS} pictures")
if found:
    score, w, h = (sum(v) / len(found) for v in zip(*found))
    print(f"    average score {score:.0f}, box size {w:.0f} wide × {h:.0f} high (dots)")
```

#### Reading the numbers

```text
5m: found in 19 of 20 pictures
    average score 78, box size 36 wide × 21 high (dots)
10m: found in 6 of 20 pictures
    average score 63, box size 19 wide × 11 high (dots)
```

These numbers are examples. The box size is in dots of the picture the AI camera took (240×240). The first photo is kept with a name like `range-5m.jpg`, so check it for blur or washed-out parts too.

| Pictures found | What to do |
| --- | --- |
| 18 or more | That distance is fine |
| 10 to 17 | Add photos taken at that distance and train again ("Adding photos it missed") |
| 9 or fewer, and the box is up to about 20 dots wide | The crow is too small. If training again does not help, change to a narrower lens (there are OV5647 cameras with interchangeable lenses) |
| Fine in daytime, but 9 or fewer when dark | Add photos taken in the dark hours and train again ("Adding photos it missed"). If that does not help, guard only while it is light |
| `No result arrived` | There is no model in the AI camera, or the ribbon cable is loose. It also appears while `view.py` is running |
| `could not open port /dev/ttyACM0` | The port name is different. Write the name shown by `ls /dev/ttyACM* /dev/ttyUSB*` into `PORT` |
| `Device or resource busy` | The SenseCraft AI page in Chrome is using the port. Close it |
| `No module named 'serial'` | pyserial is not installed. `sudo apt install python3-serial` (Step 3 of Chapter 3), or run it in the training environment (`source .venv/bin/activate`) |

For the balcony, go on once **5 m** gives 18 or more. The 10 m number is for choosing the lens of the product in a cowshed, so write it down. Remember that the board does not move, so it is easier to find than a real crow.

### Adding photos it missed

[role:sw]

When the published photos alone are not enough to find crows (far away, dark, or taking other things as crows), add photos taken with the AI camera and train again. Connect the AI camera to the PC with USB-C and stop `view.py` if it is running (when two programs read one port, they take each other's replies).

```python
# ai_photos.py  ― usage: python3 ai_photos.py (stop with Ctrl+C)
import base64
import json
import time
from datetime import datetime
from pathlib import Path

import serial                       # pyserial, installed with apt in Chapter 3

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

Point it where crows come on the balcony and run it: photos pile up every 2 seconds with names like `photos/20261201-071502.jpg`. Collect about 100 photos with crows in them, at the distances and times it missed. Mix in photos of the things it got wrong (black bags, other birds) and photos of yourself.

| What appears | Cause and fix |
| --- | --- |
| `could not open port /dev/ttyACM0` | The port name is different. Write the name shown by `ls /dev/ttyACM* /dev/ttyUSB*` into `PORT` |
| `Device or resource busy` | The SenseCraft AI page in Chrome is using the port. Close it |
| `No photo arrived` again and again | The AI camera's ribbon cable is loose. Push it back in and plug the USB-C in again |

1. Draw boxes. Open [Label Studio](https://labelstud.io/) with `uvx --python 3.11 label-studio start` (uv installs it in a separate environment and runs it; a page opens in the browser), make an Object Detection project and set the labels to `crow` and `person`. Import the photos and draw a box round each crow and person. Draw no box round the things it got wrong
2. Choose **YOLO** under **Export**, download it and put the zip as it is into `~/dev/crow-model/datasets`
3. Start again from step 2 of "Training and putting it in the AI camera" (`python3 make_data.py datasets/*`). Your own photos go into training together with the published ones

### Fitting it to the pan-tilt head

[role:hw]

Put the AI camera (board and camera) in the waterproof box with a clear lid, and fit it right above the nozzle. The camera looks through the clear lid, so you do not make a lens hole. The only hole is the one for the cable.

1. Make a 16 mm hole low on the back of the box with the step drill, and fit a PG9 cable gland (rubber ring outside the box, nut inside)
2. Pour water on it while it is empty and check that the inside stays dry (see "Pouring water on it to check"). Put the AI camera in only after it passes
3. Cut 60 cm of the 4-core cable and pass it through the gland. Cut the 4 male–male wires in half, solder the male halves to both ends, and cover the joints with heat-shrink tubing. Colours: red is 5V, black is GND, white is SDA, green is SCL
4. Fix the AI camera board to the back of the box with double-sided tape. Fix the camera with foam double-sided tape, so far forward that the lens almost touches the clear lid (with a gap, reflections make the picture white). Push the male ends inside the box into the black socket on the back of the board as in the table in "Connecting it to the Pico", and put in 1 packet of desiccant
5. Connect it to the PC, run `python3 view.py` in the training environment, and check in the window that the picture is not upside down and the edge of the lid is not in it. Then unplug USB-C and screw the lid down. Tighten the gland until the cable does not move when you pull it
6. Fix a piece of plastic along the top edge of the lid, sticking out about 2 cm, as a visor (fewer raindrops land in front of the lens)
7. With the pan-tilt still hanging upside down, stack these under the tilt servo's bracket: the rubber block (15 mm), the camera's box and the nozzle. Keep the camera's box the right way up, so the picture is the right way up. Pass 2 long cable ties through the holes in the bracket and strap everything together. Seen from the front, the lens and the nozzle should be on one vertical line (in the middle, left to right) and face the same way
8. Make a loose loop of the cable and tube behind the pan-tilt, and fix it to the base with a cable tie. Before turning the power on, slowly turn the head by hand all the way left, right, up and down, and check that nothing pulls and the box does not hit anything

### Connecting it to the Pico

[role:hw]

Connect the AI camera's 4-core cable to the breadboard.

![Wiring the AI camera to the Pico](images/en/ai-wiring.svg)

![Schematic of the AI camera and the Pico](images/en/ai-sch.svg)

| AI camera (XIAO socket on the back) | Wire colour | Where to |
| --- | --- | --- |
| D4 (SDA) | White | Pico pin 16 (GP12) column |
| D5 (SCL) | Green | Pico pin 17 (GP13) column |
| GND | Black | Bottom − rail |
| 5V | Red | Bottom + rail (5 V) |

The AI camera takes its power from the same 5 V as the servos, so no USB-C cable has to go outside. The "5V" hole reaches the board's power through a diode, so the two supplies do not fight even while USB-C is connected to the PC.

Do not put the red wire in the Pico's 3V3 or the AI camera's 3V3 hole.

## Keeping a record

Left on the balcony for days, it may stop or fail to spray, and you will not know what happened at that moment. So the lines it prints to Serial Monitor are also written to a microSD card in the Pico's circuit. Reading the card on a PC later tells you when it broke off and gives a good guess at why.

| Lines kept | When | What they tell you |
| --- | --- | --- |
| `Power came on`, `It hung, so it restarted (talking to the AI camera)` and so on | At start | Whether the power went off or the Pico hung. If it hung, what it was doing |
| `running, lowest 5V 4.96V, I2C failures 0, …` | Every minute | It was running up to that time. Whether the 5V dropped, and whether talking to the AI camera failed |
| `spray …`, `water off, lowest 5V 4.71V` | When it sprays | How low the 5V went while spraying |
| `Lost the AI camera`, `AI camera is back (44 s)` and so on | Each time | The same lines as Serial Monitor. How many seconds the AI camera was gone |

- No clock part is added. Send the time once from a PC and the lines after that carry the time ("Setting the clock"). Lines from before you sent it also get a time when you read them on the PC
- It writes before spraying, so even if the power fails while spraying, the `spray` line stays
- Without a microSD, or if it comes out partway, guarding carries on. It tries again every minute and carries on writing when the card is back
- It writes about 200 KB a day. A 16 GB card holds years of it

### What to buy

| Bought | Item | Qty | Who | Where to buy | Notes |
| --- | --- | --- | --- | --- | --- |
| [buy:sd-slot] | microSD slot (AE-MICRO-SD-DIP) | 1 | [role:hw] | [Akizuki Denshi](https://akizukidenshi.com/catalog/g/g105488/) | A small board with 10 pins. The pin header comes with it, and you solder it yourself. 300 yen |
| [buy:sd-card] | microSD card (16 GB) | 1 | [role:hw] | [Akizuki Denshi](https://akizukidenshi.com/catalog/g/g129380/) · [Amazon](https://www.amazon.co.jp/s?k=microSD+16GB) | Use it as bought, in FAT32. 1,450 yen |
| [buy:r10k-2] | 10 kΩ resistor | 2 | [role:hw] | [Akizuki Denshi](https://akizukidenshi.com/catalog/g/g125103/) · [Amazon](https://www.amazon.co.jp/s?k=%E6%8A%B5%E6%8A%97+10k%CE%A9) | Halves the 5V so the Pico can measure it. 100 yen for 100 |
| [buy:jumper-mf6] | Male-to-female jumper wires | 6 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female.html) | Connect the slot to the Pico. Ones left over from the AI camera are fine |

### Connecting the microSD

[role:hw]

1. Solder the pin header (10 pins) to the slot's board (Chapter 2)
2. Unplug the USB, and pull the AC adapter out of the socket
3. Push the female ends of the male-to-female jumper wires onto the slot's pins, and the male ends into the rows of the Pico pins in the table. First the 2 power wires (④ and ⑥), then the 4 signal wires

![Wiring the microSD and the wire that measures 5V](images/en/sd-wiring.svg)

![Schematic of the microSD and the wire that measures 5V](images/en/sd-sch.svg)

| Slot | Pico | Pin number |
| --- | --- | --- |
| ④ VDD | 3V3 | Pin 36 |
| ⑥ VSS | GND | Pin 23 |
| ② CD/DAT3 (CS) | GP17 | Pin 22 |
| ③ CMD (MOSI) | GP19 | Pin 25 |
| ⑤ CLK (SCK) | GP18 | Pin 24 |
| ⑦ DAT0 (MISO) | GP16 | Pin 21 |
| ①, ⑧, ⑨, ⑩ | Not connected | — |

- ④ VDD goes to **3V3 (pin 36)**. Connecting it to 5V (the + rail) breaks the card
- Check the slot's numbers in the board's printing. The names in brackets are the ones used for SPI

![Video: connecting the microSD and the 5V measuring wire one at a time, checking after each](videos/en/sd-wiring.mp4)

### Checking the microSD

[role:both]

1. In the VS Code terminal, download the SD card library [no-OS-FatFS](https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico) into the project (the same one as Appendix I)

```bash
cd ~/dev/crow
git clone --depth 1 --branch v3.6.2 https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico.git sdcard
```

Success if `ls sdcard/src` shows `CMakeLists.txt`.

2. Change `CMakeLists.txt` in 3 places (`hw_config.c` in `add_executable`, one line above it, and 2 in `target_link_libraries`)

```cmake
add_subdirectory(sdcard/src)

add_executable(crow crow.cpp hw_config.c)

target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        hardware_i2c
        hardware_adc
        no-OS-FatFS-SD-SDIO-SPI-RPi-Pico)
```

| What changed | Meaning |
| --- | --- |
| `add_subdirectory(sdcard/src)` | Reads the library's `CMakeLists.txt` and builds it too |
| `hw_config.c` | A file that tells the library which pins the microSD is on |
| `hardware_adc` | Measures the 5V (Chapter 8) |
| `no-OS-FatFS-SD-SDIO-SPI-RPi-Pico` | Writes files a PC can read to the SD card |

3. Make `hw_config.c` in the same folder as `crow.cpp`

```c
// How the microSD is connected (the SD card library reads this)
#include "hw_config.h"
#include "sd_timeouts.h"

static spi_t spi = {
    .hw_inst = spi0,                 // GP16–GP19 are SPI0
    .miso_gpio = 16,                 // GP16 (pin 21) ← the slot's ⑦ DAT0
    .mosi_gpio = 19,                 // GP19 (pin 25) → the slot's ③ CMD
    .sck_gpio = 18,                  // GP18 (pin 24) → the slot's ⑤ CLK
    .baud_rate = 12 * 1000 * 1000,   // 12 MHz (with long wires, faster tends to fail)
};

static sd_spi_if_t spi_if = {
    .spi = &spi,
    .ss_gpio = 17,                   // GP17 (pin 22) → the slot's ② CD/DAT3
};

static sd_card_t sd_card = {
    .type = SD_IF_SPI,
    .spi_if_p = &spi_if,
};

size_t sd_get_num() { return 1; }

sd_card_t *sd_get_by_num(size_t num) {
    return num == 0 ? &sd_card : NULL;
}

// How long to wait when the card does not answer (milliseconds). With the library's defaults (2 seconds, 3 times),
// one write would stop for several seconds when the card is out, so make them shorter
sd_timeouts_t sd_timeouts = {
    .sd_command = 500,
    .sd_command_retries = 2,
    .sd_lock = 2000,
    .sd_spi_read = 500,
    .sd_spi_write = 500,
    .sd_spi_write_read = 500,
    .spi_lock = 2000,
    .rp2040_sdio_command_R1 = 10,
    .rp2040_sdio_command_R2 = 2,
    .rp2040_sdio_command_R3 = 2,
    .rp2040_sdio_rx_poll = 1000,
    .rp2040_sdio_tx_poll = 5000,
    .sd_sdio_begin = 1000,
    .sd_sdio_stopTransmission = 200,
};
```

4. Make `sdlog.h` in the same folder. The record's workings are gathered here, and the real program ("Aiming at crows") uses it too

```cpp
#pragma once
// The guard's record: the lines printed to Serial Monitor also go into CROW.CSV on the microSD (Appendix H, "Keeping a record")
// Each row is "seconds since start,time,text". The time stays empty until a TIME line sets the clock (crow_sd.py on the PC fills it in later)
#include <cstdarg>
#include <cstdio>
#include <cstring>
#include <ctime>
#include "pico/stdlib.h"
#include "hardware/adc.h"
#include "hardware/watchdog.h"
#include "ff.h"
#include "hw_config.h"

const int DOG_MS = 3000;            // restart if watchdog_update() does not come for this long (watchdog)
const uint V5 = 27;                 // GP27 (pin 32): 5V halved with two 10kΩ resistors
const char *const LOG_NAME = "CROW.CSV";
const uint32_t ALIVE = 0x43524f57;  // a mark that it has run since the power came on. Lost when the power goes off

// The watchdog's scratch[0]–[3] survive a watchdog restart (they go back to 0 when the power goes off)
// [0]: the time now (seconds since 1970), [1]: what it is doing now (where the text is), [3]: ALIVE

// What it is doing now. If it hangs and restarts, the record says something like "(talking to the AI camera)"
struct Doing {
    uint32_t before;
    explicit Doing(const char *what) : before(watchdog_hw->scratch[1]) { watchdog_hw->scratch[1] = (uint32_t)what; }
    ~Doing() { watchdog_hw->scratch[1] = before; }
};

FATFS log_fs;
FIL log_file;
bool log_ok = false;                // the card can be written
absolute_time_t log_retry;          // when it cannot write: when to try next
char log_buf[4096];                 // where lines wait before going to the card
int log_used = 0;
int log_lost = 0;                   // lines thrown away because there was no room to keep them
volatile uint32_t log_base = 0;     // the time (seconds since 1970) minus the seconds since start. 0 means the time is not known yet
const char *log_why = "";           // why it started
volatile uint16_t v5_minute = 4095, v5_shot = 4095;   // lowest 5V (ADC counts; for the once-a-minute line and for spraying)
repeating_timer_t log_timer;

uint32_t up_sec() {
    return (uint32_t)(time_us_64() / 1000000);
}

// The time now as "2027-03-10 06:12:41". Empty if not known
void time_text(char *out, size_t size) {
    out[0] = '\0';
    if (log_base == 0) return;
    time_t t = (time_t)log_base + up_sec();
    struct tm tm;
    gmtime_r(&t, &tm);
    strftime(out, size, "%Y-%m-%d %H:%M:%S", &tm);
}

// Print one line the same way as printf. It goes to Serial Monitor and is also kept for the microSD (log_write writes it)
__attribute__((format(printf, 1, 2))) void note(const char *fmt, ...) {
    char s[160];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(s, sizeof(s), fmt, ap);
    va_end(ap);
    printf("%s", s);
    size_t n = strlen(s);
    while (n > 0 && (s[n - 1] == '\n' || s[n - 1] == '\r')) s[--n] = '\0';
    char when[24];
    time_text(when, sizeof(when));
    uint64_t ds = time_us_64() / 100000;                  // tenths of a second
    int room = sizeof(log_buf) - log_used;
    int k = snprintf(log_buf + log_used, room, "%lu.%u,%s,%s\n", (unsigned long)(ds / 10), (unsigned)(ds % 10), when, s);
    if (k < room) log_used += k;
    else log_lost++;                                      // no room left. Throw this line away
}

// Every 5ms, measure the 5V and remember the lowest, and put the time now into scratch[0] (runs in an interrupt)
bool log_sample(repeating_timer_t *) {
    uint32_t sum = 0;
    for (int i = 0; i < 4; i++) sum += adc_read();
    uint16_t v = sum / 4;
    if (v < v5_minute) v5_minute = v;
    if (v < v5_shot) v5_shot = v;
    if (log_base != 0) watchdog_hw->scratch[0] = log_base + up_sec();
    return true;
}

// The lowest 5V (V) since the last call. Pass v5_minute or v5_shot
float v5_lowest(volatile uint16_t &low) {
    uint16_t v = low;
    low = 4095;
    return v * 3.3f / 4095 * 2;                           // halved by two 10kΩ resistors, so double it back
}

// Make the card readable and open CROW.CSV to add to its end
bool log_open() {
    sd_get_by_num(0)->state.m_Status |= STA_NOINIT;      // start talking from the beginning, even with a card that was pulled out and put back
    f_unmount("");
    if (f_mount(&log_fs, "", 1) != FR_OK) return false;
    if (f_open(&log_file, LOG_NAME, FA_OPEN_APPEND | FA_WRITE) != FR_OK) return false;
    f_puts(f_size(&log_file) == 0 ? "up,time,line\n" : "\n", &log_file);   // an empty line separates it from what came before
    return true;
}

// Write the kept lines to the microSD. true if written. Do not call it while spraying (a slow card can take seconds)
bool log_write() {
    if (log_used == 0) return log_ok;
    if (!log_ok && absolute_time_diff_us(get_absolute_time(), log_retry) > 0) return false;   // wait until it is time to try again
    Doing d("writing to the microSD");
    bool dog = watchdog_hw->ctrl & WATCHDOG_CTRL_ENABLE_BITS;
    if (dog) watchdog_enable(8000, true);                // stretch the watchdog to 8 seconds only while writing
    bool was = log_ok;
    if (!log_ok) log_ok = log_open();
    UINT done = 0;
    bool ok = log_ok && f_write(&log_file, log_buf, log_used, &done) == FR_OK && done == (UINT)log_used &&
              f_sync(&log_file) == FR_OK;                // f_sync finishes writing to the card (it stays even if the power goes off)
    if (dog) watchdog_enable(DOG_MS, true);
    if (!ok) {
        if (was) printf("Cannot write to the microSD (trying again every minute)\n");
        log_ok = false;
        log_retry = make_timeout_time_ms(60000);
        return false;
    }
    log_used = 0;
    if (log_lost > 0) {
        int n = log_lost;
        log_lost = 0;
        note("Lines not written to the microSD: %d\n", n);
    }
    return true;
}

// true once every minute (to print the "running" line)
bool log_minute() {
    static absolute_time_t next = make_timeout_time_ms(60000);
    if (absolute_time_diff_us(get_absolute_time(), next) > 0) return false;
    next = delayed_by_ms(next, 60000);
    return true;
}

// Read what follows the T of "TIME 2027-03-10 06:00:00" and set the clock (the T was read before calling)
void log_read_time() {
    char s[32];
    int n = 0;
    while (n < 23) {
        int c = getchar_timeout_us(100 * 1000);
        if (c == PICO_ERROR_TIMEOUT) break;
        s[n++] = (char)c;
    }
    s[n] = '\0';
    struct tm tm = {};
    if (sscanf(s, "IME %d-%d-%d %d:%d:%d", &tm.tm_year, &tm.tm_mon, &tm.tm_mday, &tm.tm_hour, &tm.tm_min, &tm.tm_sec) != 6 ||
        tm.tm_year < 2024) {
        printf("Wrong time format. Send it as TIME 2027-03-10 06:00:00\n");
        return;
    }
    tm.tm_year -= 1900;
    tm.tm_mon -= 1;
    uint32_t before = log_base;
    log_base = (uint32_t)mktime(&tm) - up_sec();          // with no TZ, mktime turns the time into seconds as it is
    if (before == 0) note("Clock set\n");
    else note("Clock set (it was off by %+ld s)\n", (long)(log_base - before));
}

// Start. Put why it started into log_why, start measuring the 5V and open the card (carry on even without one)
void log_begin() {
    static char why[96];
    if (watchdog_hw->scratch[3] != ALIVE) {
        log_why = "Power came on";
    } else if (watchdog_enable_caused_reboot()) {
        uint32_t p = watchdog_hw->scratch[1];
        bool ok = p >= XIP_BASE && p < XIP_BASE + PICO_FLASH_SIZE_BYTES;   // is it text inside the program?
        snprintf(why, sizeof(why), "It hung, so it restarted (%s)", ok ? (const char *)p : "?");
        log_why = why;
        log_base = watchdog_hw->scratch[0];               // carry on from the time just before it stopped (about 1 second off)
    } else {
        log_why = "Restarted (an upload, or a program error)";
    }
    watchdog_hw->scratch[0] = 0;
    watchdog_hw->scratch[1] = (uint32_t)"somewhere else";
    watchdog_hw->scratch[3] = ALIVE;
    adc_init();
    adc_gpio_init(V5);
    adc_select_input(V5 - 26);                            // GP26–29 are ADC0–3
    add_repeating_timer_ms(5, log_sample, nullptr, &log_timer);
    log_retry = get_absolute_time();
    log_ok = log_open();
    if (!log_ok) {
        printf("Cannot read the microSD (trying again every minute)\n");
        log_retry = make_timeout_time_ms(60000);
    }
}
```

- `note()` prints to Serial Monitor the same way as `printf`, and keeps the same line in `log_buf`. `log_write()` adds the kept lines to `CROW.CSV` and finishes writing them to the card with `f_sync`
- Each row is `seconds since start,time,text`. The time is empty until the clock is set
- The 5V is measured every 5ms and the lowest is remembered (`log_sample()`). It does not miss the brief dip when the servos move while spraying
- The watchdog's `scratch` is memory that survives a watchdog restart and goes back to 0 when the power goes off. The mark in `scratch[3]` tells "Power came on" from "restarted", `scratch[1]` holds what it is doing now (`Doing`), and `scratch[0]` holds the time now
- Only while writing to the card, the watchdog is stretched to 8 seconds. Some cards can take seconds to write

5. As a test, make the contents of `crow.cpp` the following program, put in the microSD card, and write it with **Compile → Run (USB)**

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "sdlog.h"

// Check that the microSD can be written and the 5V can be measured (one line every 2 seconds)
int main() {
    stdio_init_all();
    sleep_ms(3000);                               // wait for Serial Monitor to connect
    log_begin();
    note("%s\n", log_why);
    for (int k = 1;; k++) {
        for (int t = 0; t < 20; t++) {            // wait 2 seconds. If a TIME line comes meanwhile, set the clock
            if (getchar_timeout_us(100 * 1000) == 'T') log_read_time();
        }
        note("test %d, lowest 5V %.2fV\n", k, v5_lowest(v5_minute));
        printf(log_write() ? "  written to the microSD\n" : "  cannot write to the microSD\n");
    }
}
```

Open Serial Monitor and you see the following. The 5V number can be anything until the next step, "Connecting the wire that measures 5V".

```text
Power came on
test 1, lowest 5V 0.41V
  written to the microSD
test 2, lowest 5V 0.38V
  written to the microSD
```

Success if `written to the microSD` appears. If you write the program again, the first line becomes `Restarted (an upload, or a program error)`.

| What appears | Cause and fix |
| --- | --- |
| `Cannot read the microSD (trying again every minute)` and `cannot write to the microSD` | The card is not all the way in (push until it clicks). ② and ⑦, or ③ and ⑤, swapped. Whether ④ is on 3V3 (pin 36). Whether the card is FAT32 or exFAT (format it again on a PC) |
| It was writing, then `cannot write to the microSD` | The card came out or a wire worked loose. Once fixed, it is back to `written to the microSD` within a minute |
| Build says `ff.h: No such file or directory` | The `sdcard` folder is not inside `~/dev/crow`. Do step 1 again |
| Build says `undefined reference to 'sd_get_num'` | `hw_config.c` is not added to `add_executable` |

### Connecting the wire that measures 5V

[role:hw]

1. Unplug the USB, and pull the AC adapter out of the socket
2. Put one 10 kΩ resistor between the row of GP27 (pin 32) and the lower − rail
3. Put the other between the row of GP27 (pin 32) and the lower + rail (5V). It steps over the − rail into the + rail
4. Plug in the USB and you see about `lowest 5V 0.00V` (the AC adapter is not plugged in, so the + rail has no power)
5. Plug in the AC adapter. Success if it becomes about `lowest 5V 4.95V`

```text
test 9, lowest 5V 0.00V
  written to the microSD
test 10, lowest 5V 4.96V
  written to the microSD
```

It may be 0.1–0.2V off from what a tester shows between the + and − rails (the resistors and the Pico's 3.3V are not exact). The Pico can measure only up to 3.3V, so the 5V is halved to 2.5V by two 10 kΩ resistors before it goes into GP27, and the program doubles it back.

| What appears | Cause and fix |
| --- | --- |
| Still `0.00V` with the AC adapter plugged in | A resistor leg is not in the row of pin 32. The resistor for the + rail is in the − rail |
| `6.60V` | The resistor to the − rail is out. GP27 is getting nearly the full 5V, so pull out the adapter at once and fix it |
| Lower than `4.5V` | The step-down module's output is low. Measure it with a tester and set it to 5.0V again ("Connecting the pan-tilt") |

### Setting the clock

[role:sw]

The Pico has no clock that keeps going when the power is off. So you send the time now from a PC. After that, the clock runs inside the Pico and the lines carry the time.

- In the box at the bottom of Serial Monitor, type the time now as `TIME 2027-03-10 06:00:00` and send it. Success if `Clock set` appears
- From a terminal, close Serial Monitor and type `python3 crow_sd.py time` (`crow_sd.py` is made in "Reading the record". The first time, `sudo apt install python3-serial`)

```text
Clock set
```

| What appears | Cause and fix |
| --- | --- |
| `Wrong time format. Send it as TIME 2027-03-10 06:00:00` | One space between the date and the time. `TIME` in capitals |
| `No answer. …` (crow_sd.py) | Serial Monitor is open. Close it, then type it |
| The second time, `Clock set (it was off by +4 s)` | Since it was last set, the Pico's clock fell 4 seconds behind. It can drift by about a minute a month |

- If it hangs and restarts, the time carries on. It is lost when the power goes off, so lines after a power cut have no time until you set it again
- If you send the time when you go to look at it, the lines of that start from before you sent it also get a time when you read them on the PC

### Reading the record

[role:sw]

This program reads `CROW.CSV` on a PC and sums up where it broke off and the counts. Make `crow_sd.py` in `~/dev/crow`.

```python
#!/usr/bin/env python3
"""Read the crow repeller's record (CROW.CSV on the microSD) and sum up where it broke off and the counts. Also sets the Pico's clock.

Usage:
  python3 crow_sd.py time [port]              send the time now to the Pico (/dev/ttyACM0 if no port is given)
  python3 crow_sd.py CROW.CSV                 read the record and print where it broke off and the counts
  python3 crow_sd.py CROW.CSV --csv folder    also write CSVs to put into the database, one per day (database book, chapter 11)
"""
import csv
import re
import sys
import time
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

BOOT = ("Power came on", "It hung, so it restarted", "Restarted")    # lines printed at start
TROUBLE = ("AI camera", "Lost the AI camera", "Cannot", "Lines not written", "Lost the crow (the AI", "Lost the crow (it could",
           "Lost the crow (no result")
V5 = re.compile(r"lowest 5V ([\d.]+)V")
LOW = 4.5                                  # point it out if the 5V went below this
GAP = 90                                   # point it out if there are no lines for this many seconds ("running" comes every minute)
# rows to put into the database (the same columns as tools/crow_log.py in the database repository)
COLUMNS = ["at", "kind", "x", "y", "score", "pan", "tilt", "line"]
PATTERNS = [("crow", re.compile(r"^crow x (?P<x>\d+) y (?P<y>\d+) confidence (?P<score>\d+)")),
            ("shot", re.compile(r"^spray pan (?P<pan>\d+) tilt (?P<tilt>\d+)")),
            ("restarted", re.compile(r"^It hung, so it restarted"))]


def send_time(port):
    import serial                          # sudo apt install python3-serial
    with serial.Serial(port, 115200, timeout=0.5) as s:
        s.write(f"TIME {datetime.now():%Y-%m-%d %H:%M:%S}\n".encode())
        end = time.time() + 3
        while time.time() < end:
            line = s.readline().decode("utf-8", "replace").strip()
            if line.startswith(("Clock", "Wrong time")):
                print(line)
                return
    print("No answer. Check that the Pico program is running and that Serial Monitor is closed")


def read(path):
    """Split the lines by start. [[[seconds, time, text], …], …]. Rows with no time get one from a timed row of the same start"""
    boots, prev = [], None
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            parts = raw.rstrip("\n").split(",", 2)
            if len(parts) < 3 or parts[0] == "up":
                continue
            try:
                up = float(parts[0])
                when = datetime.strptime(parts[1], "%Y-%m-%d %H:%M:%S") if parts[1] else None
            except ValueError:
                continue                   # a line cut off when the power went off
            if not boots or parts[2].startswith(BOOT) or up < prev:
                boots.append([])
            boots[-1].append([up, when, parts[2]])
            prev = up
    for rows in boots:
        base = next((w - timedelta(seconds=u) for u, w, _ in rows if w), None)
        if base:
            for r in rows:
                r[1] = base + timedelta(seconds=r[0])
    return boots


def hm(t):
    return f"{t:%m-%d %H:%M:%S}" if t else "no time"


def length(sec):
    sec = int(sec)
    return f"{sec // 3600} h {sec // 60 % 60} min" if sec >= 3600 else f"{sec // 60} min {sec % 60} s" if sec >= 60 else f"{sec} s"


def report(boots):
    print("== Where it broke off")
    found = 0
    for i, rows in enumerate(boots):
        start, said = rows[0], []                  # said: [(seconds since start, text to print)]
        if i > 0:
            last = boots[i - 1][-1]
            s = f"{hm(start[1])}  {start[2]}. The line before was \"{last[2]}\" at {hm(last[1])}"
            if start[2] == "Power came on":
                if start[1] and last[1]:
                    s += f" (about {length((start[1] - last[1]).total_seconds())} later)"
                s += ("\n    → it went down while spraying or moving the head. Likely the 5V dropped (adapter, buck module, capacitor)"
                      if last[2].startswith(("spray", "follow")) else "\n    → likely a power cut, or the plug or adapter came out")
            said.append((start[0], s))
        for a, b in zip(rows, rows[1:]):
            if b[0] - a[0] > GAP:
                said.append((a[0], f"{hm(a[1])}  no lines for {length(b[0] - a[0])} (the Pico was stopped, or could not write to the microSD)"))
        for up, when, text in rows[1:]:
            m = V5.search(text)
            low = m and float(m[1]) < LOW
            if text.startswith(TROUBLE) or low:
                said.append((up, f"{hm(when)}  {text}" + (f"  ← the 5V went below {LOW}V" if low else "")))
        for _, s in sorted(said, key=lambda x: x[0]):
            print(s)
        found += len(said)
    if found == 0:
        print("none")

    n, lows = Counter(), []
    for rows in boots:
        n["seconds"] += rows[-1][0] - rows[0][0]
        n[rows[0][2].split(" (")[0]] += 1
        for _, _, text in rows:
            for key in ("crow x", "spray", "Could not line up", "Lost the crow", "A person is there", "Lost the AI camera",
                        "AI camera cannot see"):
                n[key] += text.startswith(key)
            for key in ("I2C failures", "dropped messages"):
                m = re.search(key + r" (\d+)", text)
                n[key] += int(m[1]) if m else 0
            lows += [float(v) for v in V5.findall(text)]
    print("\n== Counts")
    print(f"starts {len(boots)} (power came on {n['Power came on']}, hung {n['It hung, so it restarted']}, "
          f"upload or error {n['Restarted']}), running time {length(n['seconds'])}")
    print(f"crows found {n['crow x']}, sprays {n['spray']}, could not line up {n['Could not line up']}, "
          f"lost the crow {n['Lost the crow']}, stopped for a person {n['A person is there']}")
    print(f"lost the AI camera {n['Lost the AI camera']}, camera cannot see {n['AI camera cannot see']}, "
          f"I2C failures {n['I2C failures']}, dropped messages {n['dropped messages']}")
    if lows:
        print(f"lowest 5V {min(lows):.2f}V")


def write_csv(boots, folder):
    """Write the rows whose time is known as CSVs with the same columns as crow_log.py in the database repository, one file per day (date-sd.csv)"""
    days = {}
    for rows in boots:
        for _, when, text in rows:
            if not when:
                continue
            row = dict.fromkeys(COLUMNS, "")
            row.update(at=when.astimezone().isoformat(timespec="milliseconds"), kind="other", line=text)
            for kind, pattern in PATTERNS:
                m = pattern.match(text)
                if m:
                    row.update(kind=kind, **m.groupdict())
                    break
            days.setdefault(when.date(), []).append(row)
    folder.mkdir(parents=True, exist_ok=True)
    for day, rows in sorted(days.items()):
        path = folder / f"{day}-sd.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, COLUMNS)
            w.writeheader()
            w.writerows(rows)
        print(path, f"{len(rows)} rows")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
    elif args[0] == "time":
        send_time(args[1] if len(args) > 1 else "/dev/ttyACM0")
    else:
        boots = read(args[0])
        report(boots)
        if "--csv" in args:
            write_csv(boots, Path(args[args.index("--csv") + 1]).expanduser())


if __name__ == "__main__":
    main()
```

1. Pull the AC adapter out of the socket, then take out the microSD card (taking it out while writing can damage what is on the card)
2. Put it in the PC, and copy `CROW.CSV` to `~/dev/crow/sd/` in the file manager (make the `sd` folder)
3. Put the card back in and plug in the adapter. You do not need to delete what is on it (it keeps adding to the end)
4. Read it in a terminal

```bash
cd ~/dev/crow
python3 crow_sd.py sd/CROW.CSV
```

```text
== Where it broke off
03-11 05:56:10  Power came on. The line before was "spray pan 86 tilt 88" at 03-11 05:56:04 (about 5 s later)
    → it went down while spraying or moving the head. Likely the 5V dropped (adapter, buck module, capacitor)
03-11 07:26:07  Lost the AI camera
03-11 07:26:51  AI camera is back (44 s)
03-11 22:21:43  It hung, so it restarted (talking to the AI camera). The line before was "running, lowest 5V 4.96V, I2C failures 0, dropped messages 0, results 0, guarding" at 03-11 22:21:10

== Counts
starts 3 (power came on 2, hung 1, upload or error 0), running time 40 h 40 min
crows found 2, sprays 2, could not line up 0, lost the crow 0, stopped for a person 0
lost the AI camera 1, camera cannot see 0, I2C failures 2, dropped messages 1
lowest 5V 4.70V
```

If `== Where it broke off` shows `none`, it ran the whole time. Read the lines that appear like this.

| Line | Likely cause | Fix |
| --- | --- | --- |
| `Power came on`, after `spray` or `follow` | The 5V dropped while spraying or moving the head, and the Pico went down | Check that the step-down module is a 5 A one, the 470 µF capacitor is in, and the AC adapter is 5 A |
| `Power came on`, after `running` | A power cut, or the plug, adapter or DC jack came out | Check the plug and the DC jack's screws |
| `It hung, so it restarted (talking to the AI camera)` | The I2C wires picked up noise | Pins 16, 17 and 38 working loose. Keep the AI camera's 4-core cable away from the pump and valve wires |
| `It hung, so it restarted (writing to the microSD)` | The card stopped answering | Reseat the card. If that does not fix it, use another card |
| `It hung, so it restarted (somewhere else)` | It stopped somewhere in the program | Look at the line before, and look into that part of the program |
| `no lines for …` | The Pico was stopped, or could not write to the microSD | Look at the lines around it. If no `Power came on` follows, the card came out or worked loose |
| `Lost the AI camera` often | The AI camera's 5V or GND broke off | The red and black wires working loose |
| `the 5V went below 4.5V` | Not enough power while spraying or moving the head | The same as the first row (the Pico went down) |
| `I2C failures` many times every day | The I2C wires are long, or there is noise | Keep the AI camera's cable away from the pump and valve wires |

Add `--csv folder` and it writes the rows whose time is known as CSVs, one per day, in the shape that goes into the database (the same columns as [Chapter 11 of the Database Textbook](https://yusuke1090.github.io/textbooks/?b=db#ch=10)). Do not put in days you also recorded with the PC connected, or the same lines go in twice.

## Aiming at crows

Once the pan-tilt, water, AI camera and record are ready, replace the Pico program with the real one, measure where the water hits, and leave it on guard.

### The Pico program

[role:both]

Replace the contents of `crow.cpp` with this program and write it with **Compile → Run (USB)**. It is the "Checking the pan-tilt" program with the AI camera exchange, crow following and the record added. `sdlog.h`, `hw_config.c` and `CMakeLists.txt` are the ones made in "Keeping a record", as they are.

```cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/i2c.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"
#include "sdlog.h"                      // the record (microSD)

// GPs used
const uint PAN = 6, TILT = 7;       // servos
const uint PUMP = 22;               // signal of the pump's MOSFET module
const uint VALVE = 26;              // signal of the valve's MOSFET module
const uint SDA = 12, SCL = 13;      // AI camera D4 (SDA) and D5 (SCL)
const uint8_t AI = 0x62;            // the AI camera's I2C address

// Class numbers from training (the order of names in data.yaml)
const int CROW = 0, PERSON = 1;
const int SCORE = 60;               // only aim at crow boxes with at least this confidence (0–100)
const int PERSON_SCORE = 30;        // stop for a person from this confidence (kept low so none are missed)

// Numbers to rewrite after lining up the aim: the middle of the crow in the picture when the water hits it (the picture is 240×240)
const int TX = 120, TY = 148;
const float DEG_PER_PX = 0.25f;     // how many degrees one dot of the picture is (about 0.25 degrees with the OV5647-62)
const float GAIN = 0.6f;            // what share of the gap to move the head each time (below 1 so it does not overshoot)
const int NEAR_PX = 8;              // spray once the crow is within this many dots of TX and TY
const int PAN_MIN = 45, PAN_MAX = 135;
const int TILT_MIN = 60, TILT_MAX = 120;
const bool PAN_FLIP = true, TILT_FLIP = true;   // hung upside down, the servos turn the other way
const int SHOT_MS = 1500, SWEEP = 4, REST_MS = 10000, WAIT_MS = 10000;
const int SETTLE_MS = 300;          // after moving the head, wait until the picture is no longer blurred
const int TURN_MS = 700;            // after a big turn while looking around, wait until the head is still and the picture is no longer blurred
const int CHASE_MS = 4000;          // follow the crow for this long at most. If it does not line up, give up and go back to guarding
const int LOOK_MS = 3000;           // while guarding, how long to look in one direction (left, middle, right, middle in turn)
const int CHECK_MS = 60000, RETRY_MS = 10000;   // with no message for this long, check that the camera can see (every RETRY_MS while it cannot)

// ---- Pan-tilt and water
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1 count = 1 microsecond
    pwm_set_wrap(slice, 19999);                                   // every 20 ms
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    if (pin == PAN ? PAN_FLIP : TILT_FLIP) deg = 180 - deg;       // undo hanging upside down
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0° → 0.5 ms, 180° → 2.5 ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

void shoot(int p, int t, int ms, int sweep) {
    Doing d("spraying");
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

// Numbers for the once-a-minute "running" line
int i2c_errors = 0;                 // times an I2C exchange failed partway
int dropped = 0;                    // messages thrown away because they were cut off or overflowed
int results = 0;                    // recognition results that came from the AI camera

// Send or receive over I2C. Give up if there is no answer within 50ms (even if a wire is bad, it does not stop here)
bool ai_check(int r, int n) {
    if (r == n) return true;
    i2c_errors++;
    if (r == PICO_ERROR_TIMEOUT) i2c_init(i2c0, 100 * 1000);   // restart the stuck I2C
    return false;
}

bool ai_send(const uint8_t *b, int n) {
    return ai_check(i2c_write_timeout_us(i2c0, AI, b, n, false, 50 * 1000), n);
}

bool ai_recv(uint8_t *b, int n) {
    return ai_check(i2c_read_timeout_us(i2c0, AI, b, n, false, 50 * 1000), n);
}

// Send a command string to the AI camera (starts with AT+… and ends with \r\n)
void ai_write(const char *s) {
    Doing d("talking to the AI camera");
    uint8_t buf[4 + 64];
    size_t n = strlen(s);
    if (n > 64) return;
    buf[0] = 0x10; buf[1] = 2; buf[2] = n >> 8; buf[3] = n & 0xFF;
    memcpy(buf + 4, s, n);
    sleep_ms(2);                                  // give the AI camera a moment to be ready
    ai_send(buf, 4 + n);
}

// How many characters the AI camera wants to send. -1 if it does not answer
int ai_available() {
    Doing d("talking to the AI camera");
    const uint8_t cmd[6] = {0x10, 3, 0, 0, 0, 0};
    sleep_ms(2);
    int r = i2c_write_timeout_us(i2c0, AI, cmd, 6, false, 50 * 1000);
    if (r == PICO_ERROR_TIMEOUT) i2c_init(i2c0, 100 * 1000);
    if (r != 6) return -1;                        // no answer (its power went off, or a wire came out)
    uint8_t n[2] = {0, 0};
    sleep_ms(2);
    if (!ai_recv(n, 2)) return 0;
    return (n[0] << 8) | n[1];
}

// Receive len characters (up to 250) from the AI camera. true if it worked
bool ai_read(char *out, int len) {
    Doing d("talking to the AI camera");
    const uint8_t cmd[6] = {0x10, 1, (uint8_t)(len >> 8), (uint8_t)(len & 0xFF), 0, 0};
    sleep_ms(2);
    if (!ai_send(cmd, 6)) return false;
    sleep_ms(2);
    return ai_recv((uint8_t *)out, len);
}

// Put one message from the AI camera (shaped \r{…}\n) into msg. 1: done, 0: not complete yet, -1: the AI camera does not answer
char rx[2048];
int rx_len = 0;

int ai_message(char *msg, int size) {
    int n = ai_available();
    if (n < 0) return -1;
    while (n > 0) {
        int k = n < 250 ? n : 250;
        if (rx_len + k >= (int)sizeof(rx)) {          // throw it away if it overflows
            rx_len = 0;
            dropped++;
        }
        if (!ai_read(rx + rx_len, k)) {               // it failed partway. Throw away the half-arrived message too
            if (rx_len > 0) dropped++;
            rx_len = 0;
            return 0;
        }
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
    }                                             // throw away earlier messages (from pictures before or while the head moved)
    rx_len = 0;                                   // throw away a half-arrived message too
    ai_write("AT+INVOKE=-1,1,1\r\n");
}

// Ask it to recognise the picture once, now that the head has stopped. nullptr if a result came, otherwise the reason
// Use only a result that comes after the reply to the command (earlier results are pictures from before the head moved)
const char *look(Box *crow, bool *found, bool *person) {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // throw away messages that piled up
    ai_write("AT+INVOKE=1,0,1\r\n");
    bool replied = false;
    absolute_time_t t0 = get_absolute_time();
    while (absolute_time_diff_us(t0, get_absolute_time()) < 2000 * 1000LL) {
        watchdog_update();
        int got = ai_message(m, sizeof(m));
        if (got < 0) return "the AI camera does not answer";
        if (got == 0) {
            sleep_ms(20);
            continue;
        }
        int type = read_int(m, "\"type\"");
        if (type == 0) replied = true;
        if (type == 1 && replied) {
            if (read_int(m, "\"code\"") > 0) return "it could not take a picture";
            results++;
            *found = pick(m, crow, person);
            return nullptr;
        }
    }
    return "no result within 2 seconds";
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
            note("spray pan %d tilt %d\n", pan, tilt);
            log_write();                          // write before spraying (it stays even if the power fails while spraying)
            v5_lowest(v5_shot);
            shoot(pan, tilt, SHOT_MS, SWEEP);
            note("water off, lowest 5V %.2fV\n", v5_lowest(v5_shot));
            rest(REST_MS);
            return;
        }
        if (absolute_time_diff_us(t0, get_absolute_time()) > CHASE_MS * 1000LL) {
            note("Could not line up (outside the head's range, or the crow kept moving)\n");
            return;
        }
        pan = limit(pan - deg_for(dx), PAN_MIN, PAN_MAX);       // crow on the right (larger x): turn right (smaller angle)
        tilt = limit(tilt - deg_for(dy), TILT_MIN, TILT_MAX);   // crow lower down (larger y): turn down
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        note("follow pan %d tilt %d (gap x %d y %d)\n", pan, tilt, dx, dy);
        rest(SETTLE_MS);
        bool found = false, person = false;
        const char *why = look(&crow, &found, &person);
        if (why != nullptr || !found) {
            note("Lost the crow (%s)\n", why != nullptr ? why : "no crow");
            return;
        }
        if (person) {
            note("A person is there, so stop\n");
            return;
        }
    }
}

// How many seconds have passed
int secs_since(absolute_time_t t) {
    return (int)(absolute_time_diff_us(t, get_absolute_time()) / 1000000);
}

// Print the "running" line once a minute, and write the kept lines to the microSD
void keep_log(bool guard) {
    if (log_minute()) {
        note("running, lowest 5V %.2fV, I2C failures %d, dropped messages %d, results %d%s\n", v5_lowest(v5_minute),
             i2c_errors, dropped, results, guard ? ", guarding" : "");
        i2c_errors = dropped = results = 0;
    }
    log_write();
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
    log_begin();                                  // start the record (carry on even without a microSD)
    note("%s\n", log_why);                        // Power came on, It hung, so it restarted, and so on
    for (int k = 0; ai_available() < 0; k++) {
        if (k == 0) note("AI camera not found\n");
        else printf("AI camera not found\n");
        keep_log(false);
        sleep_ms(1000);
    }
    check_camera();                               // first check that it can see (then switch to guarding)
    watchdog_enable(DOG_MS, true);                // restart if watchdog_update() does not come for 3 seconds
    printf("Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard\n");

    static char msg[2048];
    bool guard = false, touched = false;
    absolute_time_t start = get_absolute_time();
    absolute_time_t shown = start;                // when a box was last shown while aiming
    absolute_time_t looked = start;               // when the head was turned to the current direction while guarding
    int spot = 0;                                 // which direction of the look-around
    bool lost = false;                            // the AI camera does not answer (its power went off)
    bool blind = false;                           // cannot see (the ribbon cable came out)
    absolute_time_t lost_at = start, blind_at = start;   // when it lost the AI camera, when the camera stopped seeing
    absolute_time_t heard = start;                // when the last message came from the AI camera
    while (true) {
        watchdog_update();
        keep_log(guard);
        int c = getchar_timeout_us(0);
        if (c == 'T') {                           // TIME 2027-03-10 06:00:00 (set the clock)
            log_read_time();
            continue;
        }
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
                note(guard ? "Guarding\n" : "Aim\n");
            } else {
                printf("aim pan %d tilt %d\n", pan, tilt);
            }
        }
        // while connected to a PC over USB (tud_mounted), do not start guarding by itself
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            note("Guarding\n");
        }
        // While guarding, look around by turning the head left, middle, right, middle (the camera moves with the head)
        // Do not turn while checking whether the camera can see (checking)
        if (guard && !checking && absolute_time_diff_us(looked, get_absolute_time()) > LOOK_MS * 1000LL) {
            const int spots[4] = {PAN_MIN, (PAN_MIN + PAN_MAX) / 2, PAN_MAX, (PAN_MIN + PAN_MAX) / 2};
            spot = (spot + 1) % 4;
            pan = spots[spot];
            tilt = (TILT_MIN + TILT_MAX) / 2;
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            rest(TURN_MS);                            // wait until the head is still. Never use the blurred pictures from while it moves
            watch();                                  // start recognising again from where it stopped
            looked = get_absolute_time();
        }

        int got = ai_message(msg, sizeof(msg));
        if (got < 0) {                                // no I2C answer (its power went off)
            if (!lost) {
                note("Lost the AI camera\n");
                lost_at = get_absolute_time();
            }
            lost = true;
            sleep_ms(20);
            continue;
        }
        if (lost) {                                   // power is back. It has forgotten the command, so start with a check
            note("AI camera is back (%d s)\n", secs_since(lost_at));
            rest(3000);                               // wait for it to start up
            lost = false;
            check_camera();
            continue;
        }
        if (got == 0) {                               // no message yet
            if (checking && absolute_time_diff_us(asked, get_absolute_time()) > 3000 * 1000LL) {   // no result after 3 seconds
                if (!blind) {
                    note("AI camera cannot see. Check the ribbon cable\n");
                    blind_at = get_absolute_time();
                }
                blind = true;
                checking = false;
                heard = get_absolute_time();
            }
            if (!checking && absolute_time_diff_us(heard, get_absolute_time()) > (blind ? RETRY_MS : CHECK_MS) * 1000LL) check_camera();
            sleep_ms(20);
            continue;
        }
        if (read_int(msg, "\"code\"") > 0) {          // the AI camera could not take a picture
            if (!blind) {
                note("AI camera cannot see. Check the ribbon cable\n");
                blind_at = get_absolute_time();
            }
            blind = true;
            checking = false;
            heard = get_absolute_time();
            continue;
        }
        if (read_int(msg, "\"type\"") != 1) continue; // a reply to a command, not a recognition result
        heard = get_absolute_time();
        results++;
        if (blind) note("AI camera can see again (%d s)\n", secs_since(blind_at));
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
        note("crow x %d y %d confidence %d%s\n", crow.x, crow.y, crow.score, person ? " (person too)" : "");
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
- While guarding, every `LOOK_MS` (3 seconds) it turns the head left, middle, right, middle to look around. Because the camera moves with the head, one camera can see a wide area. Pictures taken while the head turns are blurred, so after turning it waits `TURN_MS` (0.7 seconds), throws away the results that piled up with `watch()`, and starts recognising again from where it stopped
- With `AT+INVOKE=-1,1,1` in `watch()` the AI camera keeps recognising, and only when the result changes sends a message like `{"type": 1, "name": "INVOKE", … "boxes": [[95, 80, 30, 24, 87, 0]]}`. `-1` means "for ever", the middle `1` means "only when it changes", and the last `1` means "results only, no picture"
- The six numbers of a box are the middle x and y, width, height, confidence (0–100) and class number (0 is crow, 1 is person)
- When there is a person box, it does not spray even if there is a crow (`(person too)` appears). It stops for a person even at a low confidence of `PERSON_SCORE` (30), because spraying a person is worse than missing a crow
- While nothing is there, no messages come. It guards 24 hours a day, so it avoids needless traffic
- Instead, if no message comes for `CHECK_MS` (1 minute), `check_camera()` checks that the camera can see. With `AT+INVOKE=1,0,1` (once, sent even if unchanged), one result comes back even when nothing is there. When it does, the Pico switches back to guarding. If nothing comes within 3 seconds, or `"code"` is not 0 (no picture could be taken), it prints `AI camera cannot see. Check the ribbon cable` and checks again every 10 seconds
- When its power goes off, the AI camera forgets the command. When the Pico gets no I2C answer it prints `Lost the AI camera`, and when the answer comes back it starts with a check
- `shoot()` starts the pump while pointing the head, and opens the valve 0.3 seconds later, once the pressure is up. It swings left and right by `SWEEP` (4 degrees) while spraying, so that a slightly wrong aim still hits somewhere. After spraying it rests for `REST_MS` (10 seconds)
- `tud_mounted()` tells whether it is connected to a PC over USB. While it is, it never starts guarding by itself, so no water comes out next to the PC while you are testing at your desk
- `watchdog_enable(DOG_MS, true)` restarts the Pico if `watchdog_update()` does not come for 3 seconds (`DOG_MS`), treating it as hung (the watchdog, chapter 17). Left on the balcony, it does not stay stopped
- Lines to keep in the record are printed with `note()` instead of `printf`. The same line also appears in Serial Monitor. Lines only for lining up the aim, such as `Aim: …` and `aim …`, stay as `printf`
- `keep_log()` prints the `running …` line once a minute and writes the kept lines to the microSD. Before spraying, `log_write()` also writes them first
- `Doing d("spraying")` is a mark that remembers what it is doing now. If it hangs inside it, `It hung, so it restarted (spraying)` appears after the restart
- I2C with the AI camera gives up if there is no answer within 50ms (`i2c_write_timeout_us`), so it does not stop waiting for an answer when a wire is bad. The number of failures appears as `I2C failures` in the once-a-minute line
- When a line starting with `T` (`TIME …`) comes, it sets the clock ("Setting the clock")

Once it is written, first check the connection. Open Serial Monitor and show the camera a printed crow photo. If something like `crow x 52 y 47 confidence 82` appears, everything from the AI camera to the Pico is connected.

### Measuring where the water hits

[role:both]

Measure where in the picture the crow appears when the water hits it (`TX`, `TY`). The AI camera takes the picture at 240×240 and gives the crow's position in those dots (it shrinks it to 192×192 only for recognising). The middle is (120, 120). Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with it, so the crow appears a little below the middle of the picture.

1. Put the **crow board** you made in "Checking distance and darkness" where crows often perch (the handrail, for example)
2. Plug the AC adapter into the socket and connect USB to the PC. Open Serial Monitor
3. Point the nozzle at the printed crow with `a` `d` (left/right) and `w` `s` (up/down). Pressing `f` sprays for just 0.3 seconds, so adjust until it hits the crow
4. When it hits, note down the x and y of the `crow x 122 y 151` shown at that moment
5. Write those numbers into `TX` and `TY` in the program, and write it to the Pico again
6. Start guarding with `g` and move the printed crow a little. If the head turns to the crow and the water hits it, you are done

```cpp
const int TX = 122, TY = 151;       // example of the numbers you noted down
```

#### Reading Serial Monitor

```text
Restarted (an upload, or a program error)
Aim: a d left/right, w s up/down (capitals = 5 degrees), f water, g guard
crow x 65 y 59 confidence 82        ← printed crow put in place
aim pan 96 tilt 84
crow x 122 y 151 confidence 85      ← f hit it. Put this x and y into TX and TY
Guarding
crow x 188 y 112 confidence 74
follow pan 83 tilt 94 (gap x 66 y -39)
follow pan 80 tilt 96 (gap x 26 y -15)
spray pan 80 tilt 96
crow x 126 y 88 confidence 71 (person too)
```

| What appears | Cause and fix |
| --- | --- |
| `AI camera not found` again and again | Check whether SDA (pin 16) and SCL (pin 17) are swapped, the GND, and the AI camera's 5V (red wire). With the AC adapter unplugged, the AI camera has no power. Make sure you are using the XIAO holes, not the Grove socket |
| Nothing appears (even when you show it a crow) | There is no model in the AI camera. Connect it to the PC, run `python3 view.py` and check that a box appears round a crow. If not, write the model again with `flash_model.py` (Step 9 of "Training and putting it in the AI camera") |
| `Lost the AI camera` | The AI camera's 5V or GND wire came out. Put it back in: `AI camera is back (12 s)` appears with how long it was gone, and it goes back to guarding by itself |
| `AI camera cannot see. Check the ribbon cable` | The camera's ribbon cable came out or is upside down. Unplug the AC adapter, reseat the ribbon cable, then plug the adapter back in (the AI camera looks for its camera at power-on). When fixed, `AI camera can see again (… s)` appears |
| `Cannot read the microSD (trying again every minute)` | No card is in. Nothing is recorded, but guarding works as before ("Checking the microSD") |
| `crow …` appears but the confidence is always low | Not enough training photos. Add photos taken on the balcony and train again ("Adding photos it missed") |
| People are shown as `crow` too | The class numbers of `crow` and `person` are swapped. Look at `names` in `data/data.yaml` and fix `CROW` and `PERSON` |
| `follow …` appears many times and the head swings back and forth | It moves too far each time. Make `GAIN` smaller (0.4, for example) |
| The head turns away from the crow | Check that `a` turns it left and `w` turns it up. If not, change `PAN_FLIP` or `TILT_FLIP`. If they are right, the camera is upside down. Connect it to the PC and, watching the `python3 view.py` window, refit it so the picture is the right way up |
| `Could not line up` appears often | The crow is outside the head's range (`PAN_MIN` and the others). Turn the pipe beside the handrail so the box faces the perch and it is inside the range |
| `Lost the crow (no crow)` appears often | The picture is blurred after the head moves. Make `SETTLE_MS` larger (500, for example) |
| Every time the head turns, `crow …` and `Lost the crow` appear with nothing there | The head is still shaking after it looks around. Make `TURN_MS` larger (1000, for example). Also check that the clamp and the pipe saddles are not loose |
| The water passes above or below the crow | The crow is at a different distance from when you lined it up (the further, the more the water drops). Line it up again where crows often perch |
| Turning the head pulls the wires | Make the loop behind the pan-tilt bigger |

### Leaving it on guard

[role:both]

When you have lined up the aim, press `g` to start guarding. When it runs on the AC adapter alone without the PC, it starts guarding by itself 10 seconds after switching on (the Pico's power comes from the step-down module through the 1N5819 diode into VSYS). What it found and when it sprayed are kept in `CROW.CSV` on the microSD ("Reading the record"). If you let it guard while connected to a PC by USB, they can also go straight into the database. See [Chapter 11 of the Database Textbook](https://yusuke1090.github.io/textbooks/?b=db#ch=10) (a program on the PC sends `g`).

```text
Guarding
crow x 188 y 112 confidence 74
follow pan 83 tilt 94 (gap x 66 y -39)
spray pan 80 tilt 96
water off, lowest 5V 4.71V
running, lowest 5V 4.71V, I2C failures 0, dropped messages 0, results 3, guarding
```

| What appears | Cause and fix |
| --- | --- |
| `spray` appears when nothing is there | It is taking something that is not a crow (a black bag, another bird) as `crow`. Make `SCORE` bigger (70, for example). Add photos of that thing to the training data and train again |
| No `crow …` appears when a crow comes | It is far away and small, or dark. Make `SCORE` smaller (50, for example). Add crow photos taken on the balcony and train again ("Adding photos it missed") |
| `It hung, so it restarted (…)` appears | The Pico stopped for more than 3 seconds and the watchdog restarted it. The brackets say what it was doing. If it is `talking to the AI camera`, check that the AI camera's wires (pins 16, 17 and 38) have not worked loose |

### Measuring the energy used

[role:hw]

Where there is no mains socket, it runs on a solar panel and a battery. To choose their size, measure the energy it uses in a day (**Wh**: watts × hours). Put a **DC watt meter**, which keeps adding up the energy, between the AC adapter and the unit. If you will only ever use a mains socket, you can skip this.

![How to connect the watt meter](images/en/watt-wiring.svg)

1. Unplug the AC adapter from the socket, and unplug the Pico's USB too (if power also comes in by USB, the reading is too low)
2. Fix the meter's red SOURCE wire to + and the black one to − on the new DC jack. Fix the red LOAD wire to + and the black one to − on the DC plug. If the wires are too thick to fit, cut away a few of the fine strands at the end
3. Put the AC adapter's plug into the new jack, and the plug on the LOAD side into the unit's DC jack
4. Put the printed crow away and plug the adapter into the socket. The screen shows about 12 V, and 10 seconds later it starts guarding
5. Leave it running for 3 hours and read the **Wh** figure. Multiply by **8** for a full day of guarding

| Wh in 3 hours | In a day | What it means |
| --- | --- | --- |
| Up to 7.5 | Up to 60 Wh | A 50 W panel and a 12 V 20 Ah battery are enough |
| 7.5–12 | 60–100 Wh | Use a 100 W panel |
| More than 12 | More than 100 Wh | Too much. Unplug both servo connectors and measure again. If it drops a lot, cut the servos' power while the head is still |
| Stays at 0.0 | — | SOURCE and LOAD are the wrong way round. Unplug at once and swap them |

- This does not include spraying. Even 100 sprays a day with a 60 W pump that reaches 10 m use only about 5 Wh
- The panel and battery sizes in the table are calculated from 19 years of sunlight data for Kyoto, Maizuru, Niigata and Obihiro (panel facing south at 60°, without shade or snow). They have not been checked with real parts yet

### When you want to change things

| What you want to change | What to edit |
| --- | --- |
| How long it sprays and rests | `SHOT_MS` and `REST_MS` (milliseconds) |
| How far the head may turn | `PAN_MIN`, `PAN_MAX`, `TILT_MIN`, `TILT_MAX` (degrees). Narrow them so water does not go to the flat below or next door |
| How wide it hits | Make `SWEEP` bigger (8, for example) |
| Spraying further | Use a nozzle with a smaller hole. Change to a stronger diaphragm pump for sprayers (0.5 MPa or more) and an AC adapter that can give its current |
| How sure it must be that it is a crow | `SCORE` (for stopping for a person, `PERSON_SCORE`) |
| How fast it looks around | `LOOK_MS` (milliseconds) |
| Keep another line in the record | Change that line's `printf` to `note` |

## Fixing it to the balcony handrail

[role:hw]

![How to fix it to the handrail (seen from the side)](images/en/mount.svg)

Once everything works indoors, make the boxes waterproof and fix it to the handrail. There are three boxes: the Pico box, the head box (AI camera) hanging below it, and the water box on the floor (pump and valve). The Pico box is also the roof over the pan-tilt. Drill the Pico box and the water box while they are empty, pour water on them, and put the parts in only after you have checked that they stay dry.

### Making holes in the boxes

Use the Pico box with its lid on top. Rain collects on the lid, so make no holes there. Make holes only in the bottom, where no rain falls, and in the back.

Pico box:

1. In the bottom, 2 cm from the back, make four 16 mm holes in a row, 3 cm apart, with the step drill. Fit PG9 cable glands with the rubber ring outside the box, and tighten the nuts from inside
2. Take the pan-tilt off the board, hold its base against the middle of the bottom and drill four 4.5 mm holes to match its holes. Fix it with 4 M4 screws so that the servo's axis points down. Put a rubber washer on the outside of the box, and a wide washer and a nut on the inside. Put silicone sealant round the holes before tightening
3. Hold the 2 pipe saddles against the back, in the middle left to right and 3.5 cm apart up and down, and drill four 4.5 mm holes. Put the top end of the pipe through them and fix them with 4 M4 screws in the same way as step 2
4. Shake the box by hand, and if the back bends, put an aluminium plate on the inside and tighten it again

Water box:

1. Make a 34 mm hole high on one side and fit the PF conduit connector
2. On the opposite side, make a 16 mm hole for the 12 V cable (PG9) and a 22 mm hole for the tube to the bottle (PG16), and fit the glands
3. Make one 5 mm drain hole in a corner of the bottom. Even if a tube comes off, water does not collect
4. The pump and valve go in later, raised about 1 cm off the bottom (on rubber feet or plastic spacers)

### Pouring water on it to check

1. Pass the cables and tubes you will use through the glands and tighten them. Wrap the two servo cables in self-fusing tape to make one round cable before passing them through. Fill any hole you are not using yet with a short piece of cable
2. Spread tissue paper inside the box and close the lid, tightening the screws a little at a time in diagonal order
3. Pour water on it from a watering can, from above and from the sides, for about 5 minutes. Keep the Pico box the way it will be used (lid on top), and splash a little from below too. If you used sealant, wait a day until it has set
4. Wipe the outside dry before opening it. If the tissue is dry, it passes

| Where it is wet | Cause and fix |
| --- | --- |
| Round the lid | The gasket is out of its groove, or dirt is caught in it. Wipe it, refit it and tighten the screws in diagonal order |
| Below a gland | The gland is not tight enough, or the cable is too thin. Wrap the cable in self-fusing tape to make it thicker and tighten again |
| At the screws in the bottom, back or lid | The rubber washer is missing, or the sealant has a gap. Take it off and seal it again |

IP65 means it stands up to rain and spray. It does not stand up to being put under water or to a pressure washer. Nobody guarantees that a box you have drilled is still IP65, so always pour water on it and check for yourself. Even with the Pico box as a roof, rain reaches the pan-tilt and the head box on windy days, so check the head box in the same way.

### Putting the parts in and fixing it to the handrail

1. Put the pump and valve in the water box, solder them to the 4-core cable and cover the joints with heat-shrink tubing. Red and black are the pump's + and −, white and green are the valve
2. Push the PF conduit into the water box's connector, and pass three things up through it: the tube, the 4-core cable and the 12 V cable. The 12 V cable enters through the gland on the opposite side of the water box
3. Fix the breadboard, step-down module and MOSFET modules to the bottom of the Pico box with double-sided tape (the breadboard towards the front), and put in 2 packets of desiccant. Fix the microSD slot where you can pull the card out once the lid is open. Pass the cables up through the glands before connecting them: from the left, seen from the front, the 12 V, the pump and valve (4-core), the AI camera (4-core) and the two servo cables. Fit the DC plug to the end of the 12 V cable and push it into the DC jack inside the box. Tighten all the glands and the lid
4. Grip the handrail with one jaw of the double clamp, and the box's pipe, upright, with the other. Set the bottom of the box about 25 cm above the handrail. Turn the head by hand all the way left, right, up and down, and check that it does not hit the handrail or the pipe. Turn the pipe so the camera and nozzle face **into your own balcony** (where crows come), and tighten the clamp
5. Fit the 2 safety wires: one between the handrail and a saddle on the box, the other between a screw of the pan-tilt base and the bracket at the head (just loose enough for the head to move)
6. Put the water box at the foot of the handrail, stand the PF conduit along an upright bar and fix it with 3 cable ties. Run the top of the conduit up the handrail side of the pipe (away from the pan-tilt, so the head does not hit it) to just below the box, tie it to the pipe, and wrap it in self-fusing tape to close it. The cables that come out go straight up into the glands from below, so water running along them does not get into the box. Only the tube and cable to the pan-tilt head keep a loose loop, for the head's movement
7. Fit the DC jack to the indoor end of the 12 V cable and plug the AC adapter into it (match + and − with the plug at the box). Keep the adapter and the 100 V socket indoors, so that only the 12 V cable goes outside

- Spray water only inside your own balcony. Narrow the head's range with `PAN_MIN` and the others so water does not go to the flat below, next door or the street
- At night and while you are out, unplug it to stop it. Before a typhoon, and on nights when it freezes, drain the pump and valve and bring everything indoors (a frozen pump or valve cracks)
- To line up the aim again, change the program or set the clock, pick a day without rain, lift the Pico box's lid and connect USB to the Pico. Let the cable out at the side and tighten the lid lightly. When you finish, unplug the cable and tighten the lid as before
- Once a month, open the boxes, check that they are dry inside and change the desiccant. Wipe the water marks off the clear lid too. Copy `CROW.CSV` from the microSD and read it ("Reading the record"), and set the clock
- In blocks of flats, check the building rules on whether you may attach things to the handrail
- You must not hurt or catch crows (Japan's Wildlife Protection and Hunting Management Act). This device is for startling them with water and keeping them away

## Turning it into a product

The shape in this appendix is for checking how it works on your own balcony. To sell it for cattle barns, change these parts.

| Part | Who | This appendix | Product |
| --- | --- | --- | --- |
| Mounting | [role:hw] | The box is on a pipe beside the handrail, and the head hangs below it | Hangs from a barn's beam in the same way, head down (on a post, from an arm that sticks out). The brackets are U-bolts or similar, and one person can fit it from a stepladder |
| Look | [role:hw] | The pan-tilt servos and tube are outside | The pan-tilt also goes inside one cover below the box. Only two things come out: the power cable and the hose |
| Wires and hose | [role:hw] | Gathered into one PF conduit, fixed to the handrail with cable ties | Cows chew them and catch their necks and horns on them, so gather them into one metal or rigid plastic pipe and fix it flat against the post with brackets. Leave no hanging loops. The pan-tilt's wires run only inside the cover |
| Camera | [role:both] | One camera on the pan-tilt head (while the head is turned, it cannot see elsewhere) | Choose the lens from the 10 m number in "Checking distance and darkness". If you also want to see while the head is turned, add a fixed camera that watches the whole area and aim with the head camera. If the added camera is also an AI camera, connect it to the Pico's other I2C (i2c1). With a wide-angle lens (160°), the 192×192-dot picture shows a crow 10 m away as only about 4 dots, so it cannot find it. The head camera's cable bends every time the head turns, so limit how far it turns and give the cable a loose loop |
| Head case | [role:hw] | A waterproof box with a clear lid (IP65) | The window comes off for wiping, and is glass or a hard-coated sheet that does not scratch easily. The cable leaves downwards through a cable gland, and there is a vent. A small heater along the window's edge keeps frost off on cold mornings |
| Pan-tilt | [role:hw] | DS3218 waterproof servos | Stepper motors with quiet drivers. Little wears out, and they are less likely to startle cows (waterproof servos wear out their gears) |
| Water | [role:hw] | PET bottle, pump and valve (can also try tap water) | Works with either a water supply or a tank. The unit always sprays through a solenoid valve, and a water supply connects straight to it (no pump, so it lasts longer). Where there is no water supply, a tank-and-pump set connects in its place (the pump runs only when spraying). The program is the same for both. In the cold, the pipes wait empty and fill only to spray (a valve box by the faucet holds a main valve and a drain valve, so a split hose does not keep spilling). On very cold mornings it does not spray (water that lands would freeze and make cows slip). A rotary joint where the head turns, so the hose does not crack from bending |
| Power | [role:hw] | A 12 V cable from an AC adapter indoors | A PSE-marked AC adapter where there is a mains socket (100 V), or a solar panel and battery where there is not. The unit runs on the same 12 V either way. Keep the adapter or battery out of the cows' reach, with the fuse at that end. Charging below 0 °C damages the battery, so choose a lithium iron phosphate one with protection that stops charging in the cold. After a run of cloudy or snowy days, the battery can also be taken off and charged at home |
| Circuit | [role:hw] | Breadboard | One circuit board (drawn in KiCad), with a fuse, protection against wiring the power backwards, and waterproof connectors. A vent in the box (against condensation) and a coating on the board (against rust) |
| Setting the aim | [role:sw] | PC Serial Monitor | A phone screen or buttons |
| What you can see | [role:both] | Serial Monitor | A lamp showing whether it is working (green, red), and a button to press for "stop for 1 hour" when working nearby |
| AI | [role:sw] | Grove Vision AI V2 | The same kind of board with an NPU. The product does not need to record video, so it costs about 20,000 yen less per unit than using a Raspberry Pi 5. Also compare how many years each can be bought. The trained YOLOX is Apache-2.0, so put YOLOX's licence text in the user manual. The training photos are published on Roboflow (CC BY 4.0), so put their credits (`data/credits.txt`) in the user manual |
| Recording video | [role:sw] | None (with a PC connected by USB, only the log of crows found and water sprayed is kept) | None in the product either. Only during the trials before selling, an ordinary waterproof security camera stands nearby and records, so you can count missed crows and how well it works. The Pico keeps its own log on a microSD card |

In a barn, dust and cobwebs dirty the camera window, ammonia rusts metal, pressure washers spray water on it, and cows lick and chew things. Make the window removable so it can be wiped, use stainless steel screws, and mount it out of the cows' reach.

Even when making it cheaper, do not cut the fuse, the PSE-marked power supply, the waterproofing or the Pico's safety stops (the head's range and how long it sprays). They protect cows, people and against fire. Nor do you cut things like the vent against condensation or the hose's rotary joint, which cost a few hundred yen and add years of life.

## Summary

- The Grove Vision AI V2, in a waterproof box with a clear lid fitted to the pan-tilt head, sends the Pico the boxes of the crows and people it has learned, over I2C. It sprays only when there is a crow and no person
- The pan-tilt is two servos (GP6, GP7). A 0.5–2.5 ms pulse every 20 ms sets the angle
- The camera moves with the head, so it moves the head until the crow is at the place in the picture where the water hits (`TX`, `TY`), and then sprays
- The pump and the valve are 12 V. MOSFET modules (GP22 and GP26) switch them on and off, each with a 1N4007 diode across it. The pump starts first, and the valve opens 0.3 seconds later. The 5 V for the servos, AI camera and Pico is made from 12 V with a 5 A step-down module
- Connect the AI camera to the Pico with the SDA and SCL on the XIAO holes (3.3 V), not the Grove socket (5 V)
- It stands outdoors, so hang the pan-tilt below the Pico box, which is its roof, and also use waterproof boxes (IP65), cable glands and waterproof servos, and gather the wires and hose into one conduit. After drilling, pour water on the boxes and check them before putting the parts in
- The lines printed to Serial Monitor are also written to a microSD (SPI, GP16–19). The once-a-minute `running` line, why it started and the lowest 5V (GP27) show on a PC when and why it broke off. The time is sent from a PC
- Spray only inside your own balcony, and limit the head's range in the program
- To make it a product, change to brackets for barn posts, one cover, a long-lasting pan-tilt (stepper motors), a solenoid valve that works with a water supply or a tank, power from a mains socket or the sun, a box that does not collect condensation, a circuit board and setting the aim from a phone. Keep the NPU board for the AI to lower the cost

## Exercises

```quiz
Q: Of a servo's three wires, which colour goes to a Pico GP?
A: orange | Orange
E: Orange is the signal. Red is 5 V (+) and brown is GND (−); the 5 V comes from the step-down module.

Q: Every how many milliseconds is the pulse that sets a servo's angle sent?
A: 20 | 20ms | 20 ms
E: A 0.5–2.5 ms pulse every 20 ms sets 0–180 degrees by its length. `pwm_set_wrap(slice, 19999)` gives the 20 ms.

Q: To how many volts do you set the step-down module's output before connecting the servos?
A: 5 | 5V | 5.0V | 5.0
E: Before setting, it may give nearly 12 V, which breaks the servos and the Pico. Turn the small screw while measuring with the multimeter.

Q: When spraying, which do you start first, the pump or the valve?
A: pump | the pump
E: Run the pump, and after 0.3 seconds, once the pressure is up, open the valve. When stopping, closing the valve first cuts the water off cleanly. On tap water there is no pump, and the valve alone works the same way.

Q: What is the AI camera's (Grove Vision AI V2) I2C address in hexadecimal?
A: 0x62 | 62
E: The Pico sends AT+… commands to 0x62 and receives the box messages.

Q: How many dots wide is the picture the AI camera uses for recognising?
A: 192 | 192 dots
E: It is 192×192 dots. Because it is small, a crow 10 m away is only about 15 dots long with a 62° lens. That is why you measure how far away it can find a crow before fitting it to the pan-tilt.

Q: When the water hits the crow, does the crow appear above or below the middle of the picture?
A: below | Below | below the middle
E: Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with the nozzle, so the crow appears a little below the middle of the picture. That is why `TY` is larger than 120.

Q: At how many volts do the SDA and SCL of the AI camera's Grove 4-wire socket work?
A: 5V | 5 | 5 V
E: The Grove socket's SDA and SCL work at 5 V. Pico pins take only up to 3.3 V, so connect to the SDA and SCL on the XIAO holes (3.3 V).

Q: On guard, which of the XIAO holes does the AI camera's power go into?
A: 5V | the 5V hole | 5V hole
E: The red wire brings 5 V from inside the box to the "5V" hole. USB-C is used only when you connect to the PC to send the model or measure distance.

Q: The 5V is halved with two 10 kΩ resistors and goes into GP27. When the 5V is 4.8V, how many V is GP27?
A: 2.4 | 2.4V
E: Half, 2.4V. The Pico's ADC can measure only up to 3.3V, so it is halved before it goes in, and the program doubles it back. If the resistor to the − rail comes out, GP27 gets nearly the full 5V, so take care.

Q: To put the time on the record, what word does the line sent from the PC to the Pico start with?
A: TIME | time
E: Send it as `TIME 2027-03-10 06:00:00`. The Pico has no clock that keeps going when the power is off, so after a power cut there is no time until you send it again.

Q: Do you make the holes for the cables (cable glands) in the lid or in the bottom of the Pico box?
A: bottom | the bottom | in the bottom
E: Rain collects on the lid, so make them in the bottom, where no rain falls. If a cable hangs below the gland once before it goes in, water running along it does not get into the box.

Q: After 3 hours of guarding, the watt meter shows 6 Wh. How many Wh is that in a day?
A: 48 | 48Wh | 48 Wh
E: A day is 8 times 3 hours, so 6 × 8 = 48 Wh. Up to 60 Wh, a 50 W panel and a 12 V 20 Ah battery are enough by calculation.
```
