---
title: "Électronique"
weight: 20
ref: "02"
---

## Cartes

| Carte | Rôle |
|---|---|
| **MKS GEN_L V2.1** (intègre un Arduino Mega 2560) | Carte principale : 5 drivers TMC2226 (ports X/Y/Z/E0/E1), USB CH340. Alimentée par une **alimentation 24 V DC**. Schémas PDF dans `doc/electronique/mks-gen-l/`. |
| **Arduino UNO** « exit board » | Sortie papier en fin de développement (firmware DeliveryUnit). Stepper sur STEP 8 / DIR 9 / ENABLE 7 (microstepping M0 6 / M1 5), départ sur l'entrée D4, LED D13. Alimentée en 24 V + 5 V depuis la carte principale, électriquement séparée du reste. |
| **Raspberry Pi** | Paiement (cashless MDB, ou pièces sur GPIO 14), séquence client, caméra de nuit qui filme le développement (stream MJPEG, sortie HDMI à l'arrière). Relié à la MKS en **USB** via `/dev/flashmatik` (symlink udev, 115200), avec un **connecteur optique d'isolement** entre les deux cartes. |

## Drivers stepper TMC2226

- DIP-8, **R_SENSE 110 mΩ**, mode **UART**, cœur de registres TMC2208.
- IRUN = 31 → **1,77 A RMS / 2,5 A peak** par driver.
- Même init pour tous les drivers au boot, sans relecture : `rms_current`,
  `microsteps`, `pwm_autoscale`, `en_spreadCycle`, `tbl/hend/hstrt`.
- Cisaille : **pas complets** (`microsteps(0)`) et **MRES=8** forcé.
- La voie de lecture UART ne sert **qu'au banc** (diagnostics SG2).

### Câblage UART Mega ↔ drivers

| Axe | TX→DI | RX←DO | STEP | DIR | ENABLE |
|---|---|---|---|---|---|
| ROT | A5 | A10 | A6 | A7 | A2 |
| Y | 40 | A9 | A0 | A1 | 38 (+ frein 7) |
| PAPER | 20 | 12 | 36 | 34 | 30 |
| SCISSOR | 42 | A11 | 46 | 48 | A8 |
| SHUTTER | 44 | A12 | 26 | 28 | 24 |

## Capteurs et sorties (Mega)

| Signal | Pin Mega | Note |
|---|---|---|
| Butée Y | 3 | + frein électromécanique pin 7 |
| Opto ROT (H2010) | 6 | Recalage du carrousel ; au-dessus du feed down, détecte le bout du bras |
| Microswitch obturateur | 14 | |
| Butée cisaille | 15 | |
| Opto papier | 18 | |
| Bouton start | 19 | |
| Servo bras | 11 | Ouverture / fermeture des bras |
| Départ sortie papier | 2 (sortie) | Signal vers l'entrée D4 de l'UNO |
| Déclenchement flash | 45 | Via un petit circuit à transistor |
| 2e exposition (bac 6, RA-4) | 8 | Lumière allumée pendant le bain |
| Pré-éclairage RGB | 4 | Bande NeoPixel de 6 LED, durées R/V/B 100/25/12 ms |
| Matrice LED | CS 5, DIN 51, CLK 52 | Lib LedControl |
| LCD 20×4 | RS 16, EN 17, D4–D7 23/25/27/29 | |
| Encodeur | 31, 33, bouton 35 | |

## Alimentation

- Convertisseur **110 V → 110 V / 220 V** en entrée.
- 110 V AC → **24 V DC** : carte MKS (moteurs, drivers) et exit board.
- 110 V AC → **12 V + 5 V DC**.
- *(Références et puissances exactes : à préciser.)*

## Éclairage photo

- **3 flashs Godox** : 2 en haut (800 Ws chez le concepteur, 2 × 400 Ws suffisent) + 1 en bas, un **Godox MS200** de 200 Ws (optionnel, mais il donne de plus jolies photos). Déclenchement par la pin 45.
- Pré-éclairage RGB (NeoPixel, pin 4) et matrice LED.
- Affichage local : **LCD 20×4** + encodeur rotatif (menus de calibration).

## Documents de référence

- MKS GEN_L V2.1 : [schéma](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20SCH.pdf), [brochage](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20PIN.pdf), [gabarit de perçage](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/mks-gen-l/MKS%20GEN_L%20V2.1_001%20BOTTOM.pdf).
- [WiringDetails.ods](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/WiringDetails.ods) : liste des câbles 0-20.
- [Flashmatik_schematic.odg](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/Flashmatik_schematic.odg) : schéma global.
- [Datasheet TMC2226 rev 1.10](https://github.com/rataflo/FlashMatik/blob/main/doc/electronique/tmc2226/TMC2226_datasheet_rev1.10.pdf).
- [Raspi_udev_arduino.odt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Raspi_udev_arduino.odt) : création du symlink `/dev/flashmatik`.
- Tous les documents : [Documents techniques](../documents/).
