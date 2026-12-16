---
title: "Technical documents"
weight: 58
ref: "07"
---

The reference documents live in the repository's `doc/` folder, sorted by
topic. The links open the files on GitHub.

## System

- [systeme.md](https://github.com/rataflo/FlashMatik/blob/main/doc/systeme.md): reference description of the system (code, axes, hardware, calibration).
- [FlashMatik_Manuel.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/manuel/FlashMatik_Manuel.odt): V1.0 user manual (overview, commissioning), in French. ⚠️ Still describes 6 arms / 12 tanks; the current machine has 7 / 14.

## Electronics

- [Flashmatik_schematic.odg](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/Flashmatik_schematic.odg): overall schematic.
- [WiringDetails.ods](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/WiringDetails.ods): cable list 0-20.
- **MKS GEN_L V2.1**: [schematic](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20SCH.pdf) · [pinout](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20PIN.pdf) · [board bottom / template](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20BOTTOM.pdf)
- **TMC2226**: [datasheet rev 1.10](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.pdf) ([text](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.txt)) · [rev 1.09](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.09.pdf) ([text](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.09.txt)) · [rev 1.08](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/tmc2226_datasheet_rev1.08.pdf)

## Mechanics

- [nema17.jpg](https://github.com/rataflo/FlashMatik/blob/main/doc/mecanique/nema17.jpg): NEMA17 motor.
- [OpticalSensorMount.png](https://github.com/rataflo/FlashMatik/blob/main/doc/mecanique/OpticalSensorMount.png): optical sensor mount.
- Fusion 360 inventories: [SelfimatikV2 v286](https://github.com/rataflo/FlashMatik/blob/main/doc/fabrication/inventaire/fusion_inventaire_resume.md) · [camera v195](https://github.com/rataflo/FlashMatik/blob/main/doc/fabrication/inventaire/fusion_camera_resume.md). See also the [BOM](../bom/).

## Software

- [Maj_firmware_arduino.txt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Maj_firmware_arduino.txt): flashing the Mega from the Pi (avrdude `-c wiring -P /dev/flashmatik`).
- [Raspi_udev_arduino.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Raspi_udev_arduino.odt): udev rule creating the `/dev/flashmatik` symlink (in French).

## Chemistry

- [P. Dignan — 150 DIY Black and White Popular Photographic Formulas](https://github.com/rataflo/FlashMatik/blob/main/doc/chimie/Patrick%20Dignan%20-%20150%20DIY%20BLACK%20AND%20WHITE%20POPULAR%20PHOTOGRAPHIC%20FORMULAS.pdf): reference B&W recipes.
