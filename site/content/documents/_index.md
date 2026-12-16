---
title: "Documents techniques"
weight: 58
ref: "07"
---

Les documents de référence sont dans le dossier `doc/` du dépôt, rangés par
thème. Les liens ouvrent les fichiers sur GitHub.

## Système

- [systeme.md](https://github.com/rataflo/FlashMatik/blob/main/doc/systeme.md) : description de référence du système (code, axes, matériel, calibration).
- [FlashMatik_Manuel.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/manuel/FlashMatik_Manuel.odt) : mode d'emploi V1.0 (présentation, mise en service). ⚠️ Décrit encore 6 bras / 12 bacs ; la machine actuelle en a 7 / 14.

## Électronique

- [Flashmatik_schematic.odg](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/Flashmatik_schematic.odg) : schéma global.
- [WiringDetails.ods](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/WiringDetails.ods) : liste des câbles 0-20.
- **MKS GEN_L V2.1** : [schéma](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20SCH.pdf) · [brochage](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20PIN.pdf) · [dessous de carte / gabarit](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20BOTTOM.pdf)
- **TMC2226** : [datasheet rev 1.10](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.pdf) ([texte](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.txt)) · [rev 1.09](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.09.pdf) ([texte](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.09.txt)) · [rev 1.08](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/tmc2226_datasheet_rev1.08.pdf)

## Mécanique

- [nema17.jpg](https://github.com/rataflo/FlashMatik/blob/main/doc/mecanique/nema17.jpg) : moteur NEMA17.
- [OpticalSensorMount.png](https://github.com/rataflo/FlashMatik/blob/main/doc/mecanique/OpticalSensorMount.png) : montage du capteur optique.
- Inventaires Fusion 360 : [SelfimatikV2 v286](https://github.com/rataflo/FlashMatik/blob/main/doc/fabrication/inventaire/fusion_inventaire_resume.md) · [camera v195](https://github.com/rataflo/FlashMatik/blob/main/doc/fabrication/inventaire/fusion_camera_resume.md). Voir aussi la [BOM](../bom/).

## Logiciel

- [Maj_firmware_arduino.txt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Maj_firmware_arduino.txt) : flasher la Mega depuis le Pi (avrdude `-c wiring -P /dev/flashmatik`).
- [Raspi_udev_arduino.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Raspi_udev_arduino.odt) : règle udev qui crée le symlink `/dev/flashmatik`.

## Chimie

- [P. Dignan — 150 DIY Black and White Popular Photographic Formulas](https://github.com/rataflo/FlashMatik/blob/main/doc/chimie/Patrick%20Dignan%20-%20150%20DIY%20BLACK%20AND%20WHITE%20POPULAR%20PHOTOGRAPHIC%20FORMULAS.pdf) : recettes N&B de référence.
