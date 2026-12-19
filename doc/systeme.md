# FlashMatik — Description du système

> Document de référence, maintenu à la main (Markdown, modifiable).
> Source de vérité : le code (`src/`) et les mesures au banc. En cas de divergence, le code gagne — mettre à jour ce document.

---

## 1. Description du code

### 1.1 Arborescence du dépôt

```
FlashMatik/
├── src/
│   ├── SelfimatikV2/          FIRMWARE PRINCIPAL (Arduino Mega 2560)
│   │   ├── platformio.ini     cible megaatmega2560, libs TMCStepper + AccelStepper
│   │   ├── src/               le firmware (≈ 2800 lignes)
│   │   └── tests/             firmwares de banc (bench_runner, scissor_diag,
│   │                          scissor_bench, test_rotation) — README local
│   ├── raspi/                 CÔTÉ RASPBERRY PI (Python)
│   │   ├── main.py            orchestration machine (QUERY/START, paiement, GPIO)
│   │   ├── camera.py          stream MJPEG de la caméra de nuit (développement)
│   │   ├── cashlessMDB.py     bus MDB cashless
│   │   ├── config.json        prix, paiement (mdb on / pièces off)
│   │   ├── boothlauncher.sh   lancement en tâche de fond (nohup)
│   │   ├── resetCB.py, stresstest.py, testgpio.py, activatevenv.sh
│   │   └── old/               anciens main.py
│   └── DeliveryUnit/          firmware de l'unité de SORTIE PAPIER (Arduino UNO
│                              "exit board" : stepper STEP 8/DIR 9/EN 7,
│                              départ sur D4, LED D13)
├── 3D/                        pièces 3D (dxf, models, stl)
├── design/                    graphisme (stickers, découpes DXF, PDF/SVG)
├── doc/                       présent document + docs par thème (cf. doc/README.md)
├── .beads/                    suivi des travaux (bd)
└── AGENTS.md / CLAUDE.md      conventions agent (mode conservateur)
```

### 1.2 Firmware Mega — `src/SelfimatikV2/src/`

| Fichier | Lignes | Rôle |
|---|---|---|
| `main.cpp` | 620 | Séquence de démarrage (LCD → drivers TMC → home des axes), boucle principale, dialogue série avec le Pi |
| `dev.cpp` | 510 | Axes ROT/Y (+ frein), affectation des 14 bacs, 2e exposition, signal de sortie : init TMC **identique pour tous les drivers** (`rms_current`, `microsteps`, `pwm_autoscale`, `en_spreadCycle`, `tbl/hend/hstrt`), home, déplacements |
| `lcd.cpp` | 435 | LCD 20×4 + encodeur rotatif, menus de calibration |
| `shutter.cpp` | 260 | Obturateur |
| `parameters.cpp` | 236 | **EEPROM** : structure `storage` (≈ 50 paramètres), migrations `checkCode` (v6→v10), `dumpParameters()` au boot (attend `TXC0`, pas de `delay`) |
| `paper.cpp` | 177 | Avance du papier depuis le rouleau (4 poses), mise en position de coupe |
| `scissor.cpp` | 85 | Cisaille : **pas complets** (`microsteps(0)`), `rms_current(1900)` (plafonné 1,77 A), course 220 pas |
| `constants.h` | 286 | **Tous** les pins, vitesses, courses, structure `storage`, enums d'états |
| `tests.cpp` | 33 | Mode test interne |

Deux machines à états pilotent la machine (définies dans `constants.h`) :
- `PhotoState` : 4 prises de vue avec avance du papier entre chaque → coupe de la bande → transfert vers le développement.
- `DevState` : rotation → descente → agitation → remontée → égouttage → sortie au bac 14.

### 1.3 Côté Pi — `src/raspi/`

- **`main.py`** : point d'entrée. Ouvre `/dev/flashmatik` à 115200 (symlink udev,
  doc `doc/logiciel/Raspi_udev_arduino.odt`), dialogue `QUERY` → `START`/`NO_START`,
  gère cashless MDB (`cashlessMDB.py`) et/ou pièces (impulsions GPIO 14),
  log dans `log.txt`.
- **`camera.py`** : stream MJPEG (picamera2) de la **caméra de nuit** qui filme le
  développement. Ce n'est pas la prise de vue : la photo est argentique.
- **`config.json`** : `price: 1000` (10 €), `cashless_mdb: true`, `coin_acceptor: false`.
- **Déploiement sur la machine** (cf. `doc/logiciel/Maj_firmware_arduino.txt`) :
  le Pi vit dans `/home/minutepapillons/photomaiton/` ; le firmware est flashé
  **depuis le Pi** avec avrdude (`-c wiring -P /dev/flashmatik`), puis
  `boothlauncher.sh` relancé en `nohup`.

### 1.4 Firmwares de test — `src/SelfimatikV2/tests/`

Projet PlatformIO séparé par test, qui **partagent `constants.h` du firmware**
(`-I../../src`) pour reproduire l'init TMC à l'identique :
- **`bench_runner/`** : dispatch par série — `1` = SG2 axe Y, `2` = SG2 axe ROT, `s` = stop.
- **`scissor_diag/`**, **`scissor_bench/`** : diagnostic et sweep cisaille.
- **`src/test_rotation.cpp`** : mesure du carrousel ROT (T = 4940 pas/tour).

---

## 2. Vue globale

FlashMatik est une **cabine photo argentique automatique** (self-service) : le client
se place, la caméra (objectif + miroir) expose directement le **papier photo** — pas
de pellicule. Le papier vient d'un **rouleau**, reçoit 4 poses, puis est **coupé en
bande de 20 × 4,x cm avant le développement**. La bande traverse le carrousel de
chimie (7 bras, 14 bacs de 2,25 L), puis l'unité de sortie la restitue.

```
┌────────────────────────────┐   USB 115200            ┌─────────────────────────────┐
│   RASPBERRY PI (supervision)│ ◄──────────────────────► │  CARTE PRINCIPALE MKS GEN_L V2.1 │
│                            │  /dev/flashmatik (CH340)  │  (Arduino MEGA 2560 intégré)     │
│  main.py   : orchestration │   (connecteur optique     │   firmware SelfimatikV2         │
│  camera.py : prises de vue │    d'isolement entre les  │                             │
│  cashless  : paiement MDB  │    deux cartes)           │  axes : ROT, Y, PAPER,        │
│  pièces    : GPIO 14       │                           │  SCISSOR, SHUTTER + servo,     │
│  caméra nuit (dev, HDMI)   │                           │  flash, pré-éclairage, LCD     │
└────────────────────────────┘                           └───────┬─────────────┬─────────┘
                                             UART 115200 (SW)   │             │ 24V DC
                                                                ▼             ▼
                                                   TMC2226 x5 (X/Y/Z/E0/E1)  alimentations :
                                                                ▼             24V / 12V / 5V DC
                                                        moteurs + capteurs

+ carte secondaire "exit board" (ARDUINO UNO, firmware DeliveryUnit) :
  sortie papier fin de développement (stepper STEP 8 / DIR 9, départ sur D4 donné
  par la pin 2 de la Mega), alimentée depuis la carte principale (24V + 5V).
  Séparée électriquement du reste.
```

- **Pi** : paiement, séquence client, caméra de nuit du développement.
- **Mega** : toute la mécanique en temps réel.
- **Drivers** : 5 × TMC2226 en UART ; le firmware n'en **écrit** qu'au boot
  (fire-and-forget) et **ne les lit pas** en production — la voie lecture
  n'est exploitée qu'au banc (cf. `FlashMatik-ahq.1`).

## 3. Mécanique — les axes

| Axe | Rôle | Moteur | Recadrage (home) | Valeurs clés |
|---|---|---|---|---|
| **ROT** | Carrousel de cuves (**7 bras / 14 cuves** machine actuelle ; manuel V1.0 = 6 bras / 12 bacs) | NEMA17 sur `sptNemaRot`, pignon 17 dents en prise directe sur la couronne 105 dents de `sptArms_7` (pas de courroie) | Opto H2010 (pin 6) | 4940 pas/tour ; 353 (pair) / 360 (impair, valeur machine) pas/position |
| **Y** | Carrier : descente sous bac, agitation, remontage | NEMA17 avec frein, sur `sptStepperY` (haut gauche de la colonne) | Butée (pin 3) + frein électromécanique (pin 7) | 1555 pas pleine course ; 175 pas d'agitation ; 102 pas en sortie |
| **PAPER** | Avance du papier depuis le rouleau (boîte papier), train 20T/60T (×3/2), synchronisée par courroie avec le feed down | NEMA17 | Opto papier (pin 18) | 1797 / 3651 / 5361 pas (bande 20,0 cm, série 20/20,3 — EEPROM) |
| **SCISSOR** | **Lame de cutter** actionnée par stepper (feed down) : coupe la bande avant le développement | **NEMA17 65 Ncm / 2,1 A** (StepperOnline, 60 mm), courroie 158-2GT 40T→20T (×2), arbre Ø 8 sur 2 roulements 608, puis courroie 20T du chariot porte-lame | Butée (pin 15) | **220 pas complets** = course machine ; MRES=8 forcé |
| **SHUTTER** | Obturateur (temps d'exposition) | NEMA17 | Microswitch (pin 14) | 215 pas/tour |
| **EXIT** | Sortie papier fin de développement — **Arduino UNO** (DeliveryUnit) | NEMA17 (UNO, STEP 8 / DIR 9) | — | cf. `src/DeliveryUnit/` ; départ par la pin 2 de la Mega |
| **SERVO** | **Ouverture / fermeture des bras** (pin 11) | Servo MG996R | Positions EEPROM | idle/open/close (10…140) |

Autres éléments :
- **Bras** (×7, tous dans Fusion depuis SelfimatikV2 v292) : 2 tubes inox Ø 6 par bras (≈ 98 mm), enchâssés dans le
  moyeu unique rotArm = `sptArms_7` (découpe au profil avec `3D/stl/tools/cutToolForRod`, lame de cutter trapézoïdale), cart à 2 LM6UU pris en sandwich
  qui glisse sur les barres et porte `arm_short`, avec le carrier (`carrier_Min1mm_gap1mm`) vissé côté extérieur ; butée `stopper_new` au bout. Ouverture / fermeture : servo → engrenage →
  chariot `cartWithGear` (`armOpener`), dont le doigt pousse ou tire la vis du bras (≈ 34 mm). Deux positions tenues par des
  **aimants rectangulaires de 1 mm d'épaisseur** enchâssés dans `sptArms_7`, dans le chariot du bras (2 faces) et dans le bout du bras
  (`stopper_new`). Sorti : reçoit la bande et plonge dans les bacs ; rentré (vide) : descend au centre, hors des bacs (rayon 126 mm contre 128,5 mm).
  Le bout du bras (`posPen_vertical`) passe devant l'opto ROT, placé au-dessus du feed down. **Toute la visserie est en inox** (RA-4 corrosive, même pour l'alu) ; profilé alu X/Y de 500 mm verni ; moteurs pas à pas
  à protéger par une couche de vernis en bombe (ils rouillent vite avec le RA-4).
- **Bacs de chimie** : 14 bacs de **2,25 L** achetés chez Autofoto Barcelona ; 3 bacs chauffés
  à 35 °C par une ceinture chauffante Autofoto (recommandée) ou des résistances d'aquarium
  (non pilotées par le firmware) ; bain pair/impair (25/20 s), goutte à goutte
  (5 s) — EEPROM. **Pas de séchoir.**
- **Chimie couleur — RA-4 par inversion** (`dev.cpp`) : bacs 1–2 révélateur **N&B** (type
  Ilford PQ ou Multigrade), 3–5 eau, 6 eau + **2e exposition** (lumière, pin 8),
  7–8 révélateur couleur, 9 eau, 10–11 blix, 12–14 eau → sortie.
- **Chimie N&B** : recette **Slavich**, même révélateur N&B (affectation des bacs à préciser).
- **Capteurs** : butée Y (3), butée shutter (14), butée cisaille (15), opto ROT (6),
  opto papier (18), bouton start (19).
- **Sorties** : départ sortie papier vers l'UNO (2), 2e exposition (8).
- **Éclairage photo** : **3 flashs Godox** (2 en haut, 800 Ws chez le concepteur mais 2 × 400 Ws suffisent ; 1 en bas, un Godox MS200 de 200 Ws, optionnel) — déclenchement pin 45 (via petit
  circuit transistor) + pré-éclairage RGB NeoPixel 6 LED (pin 4, 100/25/12 ms) + matrice
  LED (LedControl, pins 5/51/52).

## 4. Matériel — modèles

| Composant | Modèle / référence |
|---|---|
| Carte principale | **MKS GEN_L V2.1** (schémas PDF dans `doc/electronique/mks-gen-l/`) : intègre le Mega 2560 (USB CH340, COM14), les 5 drivers et les sorties steppers X/Y/Z/E0/E1 — alimentée en **24 V DC** |
| Unité sortie papier | **Arduino UNO** ("exit board", firmware DeliveryUnit) |
| Supervision | **Raspberry Pi** (modèle : à préciser), câblé en USB à la carte principale via connecteur optique d'isolement |
| Drivers stepper | **TMC2226** DIP-8, R_SENSE 110 mΩ, UART (cœur de registres TMC2208) |
| Courant max / driver | IRUN=31 → **1,77 A RMS / 2,5 A peak** (R_SENSE 0,11) |
| Moteurs | **NEMA17** partout : SHUTTER, PAPER et SCISSOR = plus gros NEMA17 StepperOnline (65 Ncm, 2,1 A, ≈ 17HS24-2104S) ; Y = StepperOnline **17BK05-07** avec frein (72 Ncm, 2,0 A, frein 24 V 0,5 Nm sur la pin 7) ; ROT = NEMA17 standard récupéré sur une Tevo Tarantula |
| Courroies | GT2 6 mm ; axe Y en courroie ouverte tenue par des colliers sur le chariot, boucle ≈ 980 mm ; cutter 158-2GT + ≈ 426 mm ; papier ≈ 200 mm ; obturateur à mesurer ; aucune courroie sur la rotation (longueurs ≈ calculées d'après le modèle) |
| Visserie | M3 six pans creux (trous Ø 3,2) dans des inserts à chaud (trous Ø 4,2) ; M5 pour les grosses pièces sur la structure (à confirmer) |
| Impression 3D | Creality K2 Plus, PETG noir, profil « Strength », couche 0,2 mm, buse 0,4 mm |
| Affichage local | LCD **20×4** + encodeur rotatif |
| Paiement | Cashless **MDB** (Pi) ; accepte-pièces impulsions (GPIO 14, option) |
| Caméras | Prise de vue **argentique** (objectif + miroir sur le papier) + **caméra de nuit** sur le développement (Pi, `camera.py`, affichable en HDMI à l'arrière) — modèles : à préciser |
| Papier | Rouleau, coupé en bandes de **20 × 4,x cm** (4 poses) avant le développement |
| Alimentation | Convertisseur 110/220 V ; 110 V AC → **24 V DC** (MKS GEN_L : 24 V confirmé) ; 110 V AC → **12 V + 5 V DC** |
| Câblage / schémas | `doc/electronique/WiringDetails.ods` (câbles 0-20), `doc/electronique/Flashmatik_schematic.odg`, manuel `doc/manuel/FlashMatik_Manuel.odt` V1.0 |

**UART TMC2226 (Mega ↔ driver)**

| Axe | Mega TX→DI | Mega RX←DO | STEP | DIR | ENABLE |
|---|---|---|---|---|---|
| ROT | A5 | A10 | A6 | A7 | A2 |
| Y | 40 | A9 | A0 | A1 | 38 (+ frein 7) |
| PAPER | 20 | 12 | 36 | 34 | 30 |
| SCISSOR | 42 | A11 | 46 | 48 | A8 |
| SHUTTER | 44 | A12 | 26 | 28 | 24 |

## 5. Calibration (EEPROM)

- `checkCode` **10** ; dump complet au boot (`dumpParameters()`).
- Valeurs machine actuelles : bande `1797/3651/5361` (série 20/20,3 cm),
  `scissorStepOpened=220`, `rotStepPair=353`, `rotStepImpair=360` (volontaire),
  cisaille 8000/9000 (coupe ≈ 311 ms au banc).
- Menu LCD pour saisir/calibrer ; les `constants.h` ne sont que les **défauts**.

## 6. Autres

- **Tests banc** : `tests/README.md` (protocoles). État en cours : identification SG2
  des TMC2226 (beads `FlashMatik-ahq` + bug `FlashMatik-ahq.1` : lectures DRV_STATUS
  mortes au mouvement — sondes instrumentées prêtes à flasher).
- **3D / graphisme** : `3D/` (pièces imprimées), `design/` (stickers, DXF, PDF).
- **Docs de référence** : `doc/` rangé par thème (index : `doc/README.md`) — manuel `manuel/FlashMatik_Manuel.odt` **V1.0** (description,
  mise en service ; ⚠️ daté : décrit 6 bras / 12 bacs, la machine actuelle en a 7/14),
  `electronique/` (schéma ODG, `WiringDetails.ods` câbles 0-20, PDF MKS, datasheets TMC2226),
  `logiciel/Maj_firmware_arduino.txt` (maj firmware depuis le Pi : avrdude `-c wiring`),
  `logiciel/Raspi_udev_arduino.odt` (symlink `/dev/flashmatik`).
- **Conventions** : `AGENTS.md` / `CLAUDE.md`.
- **À préciser** : modèle de Pi, objectif et caméra de nuit, mécanisme de paiement MDB,
  recette Slavich (affectation des bacs, dilutions), liste des 3 bacs chauffés.
