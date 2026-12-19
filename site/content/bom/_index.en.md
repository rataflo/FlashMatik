---
title: "BOM — project bill of materials"
weight: 55
ref: "06"
---

Bill of materials for everything needed to build a FlashMatik: printed
parts, motors, transmission, hardware, electronics, lighting and
consumables. **✔** means confirmed by the designer or by the code. **≈**
means estimated or likely, to check before ordering. **?** means unknown.

Appendices: [BOM extracted from Fusion "SelfimatikV2 v286"](../mecanique/bom/)
and [camera module BOM](../mecanique/bom-camera/).

## 1. 3D printing

| Setting | Value |
|---|---|
| Printer | **Creality K2 Plus** (350 × 350 × 350 mm build volume), needed for the large parts |
| Material | **Black PETG** for every part: light-tight, chemical-resistant, recyclable |
| Profile | Creality Print **"Strength"** mode |
| Layer / nozzle | **0.2 mm**, **0.4 mm** nozzle |

Parts that do not fit on a 256 mm bed:

| Part | Size (mm) |
|---|---|
| `camera/housing/lidFix3` | 325 × 60 × 15 |
| `spider/tankDisc` | 276 × 281 × 30 |
| `deliveryUnit/structureExit` | 277 × 193 × 175 |
| `deliveryUnit/exit_bottom_autophotoNYC` | 55 × 138 × 275 |
| `feedDown/frame2` | 66 × 255 × 135 |

### Parts to print (subfolders of `3D/stl/`)

Quantity 1 unless stated otherwise. The files at the root of `3D/stl/` are
obsolete, and `tests/` only holds trials. `tools/` holds the assembly
tooling.

| Sub-assembly | Parts |
|---|---|
| **Carousel** `spider/` | `tankDisc`, `sptArms_7` (7-arm hub), `sptStructSpider`, `fix_bearing_sptArm`, `spacerForTankDisc`, `carriageSlider`, `sptNemaRot`, `sptStepperY`, `sptMSwitchSpider`, `sptH2010`, `stopper_new`, `riser`, `bulbcase`, `posPen_vertical` |
| **Arm hub** `spider/` | **rotArm = `sptArms_7`**, a **single** part: the 14 stainless tubes (2 per arm) fit into it, and the rest of each arm mounts on it. ✔ |
| **Arms ×7** `spider/` | Per arm: 2 stainless tubes fitted into `sptArms_7`, 1 cart sliding on these rods = `sptLM6U_Upper_tight_1mm` + `sptLM6U_Lower_tight_1mm` (2 LM6UU sandwiched), 1 `carrier` holding the strip = `carrier_Min1mm_gap1mm`, bolted to the outside of the curved arm `arm_short`, 1 `stopper_new` end stop on the tubes with its `posPen_vertical`. All 7 arms are in the Fusion design (v292): print everything **×7**. ✔ |
| **Arm opening** `spider/openCloseMechanism/` | `cartWithGear`, `gear`, `sptRod`, `sptServo`. The servo drives a gear that moves an opening lever (`armOpener`): it opens and closes each arm as it passes. |
| **Tooling** `tools/` | `cutToolForRod`: jig to cut each stainless tube to the profile that fits into `sptArms_7`. It uses a **standard trapezoid utility blade**. ✔ |
| **Camera** `camera/` | `upFront`, `downFront`, `backUp`, `backDown`, `plaqueObturateur`, `bagueObturateur`, `obturator`, `sptBearingShutter`, `endstopShutter`, `sptZZ6008`, `sptMirror`, `sptObjectif1`, `paperBoxSpt`, `structPaperFeeder`, `trappePaperFeeder`, `knobPaper` |
| **Camera housing** `camera/housing/` | `lidFix1`, `lidFix2`, `lidFix3`, `contreCadre`, `paperDoor` |
| **Cutting** `feedDown/` | `frame1`, `frame2`, `capot1_Frame`, `capot3_Frame`, `backDown`, `downFront`, `porteLame`, `sliderLame`, `sptBearing1`, `sptBearing2` |
| **Paper delivery** `deliveryUnit/` | `structureExit`, `basStructureExit`, `caleStructure`, `exit_bottom_autophotoNYC`, `railExit1`, `railExit2`, `railExit3` |
| **Common** `common/` | `gearRod8mm`, `rollerSptSmallReinforced`, `rollerSptWideReinforced`, `sptHeater` (×3 ≈, one per heated tank) |
| **Tanks** | Not printed: bought from **Autofoto Barcelona** (see section 7) ✔ |

## 2. Motors

| Axis | Motor | Qty | Status |
|---|---|---:|---|
| SHUTTER, PAPER, SCISSOR (cutter) | "Large" StepperOnline NEMA17 **17HS24-2104S**: 65 Ncm, 2.1 A, 42 × 42 × 60 mm | 3 | ✔ model (the largest StepperOnline NEMA17), ≈ part number |
| Y (carriage) | NEMA17 **with brake**: StepperOnline [**17BK05-07**](https://www.omc-stepperonline.com/p-series-nema-17-stepper-motor-72ncm-101-98oz-in-with-electromagnetic-brake-17bk05-07) (0.72 Nm, 2.0 A, 24 V 0.5 Nm brake); 42.2 × 42.2 × 60.1 mm + 32 mm brake, shaft Ø 5 × 24 mm ([drawing](https://www.oyostepper.com/images/upload/File/17BK05-07.pdf)) | 1 | ✔ part number |
| ROT (carousel) | Standard NEMA17 salvaged from a Tevo Tarantula: **17HD40005-22B** (Busheng, 40 mm) according to the community | 1 | ≈ part number (read the motor label) |
| EXIT (UNO) | NEMA17 + driver controlled by STEP 8 / DIR 9 / EN 7 / M0-M1 | 1 | **?** part numbers |
| Arms | **MG996R** servo | 1 | ✔ |

**Protect the motors**: give the stepper motors a coat of **spray
varnish**, otherwise they rust quickly with RA-4 chemistry.

The TMC2226 drivers are limited to **1.77 A RMS**, so the 2.1 A motors run
slightly below their rated current. The Y-axis brake is driven by pin 7. On
the MKS GEN_L this is most likely the **HE1** MOSFET output at 24 V
(≈, to check).

## 3. Transmission and guiding

| Item | Detail | Status |
|---|---|---|
| Belts | **GT2 6 mm** | ✔ |
| Y-axis belt | **Open** belt, held on the carriage by plastic zip ties. Loop ≈ 980 mm (calculated): allow a little over 1 m | ✔, ≈ length |
| Cutter, motor → shaft | Closed loop **158-2GT** (158 mm), 40T → 20T | ✔ (belt marking) |
| Cutter, shaft → blade cart | Long belt 20T → 20T, ≈ 426 mm (calculated) | ≈ length |
| PAPER | Closed loop 20T → 60T, ≈ 200 mm (calculated) | ≈ length |
| Shutter | Closed loop | length **?** |
| Carousel rotation | **No belt**: **17-tooth** pinion (5 mm bore) on the motor, meshing directly with the 105-tooth ring of `sptArms_7` | ✔ 17 teeth, module **?** |
| Bought GT2 pulleys | 20T, 8 mm bore (McMaster 3764N107) ×3 for the cutter; 40T (3764N114) ×1 for the cutter motor; 60T (3764N118) ×1 for the paper; 20T, 5 mm bore ×2 for the Y and PAPER motors. Shutter not counted | ≈ (from the design) |
| Smooth idlers | `PulleyGT2NoTeeth` ×5, printed | ✔ |
| Linear bearings | **LM6UU**: 2 per cart × 7 arms = **14**, plus those of the Y carriage / rail (≈ 8 in the design) | ✔ 14 for the arms, total ≈ |
| Bearings | McMaster 5972K91 ×3; **608** (8 × 22 × 7) ×2 for the cutter shaft; **6008 ZZ** shutter bearing (`sptZZ6008`) | ≈ |
| Arm magnets | Rectangular, **1 mm thick**. 4 slots per arm in the design (hub, cart ×2, arm tip) = **28**. Slot ≈ 21 × 11.5 mm, so probably 20 × 10 × 1 mm magnets | ✔ thickness, ≈ size and quantity |
| Arm rods | **Stainless Ø 6 mm**, 2 per arm = **14 rods** of ≈ **98 mm** (length measured in the v292 design, i.e. ≈ 1.4 m of tube plus cuts), fitted into `sptArms_7` after cutting to profile with `cutToolForRod` | ✔ qty, ≈ length |
| Other Ø 6 mm rods | 2 × 173 mm (cutter); 2 rods of ≈ 317 mm for the opener (`armOpener`), Ø 6 mm to be confirmed. Measured in the design. **Stainless** | ≈ |
| Ø 8 mm rod | `gearRod8mm` | length **?** |
| Cutter intermediate shaft | Ø 8 mm, ≈ 63 mm (measured in the design) | ≈ |
| X/Y aluminium extrusion | **500 mm**, **varnished** to protect it from the chemistry (McMaster 5537T911 in the design) | ✔ length, profile? |
| Scissor blade | McMaster 38755A32 utility blade | ✔ (design) |
| `cutToolForRod` blade | Standard trapezoid utility blade | ✔ |

## 4. Hardware (not modelled)

<div class="note"><strong>All hardware must be stainless steel</strong> (A2,
or better A4): screws, nuts, washers, rods and tubes. RA-4 chemistry is very
corrosive, even to aluminium. Check the heat-set inserts, usually brass:
stainless ones exist.</div>

Design rule: **M3 socket head cap screws** through **Ø 3.2 mm** holes,
screwed into **M3 heat-set inserts** in **Ø 4.2 mm** holes. Large parts are
probably fixed to the structure with **M5** (Ø 5.2 mm holes, to confirm).

The holes were counted automatically in the STL files of the subfolders,
with the quantities above. The count misses some: these are **minimums**.

| Item | Holes counted | Measured lengths | To buy (with margin) |
|---|---:|---|---|
| **Stainless** M3 socket head cap screws (ISO 4762) | ≥ 79 holes Ø 3.2–3.4 | Mostly 3–5 mm thick, a few 9–22 mm | M3 assortment 6 to 30 mm, **≈ 150 screws** |
| M3 heat-set inserts (Ø 4.0–4.2 hole) | ≥ 48 | 5 to 21 mm deep | **≈ 100 inserts** (M3 × 5 × Ø 4 type) |
| **Stainless** M5 screws + nuts / T-nuts | ≥ 21 holes Ø 5.2 | 5–15 mm | ≈ 30, lengths **?** |
| M3 screws straight into plastic (Ø 3.0 holes) | ≥ 15 | 4–10 mm | Includes the NEMA17 mounting screws (M3 × 8–10) |

The Fusion design also contains a few modelled McMaster screws (91290A194
×6, 91290A119 ×4, 91290A171, 91310A124), washers (93475A210 ×4, 98689A116)
and 97260A102 nylon-insert lock nuts ×2.

## 5. Electronics

| Item | Qty | Status |
|---|---:|---|
| **MKS GEN_L V2.1** board (built-in Mega 2560) | 1 | ✔ |
| **TMC2226** drivers in UART mode (1 UART jumper per driver, "Drive IC Power 5V" jumper) | 5 | ✔ |
| **Arduino UNO** (exit board) + stepper driver | 1 | ✔ UNO, driver **?** |
| **Raspberry Pi** | 1 | model **?** |
| **20×4 LCD + encoder**. Same pinout as the RepRapDiscount Smart Controller (EXP1/EXP2) | 1 | ≈ |
| **H2010** optical sensors (ROT, paper) | 2 | ✔ |
| Microswitches: McMaster 7779K22 (carriage), 7779K42 (shutter), 7658K11 (scissor) | 3 | ≈ (design) |
| Start button | 1 | ✔ |
| 6-LED **NeoPixel** strip (RGB pre-light) | 1 | ✔ |
| **MAX7219** LED matrix (LedControl library) | 1 | ≈ |
| Optical USB isolator between the Pi and the MKS | 1 | part number **?** |
| Small transistor circuit to trigger the flashes | 1 | schematic **?** |
| **24 V DC** power supply (MKS, motors, brake, exit board) | 1 | ✔ (power?) |
| **12 V + 5 V DC** power supply | 1 | ✔ (part number?) |
| 110 V → 110 / 220 V converter | 1 | ✔ (part number?) |
| Payment: **MDB** cashless reader; pulse coin acceptor (optional) | 1 | model **?** |
| Night camera for the development (Pi, picamera2) | 1 | model **?** |

## 6. Camera and lighting

| Item | Qty | Status |
|---|---:|---|
| **Top flashes**: 2 × **800 Ws** on the designer's machine; **2 × 400 Ws is enough**. **Godox** gear | 2 | ✔ (exact model?) |
| **Bottom flash**: **Godox MS200** (200 Ws), **optional**, but it makes nicer photos | 1 | ✔ |
| Lens (`sptObjectif1`) and mirror (`sptMirror`) | 1 + 1 | part numbers **?** |
| G4 bulb for the RA-4 second exposure (`sptG4Bulb`, pin 8) | 1 | power and colour **?** |

## 7. Chemistry and consumables

| Item | Detail | Status |
|---|---|---|
| Tanks | 14 × **2.25 L** (≈ 31.5 L of chemistry), bought from **Autofoto Barcelona** | ✔ (part number?) |
| Heating (35 °C, 3 tanks) | **Heating belt** from Autofoto Barcelona (recommended) **or** aquarium heaters | ✔ (part number?) |
| B&W developer | **Ilford PQ** or **Multigrade** type | ✔ |
| Colour | RA-4 developer + blix (reversal process, see [Chemistry](../chimie/)) | products **?** |
| B&W | **Slavich** recipe | details **?** |
| Paper | Roll, cut into **20 × 4.x cm** strips | part number and exact width **?** |

<div class="note">Inspiration and builds: Instagram
<a href="https://www.instagram.com/no_filter_booth/">@no_filter_booth</a>,
<a href="https://www.instagram.com/_minute.papillons_/">@_minute.papillons_</a>,
website <a href="https://minutepapillons.org">minutepapillons.org</a>.</div>
