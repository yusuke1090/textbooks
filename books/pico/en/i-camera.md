# Appendix H. Building a crow-chasing system

[roles]

![Large-billed crow (Osaka)](images/h-crow.jpg)

Build a device that recognises crows with an AI camera, points a nozzle at them and sprays water to chase them away. No PC or Raspberry Pi is needed: it runs on the AI camera and the Pico alone. First, try it fixed to the handrail of your own balcony. It is only water, so it does not hurt the crows, or any cows or people nearby.

The AI camera (Grove Vision AI V2) learns crows and people, so it sprays only crows, and not while a person is in view. You build it in this order: the pan-tilt and water, then the AI camera, then aiming at crows. The pan-tilt and water can be checked without the AI camera.

## The overall shape

![The finished system in 3D (tap a part for its name and size, 🧩 Exploded to spread out the inside, ▶ Play to watch it spray)](3d/crow.html?en)

```text
AI camera          recognises crows and people and gives their place in the picture (in a case, fitted to the pan-tilt head)
   │ I2C (2 wires)
   ▼
Pico               moves the head until the crow is where the water hits in the picture, then sprays
   ├─ 2 servos           point the nozzle left/right and up/down
   ├─ MOSFET module      runs the 12 V pump to build water pressure (not needed on tap water)
   └─ MOSFET module      opens the 12 V solenoid valve to spray water
```

The Pico alone cannot run an AI that recognises crows (it has only 264 KB of memory). So an AI camera, whose microcontroller has a chip for AI (an NPU), does the recognising, and the Pico just aims and sprays.

It stands outdoors, so even the prototype is built to take rain. The Pico box sits at the top, and the pan-tilt, camera and nozzle hang upside down below it, so the box is their roof. A roof does not stop rain from the side, splashes or condensation, though, so the boards, camera and pump go in boxes with a rubber gasket (IP65), the servos are waterproof ones, and the wires and hose are gathered into one protective conduit.

## Building it as two people

If you split it into hardware (circuit and body) and software (AI and programs), two people can work at the same time. Each section and thing to buy is marked with who does it. On the textbook site, the buttons at the top show only the hardware or software part.

| Who | What they make | What they buy |
| --- | --- | --- |
| [role:hw] | The pan-tilt and water circuit, the AI camera's wiring and head case, waterproofing, fixing it to the handrail | Everything in What you need, plus the pin headers, jumper wires and head case from the AI camera's list |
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
| [buy:grove-ai] | Grove Vision AI Module V2 | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=Grove+Vision+AI+Module+V2) · [AliExpress](https://www.aliexpress.com/w/wholesale-grove-vision-ai-v2.html) | Seeed's AI camera board (camera sold separately). About 2,500–3,500 yen (Switch Science and others) |
| [buy:ov5647] | OV5647-62 FOV camera (for Raspberry Pi) | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=OV5647+%E3%82%AB%E3%83%A1%E3%83%A9+%E3%83%A9%E3%82%BA%E3%83%91%E3%82%A4+62%E5%BA%A6) · [AliExpress](https://www.aliexpress.com/w/wholesale-ov5647-62-fov-camera.html) | A camera joined by a ribbon cable. About 8 dollars from Seeed |
| [buy:header] | Pin headers (1 row, 7 pins) | 2 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%94%E3%83%B3%E3%83%98%E3%83%83%E3%83%80+1%E5%88%97+2.54mm) · [AliExpress](https://www.aliexpress.com/w/wholesale-pin-header-2.54mm-single-row.html) | Solder them into the AI camera's XIAO holes |
| [buy:usbc] | USB-C cable (one that carries data) | 1 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=USB-C+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB+%E3%83%87%E3%83%BC%E3%82%BF%E8%BB%A2%E9%80%81) · [AliExpress](https://www.aliexpress.com/w/wholesale-usb-c-data-cable.html) | Only for connecting to the PC (sending the model, measuring distance). On guard, the power comes from the 5 V inside the box, so no charger is needed |
| [buy:jumper-mf] | Male–female jumper wires | 4 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9) · [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female.html) | Cut them in half and fit them to the two ends of the 4-core cable (female at the AI camera, male at the Pico) |
| [buy:headcase-ip65] | Small waterproof box with a clear lid (**IP65**, about 6.3×5.8×3.5 cm) | 1 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+%E9%80%8F%E6%98%8E+63x58x35) · [AliExpress](https://www.aliexpress.com/w/wholesale-clear-cover-waterproof-box-63x58x35.html) | Holds the AI board and camera, fitted to the pan-tilt head. The camera looks through the clear lid, so no lens hole is needed. About 500–1,000 yen |

### Getting the AI camera ready

[role:sw]

1. Lift the black latch of the AI camera's ribbon socket, push the camera's ribbon cable all the way in with the gold side facing the board, and close the latch
2. Solder the pin headers into the XIAO holes on the back of the board (2 rows of 7) (Chapter 2). Use the printing beside the holes to find **D4 (SDA), D5 (SCL), GND and 5V** (5V is at the end of a row, next to GND)
3. Connect it to the PC with USB-C and open [SenseCraft AI](https://sensecraft.seeed.cc/ai/) in Chrome. Choose **Grove Vision AI V2**, press **Connect** and choose the port that appears
4. Choose a ready-made model (such as **Person Detection**, which finds people) and send it. Wait 1–2 minutes without closing the page
5. If the camera's picture appears on the right and a box appears around you, it worked

Do not use the Grove 4-wire socket. Its SDA and SCL work at 5 V, and connecting them to Pico pins can damage the Pico. The SDA and SCL on the XIAO holes are 3.3 V.

### Getting crow photos ready

[role:sw]

You make a model that finds only crows by training it yourself. For the training photos, use photos with boxes round the crows that are published on [Roboflow Universe](https://universe.roboflow.com/search?q=crow). Collect and box photos yourself only when the published ones are not enough ("Adding photos it missed").

| Dataset | Photos | What is in them |
| --- | --- | --- |
| [Crow](https://universe.roboflow.com/crowshooter/crow-d1qz0) (CrowShooter) | 961 | Crows perched in trees and the like |
| [Crow counter v2](https://universe.roboflow.com/workspace-zuexi/crow-counter-v2) | 2,593 | Small, distant crows flying in the sky |
| [Crow Detection](https://universe.roboflow.com/codingfdefense/crow-detection-fn08n) (codingFdefense) | 752 | Crows, pigeons and sparrows |
| [People Detection](https://universe.roboflow.com/leo-ueno/people-detection-o4rdr) | 7,261 | People (and cars and other things) |

The photo counts are from December 2026. Photos of pigeons and sparrows go in so that it does not take birds that are not crows as `crow` (their boxes are removed, and they are learnt as photos with no crow). People are learnt so that it does not spray when someone is there.

All four are **CC BY 4.0**. If you show the makers' names and links, you can use them in a product too.

1. Make a [Roboflow](https://app.roboflow.com/) account (free)
2. Open a link in the table, choose the newest version on the **Dataset** tab and press **Download Dataset**
3. Choose **YOLOv8** as the format, choose **Download zip to computer** and press **Continue**. A zip with a name like `Crow.v1i.yolov8.zip` arrives in your downloads folder
4. Move the four zips to `~/dev/crow-model/datasets` (make the folder)

Leave the zips as they are, without unpacking them.

### Training and putting it in the AI camera

[role:sw]

Seeed's steps (November 2026) use YOLOv8 from ultralytics 8.2.8. Run this version on Python 3.11.

The training tools are installed with exact versions, so they go into an environment separate from the PC's own Python (a virtual environment). First install uv, a tool that can choose the Python version (once only).

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env          # make uv usable in the terminal that is already open
```

If `uv --version` shows `uv` and a version number, it worked.

1. Make a Python 3.11 environment and install the training tools

```bash
cd ~/dev/crow-model
uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install ultralytics==8.2.8 "torch<2.6" "torchvision<0.21" ethos-u-vela
```

2. Make the `make_data.py` below in `~/dev/crow-model` and type `python3 make_data.py datasets/*.zip`. It brings the photos and boxes in the zips into two classes, `crow` (0) and `person` (1), and puts them in `data`

```python
# make_data.py  ― usage: python3 make_data.py datasets/*.zip
import ast
import random
import re
import shutil
import sys
import zipfile
from pathlib import Path

CLASSES = {                         # class name in a dataset → class number for training
    "crow": 0, "crows": 0,
    "person": 1, "persons": 1, "people": 1, "human": 1, "pedestrian": 1, "pedestrians": 1,
}
MAX = 2000                          # photos to use from one zip (more makes training longer)
OUT = Path("data")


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
credits, count = [], {"train": 0, "val": 0}
for path in map(Path, sys.argv[1:]):
    with zipfile.ZipFile(path) as z:
        files = z.namelist()
        meta = next((n for n in files if n.endswith("data.yaml")), None)
        if meta:                                        # a Roboflow zip
            text = z.read(meta).decode()
            names = names_in(text)
            url = re.search(r"url:\s*(\S+)", text)
            lic = re.search(r"license:\s*(.+)", text)
            credits.append(f"{path.name}: {url[1] if url else '?'}  {lic[1].strip() if lic else '?'}")
        else:                                           # a Label Studio zip (your own photos)
            names = z.read(next(n for n in files if n.endswith("classes.txt"))).decode().splitlines()
        images = {(Path(n).parent.parent, Path(n).stem): n for n in files
                  if Path(n).parent.name == "images" and Path(n).suffix.lower() in (".jpg", ".jpeg", ".png")}
        labels = sorted(n for n in files if Path(n).parent.name == "labels" and n.endswith(".txt"))
        random.Random(0).shuffle(labels)
        used, boxes = 0, [0, 0]
        for n in labels:
            if used == MAX:
                break
            p = Path(n)
            image = images.get((p.parent.parent, p.stem))
            if image is None:
                continue
            rows = []
            for line in z.read(n).decode().splitlines():
                v = line.split()
                if len(v) < 5:
                    continue
                c = CLASSES.get(names[int(v[0])].strip().lower())  # drop boxes of unused classes (pigeons, cars…)
                if c is None:
                    continue
                if len(v) > 5:                          # turn a polygon into the box round it
                    x, y = [float(a) for a in v[1::2]], [float(a) for a in v[2::2]]
                    v[1:] = [(min(x) + max(x)) / 2, (min(y) + max(y)) / 2, max(x) - min(x), max(y) - min(y)]
                rows.append(f"{c} " + " ".join(f"{float(a):.6f}" for a in v[1:5]))
                boxes[c] += 1
            split = "val" if p.parent.parent.name in ("valid", "test") else "train"
            name = f"{path.stem}-{used}"
            for kind in ("images", "labels"):
                (OUT / split / kind).mkdir(parents=True, exist_ok=True)
            (OUT / split / "images" / (name + Path(image).suffix.lower())).write_bytes(z.read(image))
            (OUT / split / "labels" / (name + ".txt")).write_text("\n".join(rows) + "\n" if rows else "")
            used += 1
            count[split] += 1
    print(f"{path.name}: {used} photos ({boxes[0]} crow boxes, {boxes[1]} person boxes)")

(OUT / "data.yaml").write_text(f"path: {OUT.resolve()}\ntrain: train/images\nval: val/images\n"
                               "names:\n  0: crow\n  1: person\n")
(OUT / "credits.txt").write_text("\n".join(credits) + "\n")
print(f"Made data/data.yaml ({count['train']} for training, {count['val']} for checking)")
```

If it works, it shows the photos and boxes used from each zip (the numbers are examples).

```text
Crow.v1i.yolov8.zip: 1630 photos (2210 crow boxes, 0 person boxes)
Crow-counter-v2.v2i.yolov8.zip: 2000 photos (6532 crow boxes, 0 person boxes)
Crow-Detection.v3i.yolov8.zip: 1580 photos (1214 crow boxes, 0 person boxes)
People-Detection.v12i.yolov8.zip: 2000 photos (0 crow boxes, 5873 person boxes)
Made data/data.yaml (6421 for training, 789 for checking)
```

If a crow dataset shows `0 crow boxes`, its class name is not `crow`. Look at `names` in the `data.yaml` inside the zip and add that name to `CLASSES`.

| File made | When, and what it is |
| --- | --- |
| `data/train/images`, `data/train/labels` | Photos used for training and their boxes (one per line: class number, x and y of the box's centre, width, height) |
| `data/val/images`, `data/val/labels` | Photos and boxes for checking after training (Roboflow's valid and test) |
| `data/data.yaml` | Where the photos are and the class names. The training tools read it |
| `data/credits.txt` | Links and licences of the datasets used. For a product, put this in the user manual |

3. Train

```bash
yolo train detect model=yolov8n.pt data=data/data.yaml imgsz=192 epochs=100 device=cpu
```

`imgsz=192` is the size of the picture the AI camera looks at (192×192). Do not go above 240×240 on the AI camera. There are many photos, so on a CPU it can take a few hours. When it finishes, `runs/detect/train/weights/best.pt` appears.

4. Turn it into a form that runs on the AI camera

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

5. Connect to the AI camera on the SenseCraft AI page and press **Upload Custom AI Model**. Enter a name, the file (`…_vela.tflite`) and the classes (`0: crow`, `1: person`) and send it. Show the camera a crow photo: if a `crow` box appears, it worked

The published photos differ from the AI camera's photos in distance, brightness and look. Whether they are enough is measured in the next section, "Checking distance and darkness".

### Checking distance and darkness

[role:sw]

Before fitting it to the pan-tilt, measure how many metres away it can find a crow, using only the AI camera and the PC. You can do this even if the pan-tilt is not ready yet. This is where you find out whether this camera is good enough.

The picture the AI camera uses for recognising is small, 192×192 dots, so a distant crow appears very small (the figure below is drawn from a calculation).

![The farther the crow, the smaller it is in the picture](images/en/crow-size.svg)

1. Print a crow photo so that it is about **55 cm** from the tip of the beak to the tip of the tail (join two A3 sheets). Stick it on cardboard and cut out the crow shape. You use this board again in "Measuring where the water hits"
2. Take the AI camera and the PC to an open place (a car park, for example) and fix the AI camera on a stand. Put the board sideways **3 m** from the camera
3. Make the `ai_range.py` below in `~/dev/crow-model`. Close the SenseCraft AI page, leave the training environment (`deactivate`) and type `python3 ai_range.py 3m`
4. Move the board to 5 m, 7 m and 10 m and measure the same way (`python3 ai_range.py 5m` …)
5. Measure 5 m and 10 m around sunrise or sunset too (`python3 ai_range.py 5m-dawn` …). Crows come from early in the morning

```python
# ai_range.py  ― usage: python3 ai_range.py 10m (the last word goes into the printed line and the photo's name)
import base64
import json
import sys
import time

import serial                       # pyserial, installed with apt in Chapter 2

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
    average score 78, box size 29 wide × 17 high (dots)
10m: found in 6 of 20 pictures
    average score 63, box size 15 wide × 9 high (dots)
```

These numbers are examples. The first photo is kept with a name like `range-5m.jpg`, so check it for blur or washed-out parts too.

| Pictures found | What to do |
| --- | --- |
| 18 or more | That distance is fine |
| 10 to 17 | Add photos taken at that distance and train again ("Adding photos it missed") |
| 9 or fewer, and the box is up to about 16 dots wide | The crow is too small. If training again does not help, change to a narrower lens (there are OV5647 cameras with interchangeable lenses) |
| Fine in daytime, but 9 or fewer when dark | Add photos taken in the dark hours and train again ("Adding photos it missed"). If that does not help, guard only while it is light |
| `No result arrived` | There is no model in the AI camera, or the ribbon cable is loose |
| `could not open port /dev/ttyACM0` | The port name is different. Write the name shown by `ls /dev/ttyACM* /dev/ttyUSB*` into `PORT` |
| `Device or resource busy` | The SenseCraft AI page is open. Close it |
| `No module named 'serial'` | You are still in the training environment. Type `deactivate`, then run it |

For the balcony, go on once **5 m** gives 18 or more. The 10 m number is for choosing the lens of the product in a cowshed, so write it down. Remember that the board does not move, so it is easier to find than a real crow.

### Adding photos it missed

[role:sw]

When the published photos alone are not enough to find crows (far away, dark, or taking other things as crows), add photos taken with the AI camera and train again. Connect the AI camera to the PC with USB-C and close the SenseCraft AI page (only one program can use a port at a time).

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

Point it where crows come on the balcony and run it: photos pile up every 2 seconds with names like `photos/20261201-071502.jpg`. Collect about 100 photos with crows in them, at the distances and times it missed. Mix in photos of the things it got wrong (black bags, other birds) and photos of yourself.

| What appears | Cause and fix |
| --- | --- |
| `could not open port /dev/ttyACM0` | The port name is different. Write the name shown by `ls /dev/ttyACM* /dev/ttyUSB*` into `PORT` |
| `Device or resource busy` | The SenseCraft AI page is open. Close it |
| `No photo arrived` again and again | The AI camera's ribbon cable is loose. Push it back in and plug the USB-C in again |

1. Draw boxes. Open [Label Studio](https://labelstud.io/) with `uvx --python 3.11 label-studio start` (uv installs it in a separate environment and runs it; a page opens in the browser), make an Object Detection project and set the labels to `crow` and `person`. Import the photos and draw a box round each crow and person. Draw no box round the things it got wrong
2. Choose **YOLO** under **Export**, download it and put the zip as it is into `~/dev/crow-model/datasets`
3. Start again from step 2 of "Training and putting it in the AI camera" (`python3 make_data.py datasets/*.zip`). Your own photos go into training together with the published ones

### Fitting it to the pan-tilt head

[role:hw]

Put the AI camera (board and camera) in the waterproof box with a clear lid, and fit it right above the nozzle. The camera looks through the clear lid, so you do not make a lens hole. The only hole is the one for the cable.

1. Make a 16 mm hole low on the back of the box with the step drill, and fit a PG9 cable gland (rubber ring outside the box, nut inside)
2. Pour water on it while it is empty and check that the inside stays dry (see "Pouring water on it to check"). Put the AI camera in only after it passes
3. Cut 60 cm of the 4-core cable and pass it through the gland. Cut the 4 male–female wires in half, solder the female halves to the end inside the box and the male halves to the other end, and cover the joints with heat-shrink tubing. Colours: red is 5V, black is GND, white is SDA, green is SCL
4. Fix the AI camera board to the back of the box with double-sided tape. Fix the camera with foam double-sided tape, so far forward that the lens almost touches the clear lid (with a gap, reflections make the picture white). Push on the female ends as in the table in "Connecting it to the Pico", and put in 1 packet of desiccant
5. Check on the SenseCraft AI screen that the picture is not upside down and the edge of the lid is not in it. Then unplug USB-C and screw the lid down. Tighten the gland until the cable does not move when you pull it
6. Fix a piece of plastic along the top edge of the lid, sticking out about 2 cm, as a visor (fewer raindrops land in front of the lens)
7. With the pan-tilt still hanging upside down, stack these under the tilt servo's bracket: the rubber block (15 mm), the camera's box and the nozzle. Keep the camera's box the right way up, so the picture is the right way up. Pass 2 long cable ties through the holes in the bracket and strap everything together. Seen from the front, the lens and the nozzle should be on one vertical line (in the middle, left to right) and face the same way
8. Make a loose loop of the cable and tube behind the pan-tilt, and fix it to the base with a cable tie. Before turning the power on, slowly turn the head by hand all the way left, right, up and down, and check that nothing pulls and the box does not hit anything

### Connecting it to the Pico

[role:hw]

Connect the AI camera's 4-core cable to the breadboard.

![Wiring the AI camera to the Pico](images/en/ai-wiring.svg)

![Schematic of the AI camera and the Pico](images/en/ai-sch.svg)

| AI camera (XIAO holes) | Wire colour | Where to |
| --- | --- | --- |
| D4 (SDA) | White | Pico pin 16 (GP12) column |
| D5 (SCL) | Green | Pico pin 17 (GP13) column |
| GND | Black | Bottom − rail |
| 5V | Red | Bottom + rail (5 V) |

The AI camera takes its power from the same 5 V as the servos, so no USB-C cable has to go outside. The "5V" hole reaches the board's power through a diode, so the two supplies do not fight even while USB-C is connected to the PC.

Do not put the red wire in the Pico's 3V3 or the AI camera's 3V3 hole.

## Aiming at crows

Once the pan-tilt, water and AI camera are ready, replace the Pico program with the real one, measure where the water hits, and leave it on guard.

### The Pico program

[role:both]

Replace the contents of `crow.cpp` with this program and write it with **Compile → Run (USB)**. It is the "Checking the pan-tilt" program with the AI camera exchange and crow following added.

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
const uint PAN = 6, TILT = 7;       // servos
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
    }                                             // throw away earlier messages (from pictures before or while the head moved)
    rx_len = 0;                                   // throw away a half-arrived message too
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
        if (read_int(msg, "\"code\"") > 0) {          // the AI camera could not take a picture
            if (!blind) printf("AI camera cannot see. Check the ribbon cable\n");
            blind = true;
            checking = false;
            heard = get_absolute_time();
            continue;
        }
        if (read_int(msg, "\"type\"") != 1) continue; // a reply to a command, not a recognition result
        heard = get_absolute_time();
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
- While guarding, every `LOOK_MS` (3 seconds) it turns the head left, middle, right, middle to look around. Because the camera moves with the head, one camera can see a wide area. Pictures taken while the head turns are blurred, so after turning it waits `TURN_MS` (0.7 seconds), throws away the results that piled up with `watch()`, and starts recognising again from where it stopped
- With `AT+INVOKE=-1,1,1` in `watch()` the AI camera keeps recognising, and only when the result changes sends a message like `{"type": 1, "name": "INVOKE", … "boxes": [[95, 80, 30, 24, 87, 0]]}`. `-1` means "for ever", the middle `1` means "only when it changes", and the last `1` means "results only, no picture"
- The six numbers of a box are the middle x and y, width, height, confidence (0–100) and class number (0 is crow, 1 is person)
- When there is a person box, it does not spray even if there is a crow (`(person too)` appears). It stops for a person even at a low confidence of `PERSON_SCORE` (30), because spraying a person is worse than missing a crow
- While nothing is there, no messages come. It guards 24 hours a day, so it avoids needless traffic
- Instead, if no message comes for `CHECK_MS` (1 minute), `check_camera()` checks that the camera can see. With `AT+INVOKE=1,0,1` (once, sent even if unchanged), one result comes back even when nothing is there. When it does, the Pico switches back to guarding. If nothing comes within 3 seconds, or `"code"` is not 0 (no picture could be taken), it prints `AI camera cannot see. Check the ribbon cable` and checks again every 10 seconds
- When its power goes off, the AI camera forgets the command. When the Pico gets no I2C answer it prints `Lost the AI camera`, and when the answer comes back it starts with a check
- `shoot()` starts the pump while pointing the head, and opens the valve 0.3 seconds later, once the pressure is up. It swings left and right by `SWEEP` (4 degrees) while spraying, so that a slightly wrong aim still hits somewhere. After spraying it rests for `REST_MS` (10 seconds)
- `tud_mounted()` tells whether it is connected to a PC over USB. While it is, it never starts guarding by itself, so no water comes out next to the PC while you are testing at your desk
- `watchdog_enable(3000, true)` restarts the Pico if `watchdog_update()` does not come for 3 seconds, treating it as hung (the watchdog, chapter 17). Left on the balcony, it does not stay stopped

Once it is written, first check the connection. Open Serial Monitor and show the camera a printed crow photo. If something like `crow x 52 y 47 confidence 82` appears, everything from the AI camera to the Pico is connected.

### Measuring where the water hits

[role:both]

Measure where in the picture the crow appears when the water hits it (`TX`, `TY`). The picture is 192×192 dots and its middle is (96, 96). Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with it, so the crow appears a little below the middle of the picture.

1. Put the **crow board** you made in "Checking distance and darkness" where crows often perch (the handrail, for example)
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
| `AI camera not found` again and again | Check whether SDA (pin 16) and SCL (pin 17) are swapped, the GND, and the AI camera's 5V (red wire). With the AC adapter unplugged, the AI camera has no power. Make sure you are using the XIAO holes, not the Grove socket |
| Nothing appears (even when you show it a crow) | There is no model in the AI camera. Check on the SenseCraft AI page that a box appears round a crow |
| `Lost the AI camera` | The AI camera's 5V or GND wire came out. Put it back in: `AI camera is back` appears and it goes back to guarding by itself |
| `AI camera cannot see. Check the ribbon cable` | The camera's ribbon cable came out or is upside down. Unplug the AC adapter, reseat the ribbon cable, then plug the adapter back in (the AI camera looks for its camera at power-on). When fixed, `AI camera can see again` appears |
| `crow …` appears but the confidence is always low | Not enough training photos. Add photos taken on the balcony and train again ("Adding photos it missed") |
| People are shown as `crow` too | The class numbers of `crow` and `person` are swapped. Look at `names` in `data/data.yaml` and fix `CROW` and `PERSON` |
| `follow …` appears many times and the head swings back and forth | It moves too far each time. Make `GAIN` smaller (0.4, for example) |
| The head turns away from the crow | Check that `a` turns it left and `w` turns it up. If not, change `PAN_FLIP` or `TILT_FLIP`. If they are right, the camera is upside down. Refit it so the picture is the right way up on the SenseCraft AI screen |
| `Could not line up` appears often | The crow is outside the head's range (`PAN_MIN` and the others). Turn the pipe beside the handrail so the box faces the perch and it is inside the range |
| `Lost the crow` appears often | The picture is blurred after the head moves. Make `SETTLE_MS` larger (500, for example) |
| Every time the head turns, `crow …` and `Lost the crow` appear with nothing there | The head is still shaking after it looks around. Make `TURN_MS` larger (1000, for example). Also check that the clamp and the pipe saddles are not loose |
| The water passes above or below the crow | The crow is at a different distance from when you lined it up (the further, the more the water drops). Line it up again where crows often perch |
| Turning the head pulls the wires | Make the loop behind the pan-tilt bigger |

### Leaving it on guard

[role:both]

When you have lined up the aim, press `g` to start guarding. When it runs on the AC adapter alone without the PC, it starts guarding by itself 10 seconds after switching on (the Pico's power comes from the step-down module through the 1N5819 diode into VSYS). To keep a record of what it found and when it sprayed, let it guard while connected to a PC by USB. See [Chapter 11 of the Database Textbook](https://yusuke1090.github.io/textbooks/?b=db#ch=10) (a program on the PC sends `g`).

```text
Guarding
crow x 150 y 90 confidence 74
follow pan 83 tilt 94 (gap x 52 y -31)
spray pan 80 tilt 95
```

| What appears | Cause and fix |
| --- | --- |
| `spray` appears when nothing is there | It is taking something that is not a crow (a black bag, another bird) as `crow`. Make `SCORE` bigger (70, for example). Add photos of that thing to the training data and train again |
| No `crow …` appears when a crow comes | It is far away and small, or dark. Make `SCORE` smaller (50, for example). Add crow photos taken on the balcony and train again ("Adding photos it missed") |
| `It hung, so it restarted` appears | The Pico stopped for more than 3 seconds and the watchdog restarted it. Check that the AI camera's wires (pins 16, 17 and 38) have not worked loose |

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
3. Fix the breadboard, step-down module and MOSFET modules to the bottom of the Pico box with double-sided tape (the breadboard towards the front), and put in 2 packets of desiccant. Pass the cables up through the glands before connecting them: from the left, seen from the front, the 12 V, the pump and valve (4-core), the AI camera (4-core) and the two servo cables. Fit the DC plug to the end of the 12 V cable and push it into the DC jack inside the box. Tighten all the glands and the lid
4. Grip the handrail with one jaw of the double clamp, and the box's pipe, upright, with the other. Set the bottom of the box about 25 cm above the handrail. Turn the head by hand all the way left, right, up and down, and check that it does not hit the handrail or the pipe. Turn the pipe so the camera and nozzle face **into your own balcony** (where crows come), and tighten the clamp
5. Fit the 2 safety wires: one between the handrail and a saddle on the box, the other between a screw of the pan-tilt base and the bracket at the head (just loose enough for the head to move)
6. Put the water box at the foot of the handrail, stand the PF conduit along an upright bar and fix it with 3 cable ties. Run the top of the conduit up the handrail side of the pipe (away from the pan-tilt, so the head does not hit it) to just below the box, tie it to the pipe, and wrap it in self-fusing tape to close it. The cables that come out go straight up into the glands from below, so water running along them does not get into the box. Only the tube and cable to the pan-tilt head keep a loose loop, for the head's movement
7. Fit the DC jack to the indoor end of the 12 V cable and plug the AC adapter into it (match + and − with the plug at the box). Keep the adapter and the 100 V socket indoors, so that only the 12 V cable goes outside

- Spray water only inside your own balcony. Narrow the head's range with `PAN_MIN` and the others so water does not go to the flat below, next door or the street
- At night and while you are out, unplug it to stop it. Before a typhoon, and on nights when it freezes, drain the pump and valve and bring everything indoors (a frozen pump or valve cracks)
- To line up the aim again, change the program or keep the log, pick a day without rain, lift the Pico box's lid and connect USB to the Pico. Let the cable out at the side and tighten the lid lightly. When you finish, unplug the cable and tighten the lid as before
- Once a month, open the boxes, check that they are dry inside and change the desiccant. Wipe the water marks off the clear lid too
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
| AI | [role:sw] | Grove Vision AI V2 | The same kind of board with an NPU. The product does not need to record video, so it costs about 20,000 yen less per unit than using a Raspberry Pi 5. Also compare how many years each can be bought. The ultralytics YOLOv8 used for training is AGPL, so for a product either buy a licence or use another model whose licence fits. The training photos are published on Roboflow (CC BY 4.0), so put their credits (`data/credits.txt`) in the user manual |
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
E: Water drops more the further it flies, so the nozzle points a little above the crow. The camera points up with the nozzle, so the crow appears a little below the middle of the picture. That is why `TY` is larger than 96.

Q: At how many volts do the SDA and SCL of the AI camera's Grove 4-wire socket work?
A: 5V | 5 | 5 V
E: The Grove socket's SDA and SCL work at 5 V. Pico pins take only up to 3.3 V, so connect to the SDA and SCL on the XIAO holes (3.3 V).

Q: On guard, which of the XIAO holes does the AI camera's power go into?
A: 5V | the 5V hole | 5V hole
E: The red wire brings 5 V from inside the box to the "5V" hole. USB-C is used only when you connect to the PC to send the model or measure distance.

Q: Do you make the holes for the cables (cable glands) in the lid or in the bottom of the Pico box?
A: bottom | the bottom | in the bottom
E: Rain collects on the lid, so make them in the bottom, where no rain falls. If a cable hangs below the gland once before it goes in, water running along it does not get into the box.

Q: After 3 hours of guarding, the watt meter shows 6 Wh. How many Wh is that in a day?
A: 48 | 48Wh | 48 Wh
E: A day is 8 times 3 hours, so 6 × 8 = 48 Wh. Up to 60 Wh, a 50 W panel and a 12 V 20 Ah battery are enough by calculation.
```
