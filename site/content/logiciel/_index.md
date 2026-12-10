---
title: "Logiciel"
weight: 30
ref: "03"
---

Trois firmwares + supervision, tous dans `src/` :

## 1. Firmware principal — `src/SelfimatikV2/` (Mega 2560, C++, PlatformIO)

| Fichier | Lignes | Rôle |
|---|---:|---|
| `main.cpp` | 561 | Séquence de démarrage (LCD → drivers TMC → home des axes), boucle principale, dialogue série avec le Pi |
| `dev.cpp` | 514 | Axes ROT/Y (+ frein, séchoir) : init TMC, home, déplacements |
| `lcd.cpp` | 390 | LCD 20×4 + encodeur rotatif, menus de calibration |
| `shutter.cpp` | 255 | Obturateur |
| `parameters.cpp` | 236 | EEPROM : structure `storage` (≈ 50 paramètres), migrations `checkCode` v6→v10, `dumpParameters()` au boot |
| `paper.cpp` | 177 | Avance / coupe / sortie du papier photo |
| `scissor.cpp` | 85 | Cisaille : pas complets, 1900 mA RMS (plafonné 1,77 A), course 220 pas |
| `constants.h` | 278 | **Tous** les pins, vitesses, courses, structure `storage`, enums d'états |
| `tests.cpp` | 33 | Mode test interne |

Deux machines à états pilotent la machine (définies dans `constants.h`) :

- `PhotoState` : compteur → prise de vue → avance papier → coupe → sortie…
- `DevState` : rotation cuve → descente → agitation → sortie → séchage…

## 2. Supervision — `src/raspi/` (Raspberry Pi, Python)

| Fichier | Rôle |
|---|---|
| `main.py` | Orchestration : ouvre `/dev/flashmatik` à 115200, dialogue `QUERY` → `START`/`NO_START`, paiement, GPIO |
| `camera.py` | Acquisition photo, effets |
| `cashlessMDB.py` | Bus MDB cashless |
| `config.json` | Prix (10 €), paiement MDB on / pièces off |
| `boothlauncher.sh` | Lancement en tâche de fond (nohup) |
| `resetCB.py`, `stresstest.py`, `testgpio.py`, `activatevenv.sh` | Outils |

Déploiement sur la machine : Pi sous `/home/minutepapillons/photomaiton/` ;
firmware flashé **depuis le Pi** avec avrdude
(`-c wiring -P /dev/flashmatik`, cf. `doc/Maj_firmware_arduino.txt`), puis
`boothlauncher.sh` relancé.

## 3. Sortie papier — `src/DeliveryUnit/` (Arduino UNO, C++)

Firmware « exit board » : 1 stepper (D4) + LED (pins 8/9/7), alimenté depuis
la carte principale (24 V + 5 V). Séparé électriquement du reste.

## 4. Firmwares de banc — `src/SelfimatikV2/tests/`

Projet PlatformIO séparé par test, partageant `constants.h` du firmware
(`-I../../src`) pour reproduire l'init TMC à l'identique :

- `bench_runner/` : dispatch par série (`1` = SG2 axe Y, `2` = SG2 axe ROT, `s` = stop)
- `scissor_diag/`, `scissor_bench/` : diagnostic et sweep cisaille
- `test_rotation.cpp` : mesure du carrousel ROT (T = 4940 pas/tour)

État : identification SG2 des TMC2226 (beads `FlashMatik-ahq`).

## Paramètres EEPROM (valeurs machine)

- `checkCode` = **10** ; dump complet au boot (`dumpParameters()`, attend `TXC0`).
- Bande papier `1797/3651/5361` (série 20/20,3 cm), `scissorStepOpened=220`,
  `rotStepPair=353`, `rotStepImpair=360`, cisaille 8000/9000 (coupe ≈ 311 ms).
- Saisie/calibration via le menu LCD ; `constants.h` ne contient que les défauts.
