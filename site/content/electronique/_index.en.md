---
title: "Electronics"
weight: 20
ref: "02"
---

## Boards

| Board | Role |
|---|---|
| **MKS GEN_L V2.1** (built-in Arduino Mega 2560) | Main board: 5 TMC2226 drivers (X/Y/Z/E0/E1 sockets), CH340 USB. Powered by a **24 V DC supply**. PDF schematics in `doc/electronique/mks-gen-l/`. |
| **Arduino UNO** "exit board" | Paper delivery after development (DeliveryUnit firmware). Stepper on STEP 8 / DIR 9 / ENABLE 7 (microstepping M0 6 / M1 5), start on input D4, LED D13. Powered with 24 V + 5 V from the main board, electrically separate from the rest. |
| **Raspberry Pi** | Payment (MDB cashless, or coins on GPIO 14), customer sequence, night camera filming the development (MJPEG stream, HDMI output at the back). Connected to the MKS over **USB** via `/dev/flashmatik` (udev symlink, 115200), with an **optical isolator** between the two boards. |

## TMC2226 stepper drivers

- DIP-8, **R_SENSE 110 mΩ**, **UART** mode, TMC2208 register core.
- IRUN = 31 → **1.77 A RMS / 2.5 A peak** per driver.
- Same init for every driver at boot, without read-back: `rms_current`,
  `microsteps`, `pwm_autoscale`, `en_spreadCycle`, `tbl/hend/hstrt`.
- Scissor: **full steps** (`microsteps(0)`) and **MRES=8** forced.
- The UART read path is **only used on the bench** (SG2 diagnostics).

### Mega ↔ driver UART wiring

| Axis | TX→DI | RX←DO | STEP | DIR | ENABLE |
|---|---|---|---|---|---|
| ROT | A5 | A10 | A6 | A7 | A2 |
| Y | 40 | A9 | A0 | A1 | 38 (+ brake 7) |
| PAPER | 20 | 12 | 36 | 34 | 30 |
| SCISSOR | 42 | A11 | 46 | 48 | A8 |
| SHUTTER | 44 | A12 | 26 | 28 | 24 |

## Sensors and outputs (Mega)

| Signal | Mega pin | Note |
|---|---|---|
| Y endstop | 3 | + electromagnetic brake pin 7 |
| ROT opto (H2010) | 6 | Carousel re-homing; above the feed down, detects the arm tip |
| Shutter microswitch | 14 | |
| Scissor endstop | 15 | |
| Paper opto | 18 | |
| Start button | 19 | |
| Arm servo | 11 | Opens / closes the arms |
| Paper delivery start | 2 (output) | Signal to the UNO's D4 input |
| Flash trigger | 45 | Through a small transistor circuit |
| Second exposure (tank 6, RA-4) | 8 | Light on during the bath |
| RGB pre-light | 4 | 6-LED NeoPixel strip, R/G/B times 100/25/12 ms |
| LED matrix | CS 5, DIN 51, CLK 52 | LedControl library |
| 20×4 LCD | RS 16, EN 17, D4–D7 23/25/27/29 | |
| Encoder | 31, 33, button 35 | |

## Power

- **110 V → 110 V / 220 V** converter at the input.
- 110 V AC → **24 V DC**: MKS board (motors, drivers) and exit board.
- 110 V AC → **12 V + 5 V DC**.
- *(Exact references and power ratings: to be specified.)*

## Photo lighting

- **3 Godox flashes**: 2 at the top (800 Ws on the designer's machine, 2 × 400 Ws is enough) + 1 at the bottom, a 200 Ws **Godox MS200** (optional, but it makes nicer photos). Triggered by pin 45.
- RGB pre-light (NeoPixel, pin 4) and LED matrix.
- Local display: **20×4 LCD** + rotary encoder (calibration menus).

## Reference documents

- MKS GEN_L V2.1: [schematic](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20SCH.pdf), [pinout](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20PIN.pdf), [drilling template](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20BOTTOM.pdf).
- [WiringDetails.ods](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/WiringDetails.ods): cable list 0-20.
- [Flashmatik_schematic.odg](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/Flashmatik_schematic.odg): overall schematic.
- [TMC2226 datasheet rev 1.10](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.pdf).
- [Raspi_udev_arduino.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Raspi_udev_arduino.odt): creating the `/dev/flashmatik` symlink.
- All documents: [Technical documents](../documents/).
