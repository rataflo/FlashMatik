---
title: "Électronique"
weight: 20
ref: "02"
---

## Cartes

| Carte | Rôle |
|---|---|
| **MKS GEN_L V2.1** (intègre un Arduino Mega 2560) | Carte principale : 5 drivers TMC2226 (ports X/Y/Z/E0/E1), USB CH340. Alimentée **24 V DC**. Schémas PDF dans `doc/`. |
| **Arduino UNO** « exit board » | Sortie papier fin de développement (firmware DeliveryUnit), stepper sur D4, alimentée 24 V + 5 V depuis la carte principale. Électriquement séparée du reste. |
| **Raspberry Pi** | Supervision : paiement (cashless MDB / pièces GPIO 14), caméra, séquence client. Connecté à la MKS en **USB** via `/dev/flashmatik` (symlink udev, 115200), avec **connecteur optique d'isolement** entre les deux cartes. |

## Drivers stepper TMC2226

- DIP-8, **R_SENSE 110 mΩ**, mode **UART**, cœur de registres TMC2208.
- IRUN = 31 → **1,77 A RMS / 2,5 A peak** par driver.
- Init identique pour tous au boot (fire-and-forget) : `rms_current`,
  `microsteps`, `pwm_autoscale`, `en_spreadCycle`, `tbl/hend/hstrt`.
- Cisaille : **pas complets** (`microsteps(0)`) et **MRES=8** forcé.
- La voie lecture UART n'est exploitée **qu'au banc** (diagnostics SG2).

### Câblage UART Mega ↔ drivers

| Axe | TX→DI | RX←DO | STEP | DIR | ENABLE |
|---|---|---|---|---|---|
| ROT | A5 | A10 | A6 | A7 | A2 |
| Y | 40 | A9 | A0 | A1 | 38 (+ frein 7) |
| PAPER | 20 | 12 | 36 | 34 | 30 |
| SCISSOR | 42 | A11 | 46 | 48 | A8 |
| SHUTTER | 44 | A12 | 26 | 28 | 24 |

## Capteurs et sorties

| Signal | Pin Mega | Note |
|---|---|---|
| Butée Y | 3 | + frein électromécanique pin 7 |
| Opto ROT (fin de course carrousel) | 6 | Tour impair |
| Microswitch obturateur | 14 | |
| Butée cisaille | 15 | |
| Opto papier | 18 | |
| Bouton start | 19 | |
| Servo bras | 11 | |
| Résistances bacs | 12 | 35 °C, impulsion 10 s |
| Déclenchement flash | 45 | Via petit circuit transistor |
| Flash principal / pré-éclairage | — | RGB 100/25/12 ms |
| Matrice 6 pixels | SPI | Pré-éclairage |

## Alimentation

- Convertisseur **110/220 V** en entrée.
- 110 V AC → **24 V DC** (moteurs, drivers, exit board).
- 110 V AC → **12 V + 5 V DC** (logique, capteurs, Pi selon câblage).
- *(Références et puissances exactes : à préciser — voir page À compléter.)*

## Éclairage photo

- **3 flashs** : 2 haut + 1 bas.
- Pré-éclairage RGB (durées 100/25/12 ms) + matrice 6 pixels (SPI).
- Affichage local : **LCD 20×4** + encodeur rotatif (menus de calibration).

## Documents de référence

- `doc/MKS GEN_L V2.1_*.pdf` — schémas, pinout, gabarit de perçage.
- `doc/WiringDetails.ods` — liste des câbles 0-20.
- `doc/Flashmatik_schematic.odg` — schéma global.
- `doc/TMC2226_datasheet_rev1.10.pdf` + notes locales.
- `doc/Raspi_udev_arduino.odt` — création du symlink `/dev/flashmatik`.
