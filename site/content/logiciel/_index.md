---
title: "Logiciel"
weight: 30
ref: "03"
---

Trois firmwares + supervision, tous dans `src/` :

## 1. Firmware principal — `src/SelfimatikV2/` (Mega 2560, C++, PlatformIO)

| Fichier | Lignes | Rôle |
|---|---:|---|
| `main.cpp` | 620 | Séquence de démarrage (LCD → drivers TMC → home des axes), boucle principale, dialogue série avec le Pi |
| `dev.cpp` | 510 | Axes ROT/Y (+ frein), affectation des 14 bacs, 2e exposition, signal de sortie : init TMC, home, déplacements |
| `lcd.cpp` | 435 | LCD 20×4 + encodeur rotatif, menus de calibration |
| `shutter.cpp` | 260 | Obturateur |
| `parameters.cpp` | 236 | EEPROM : structure `storage` (≈ 50 paramètres), migrations `checkCode` v6→v10, `dumpParameters()` au boot |
| `paper.cpp` | 177 | Avance du papier depuis le rouleau (4 poses), mise en position de coupe |
| `scissor.cpp` | 85 | Cisaille : pas complets, 1900 mA RMS (plafonné 1,77 A), course 220 pas |
| `constants.h` | 286 | **Tous** les pins, vitesses, courses, structure `storage`, enums d'états |
| `tests.cpp` | 33 | Mode test interne |

Deux machines à états pilotent la machine (définies dans `constants.h`) :

- `PhotoState` : 4 prises de vue avec avance du papier entre chaque → coupe de la bande → transfert vers le développement.
- `DevState` : rotation → descente → agitation → remontée → égouttage → sortie au bac 14.

## 2. Supervision — `src/raspi/` (Raspberry Pi, Python)

| Fichier | Rôle |
|---|---|
| `main.py` | Orchestration : ouvre `/dev/flashmatik` à 115200, dialogue `QUERY` → `START`/`NO_START`, paiement (MDB ou pièces GPIO 14) |
| `camera.py` | Stream MJPEG (picamera2) de la **caméra de nuit** qui filme le développement. Ce n'est pas la prise de vue : la photo est argentique. |
| `cashlessMDB.py` | Bus MDB cashless |
| `config.json` | Prix (10 €), paiement MDB on / pièces off |
| `boothlauncher.sh` | Lancement en tâche de fond (nohup) |
| `resetCB.py`, `stresstest.py`, `testgpio.py`, `activatevenv.sh` | Outils |

Déploiement sur la machine : Pi sous `/home/minutepapillons/photomaiton/` ;
firmware flashé **depuis le Pi** avec avrdude
(`-c wiring -P /dev/flashmatik`, cf. `doc/Maj_firmware_arduino.txt`), puis
`boothlauncher.sh` relancé.

## 3. Sortie papier — `src/DeliveryUnit/` (Arduino UNO, C++)

Firmware « exit board » : 1 stepper (STEP 8 / DIR 9 / ENABLE 7), départ sur
l'entrée D4 (signal envoyé par la pin 2 de la Mega), LED D13. Alimenté depuis
la carte principale (24 V + 5 V), électriquement séparé du reste.

## 4. Firmwares de banc — `src/SelfimatikV2/tests/`

Projet PlatformIO séparé par test, partageant `constants.h` du firmware
(`-I../../src`) pour reproduire l'init TMC à l'identique :

- `bench_runner/` : dispatch par série (`1` = SG2 axe Y, `2` = SG2 axe ROT, `s` = stop)
- `scissor_diag/`, `scissor_bench/` : diagnostic et sweep cisaille
- `test_rotation.cpp` : mesure du carrousel ROT (T = 4940 pas/tour)

État : identification SG2 des TMC2226 (beads `FlashMatik-ahq`).

## Paramètres EEPROM (valeurs machine)

- `checkCode` = **10** ; dump complet au boot (`dumpParameters()`, attend `TXC0`).
- Bande papier (20 × 4,x cm) : `1797/3651/5361` pas (série 20/20,3 cm), `scissorStepOpened=220`,
  `rotStepPair=353`, `rotStepImpair=360`, cisaille 8000/9000 (coupe ≈ 311 ms).
- Saisie/calibration via le menu LCD ; `constants.h` ne contient que les défauts.
