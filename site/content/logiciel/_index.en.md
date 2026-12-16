---
title: "Software"
weight: 30
ref: "03"
---

Three firmwares + supervision, all in `src/`:

## 1. Main firmware — `src/SelfimatikV2/` (Mega 2560, C++, PlatformIO)

| File | Lines | Role |
|---|---:|---|
| `main.cpp` | 620 | Start-up sequence (LCD → TMC drivers → axis homing), main loop, serial dialogue with the Pi |
| `dev.cpp` | 510 | ROT/Y axes (+ brake), assignment of the 14 tanks, second exposure, delivery signal: TMC init, homing, moves |
| `lcd.cpp` | 435 | 20×4 LCD + rotary encoder, calibration menus |
| `shutter.cpp` | 260 | Shutter |
| `parameters.cpp` | 236 | EEPROM: `storage` struct (≈ 50 parameters), `checkCode` migrations v6→v10, `dumpParameters()` at boot |
| `paper.cpp` | 177 | Feeds paper from the roll (4 shots), moves it to the cutting position |
| `scissor.cpp` | 85 | Scissor: full steps, 1900 mA RMS (capped at 1.77 A), 220-step travel |
| `constants.h` | 286 | **All** pins, speeds, travels, `storage` struct, state enums |
| `tests.cpp` | 33 | Internal test mode |

Two state machines drive the machine (defined in `constants.h`):

- `PhotoState`: 4 shots with a paper feed between each → strip cut → hand-over to development.
- `DevState`: rotate → lower → agitate → lift → drip → delivery at tank 14.

## 2. Supervision — `src/raspi/` (Raspberry Pi, Python)

| File | Role |
|---|---|
| `main.py` | Orchestration: opens `/dev/flashmatik` at 115200, `QUERY` → `START`/`NO_START` dialogue, payment (MDB or coins on GPIO 14) |
| `camera.py` | MJPEG stream (picamera2) of the **night camera** filming the development. It does not take the photo: the photo is analog. |
| `cashlessMDB.py` | MDB cashless bus |
| `config.json` | Price (€10), MDB payment on / coins off |
| `boothlauncher.sh` | Background launch (nohup) |
| `resetCB.py`, `stresstest.py`, `testgpio.py`, `activatevenv.sh` | Tools |

Deployment on the machine: the Pi code lives in `/home/minutepapillons/photomaiton/`;
the firmware is flashed **from the Pi** with avrdude
(`-c wiring -P /dev/flashmatik`, see [Maj_firmware_arduino.txt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Maj_firmware_arduino.txt)), then
`boothlauncher.sh` is restarted.

## 3. Paper delivery — `src/DeliveryUnit/` (Arduino UNO, C++)

"Exit board" firmware: 1 stepper (STEP 8 / DIR 9 / ENABLE 7), started on
input D4 (signal sent by Mega pin 2), LED D13. Powered from the main board
(24 V + 5 V), electrically separate from the rest.

## 4. Bench firmwares — `src/SelfimatikV2/tests/`

One PlatformIO project per test, sharing the firmware's `constants.h`
(`-I../../src`) to reproduce the TMC init exactly:

- `bench_runner/`: serial dispatch (`1` = SG2 Y axis, `2` = SG2 ROT axis, `s` = stop)
- `scissor_diag/`, `scissor_bench/`: scissor diagnostics and sweep
- `test_rotation.cpp`: ROT carousel measurement (T = 4940 steps/turn)

Status: SG2 identification of the TMC2226 drivers (beads `FlashMatik-ahq`).

## LCD screen menus (`lcd.cpp`)

**20×4 LCD** driven by a **rotary encoder**: turn to navigate or change a
value, click to enter or confirm. The menu can only be used while the
machine is **idle**: no photo in progress and development stopped or
paused. Every changed value is **saved to EEPROM immediately**. At start-up
the screen shows `FlashMatik V0.3 — Startup…`, then the initialisation steps.

```
Main menu
├── Manual Control   manual actions
├── Setup            mechanical settings
│   ├── Paper
│   ├── Rotation
│   ├── Y axis
│   ├── Shutter
│   ├── Scissor
│   └── Servo
├── Times            bath and pre-light durations
└── Data             counters (read-only)
```

### Manual Control

| Entry | Action | Condition |
|---|---|---|
| Move UP | Raises the Y carriage by the "Dist pair" distance | Machine idle |
| Move DOWN | Lowers the Y carriage by the "Dist pair" distance | Machine idle |
| Unpause DEV | Resumes a paused development, e.g. when the ROT opto was not found (the Pi can also send `UNPAUSE`) | Development paused |
| Activate exit | Sends a 100 ms pulse on pin 2: starts the delivery unit (UNO) | Always |
| Rotate | Makes the carousel do the 14 single-step rotations of a full turn, as during development | Machine idle, one arm aligned on tank 1 |
| Spit strip | Produces a strip without taking photos: 3 "One shot" feeds, cutting position, cut, paper out, then rewind | Machine idle |

**Calibrating the rotation with `Rotate`**: start with an arm aligned on the
first tank. After the 14 rotations, the same arm must be back on the first
tank. If not, adjust "Step pair" and "Step impair" in Setup → Rotation.

### Setup

| Submenu | Field | Role | Range | Default |
|---|---|---|---|---|
| **Paper** | One shot | Steps between two shots | 0–5000 | 1240 |
| | Paper cut | Steps to the cutting position | 0–6000 | 2520 |
| | Paper out | Steps to push the strip out | 0–6000 | 3700 |
| | Delta first | Steps after the paper opto triggers, before the 1st shot | 0–2000 | 960 |
| | Speed / Accel feed | Feed speed and acceleration | 100–5000 | 1000 / 800 |
| | Speed / Accel out | Output speed and acceleration | 100–5000 | 1000 / 1500 |
| **Rotation** | Stp center | Offset to centre the arm after the opto | −5000–5000 | 25 |
| | Stp exit | Rotation steps for the delivery position | 0–5000 | 20 |
| | Step pair / Step impair | Rotation steps between two positions | 100–2000 | 353 / 400 (machine: 353 / 360) |
| | Speed / Accel rot | Rotation speed and acceleration | 50–2000 | 300 / 300 |
| **Y axis** | Speed / Accel Y | Lifting | 100–10000 | 2800 / 800 |
| | Speed / Accel down | Lowering into the tank | 100–10000 | 3000 / 1500 |
| | Agit speed / accel | Agitation | 100–10000 | 3000 / 1000 |
| | Agit steps | Agitation stroke | 10–1000 | 175 |
| | Dist Y | Full travel | 0–10000 | 1555 |
| | Dist pair / Dist impair | Lowering depth depending on the tank | 0–10000 | 1537 / 1450 |
| | Dist exit | Travel at delivery | 0–1000 | 102 |
| | Speed / Accel init | Homing at start-up | 100–5000 | 1000 / 400 |
| | Manual speed / accel | Manual Control moves | 10–1000 | 500 / 100 |
| **Shutter** | Speed / Accel | Shutter rotation | 100–5000 | 800 / 400 |
| | Step rev | Steps per shutter turn | 100–1000 | 215 |
| | Flash ms | Flash pulse length (pin 45) | 1–200 ms | 20 ms |
| **Scissor** | Speed / Accel | Scissor, in full steps | 1000–20000 | 8000 / 9000 |
| | Step open | Opening travel | 50–2000 | 220 |
| **Servo** | Pos idle | Rest position | 0–180° | 10 |
| | Open begin / end | Arm opening | 0–180° | 10 / 125 |
| | Close begin / end | Arm closing | 0–180° | 140 / 35 |
| | Time ms | Time allowed for the servo | 0–10000 | 1500 |

Defaults come from `constants.h`. Once the machine is calibrated, the EEPROM
values are what counts (see below).

### Times

| Field | Role | Range | Default |
|---|---|---|---|
| Tank 1/3/5/../13 | Bath time of odd tanks | 1–480 s | 25 s |
| Tank 2/4/../14 | Bath time of even tanks | 1–480 s | 20 s |
| Drip time | Drip after each bath | 5–480 s | 5 s |
| Red / Green / Blue time | RGB pre-light durations (NeoPixel, pin 4) | 0–1000 ms | 100 / 25 / 12 ms |

### Data

Read-only: **Total** (strips produced since the beginning), **Counter 1** and
**Counter 2**. All three counters go up by 1 for each strip. The "Erase
counter 1" and "Erase counter 2" entries reset a counter to zero.

<div class="note">The code also defines a <strong>Shot</strong> menu:
exposure time 1/4, 1/2, 1 s or Bulb, number of exposures, flashes on/off,
per-shot settings (Shot 1–4) and a double-exposure mode. This menu is
<strong>not attached to the Main menu</strong>, so it cannot be reached from
the screen. This matches ticket <code>FlashMatik-y7s</code> about unused
exposure parameters.</div>

## EEPROM parameters (machine values)

- `checkCode` = **10**; full dump at boot (`dumpParameters()`, waits for `TXC0`).
- Paper strip (20 × 4.x cm): `1797/3651/5361` steps (20/20.3 cm series), `scissorStepOpened=220`,
  `rotStepPair=353`, `rotStepImpair=360`, scissor 8000/9000 (cut ≈ 311 ms).
- Entry/calibration through the LCD menu; `constants.h` only holds the defaults.
