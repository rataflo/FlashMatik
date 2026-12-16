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
(`-c wiring -P /dev/flashmatik`, cf. [Maj_firmware_arduino.txt](https://github.com/rataflo/FlashMatik/blob/main/doc/logiciel/Maj_firmware_arduino.txt)), puis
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

## Menus de l'écran LCD (`lcd.cpp`)

Écran **LCD 20×4** piloté par un **encodeur rotatif** : on tourne pour
naviguer ou changer une valeur, on clique pour entrer ou valider. Le menu
n'est utilisable que lorsque la machine est **au repos** : aucune photo en
cours et développement arrêté ou en pause. Chaque valeur modifiée est
**enregistrée tout de suite en EEPROM**. Au démarrage, l'écran affiche
`FlashMatik V0.3 — Startup…`, puis les étapes d'initialisation.

```
Main menu
├── Manual Control   actions manuelles
├── Setup            réglages mécaniques
│   ├── Paper
│   ├── Rotation
│   ├── Y axis
│   ├── Shutter
│   ├── Scissor
│   └── Servo
├── Times            durées des bains et du pré-éclairage
└── Data             compteurs (lecture seule)
```

### Manual Control

| Entrée | Action | Condition |
|---|---|---|
| Move UP | Remonte le chariot Y de la distance « Dist pair » | Machine au repos |
| Move DOWN | Descend le chariot Y de la distance « Dist pair » | Machine au repos |
| Unpause DEV | Reprend un développement en pause, par exemple quand l'opto ROT n'a pas été trouvé (le Pi peut aussi envoyer `UNPAUSE`) | Développement en pause |
| Activate exit | Envoie une impulsion de 100 ms sur la pin 2 : départ de l'unité de sortie (UNO) | Toujours |
| Rotate | Fait faire au carrousel les 14 rotations unitaires d'un tour complet, comme pendant le développement | Machine au repos, un bras aligné sur le bac 1 |
| Spit strip | Produit une bande sans prise de vue : 3 avances « One shot », mise en position de coupe, coupe, sortie du papier, puis rembobinage | Machine au repos |

**Calibrer la rotation avec `Rotate`** : on part d'un bras aligné sur le
premier bac. Après les 14 rotations, le même bras doit être revenu sur le
premier bac. Sinon, il faut corriger « Step pair » et « Step impair » dans
Setup → Rotation.

### Setup

| Sous-menu | Champ | Rôle | Plage | Défaut |
|---|---|---|---|---|
| **Paper** | One shot | Pas entre deux poses | 0–5000 | 1240 |
| | Paper cut | Pas jusqu'à la position de coupe | 0–6000 | 2520 |
| | Paper out | Pas pour sortir la bande | 0–6000 | 3700 |
| | Delta first | Pas après détection par l'opto papier, avant la 1re pose | 0–2000 | 960 |
| | Speed / Accel feed | Vitesse et accélération de l'avance | 100–5000 | 1000 / 800 |
| | Speed / Accel out | Vitesse et accélération de la sortie | 100–5000 | 1000 / 1500 |
| **Rotation** | Stp center | Décalage pour centrer le bras après l'opto | −5000–5000 | 25 |
| | Stp exit | Pas de rotation pour la position de sortie | 0–5000 | 20 |
| | Step pair / Step impair | Pas de rotation entre deux positions | 100–2000 | 353 / 400 (machine : 353 / 360) |
| | Speed / Accel rot | Vitesse et accélération de la rotation | 50–2000 | 300 / 300 |
| **Y axis** | Speed / Accel Y | Remontée | 100–10000 | 2800 / 800 |
| | Speed / Accel down | Descente dans le bac | 100–10000 | 3000 / 1500 |
| | Agit speed / accel | Agitation | 100–10000 | 3000 / 1000 |
| | Agit steps | Amplitude de l'agitation | 10–1000 | 175 |
| | Dist Y | Course complète | 0–10000 | 1555 |
| | Dist pair / Dist impair | Profondeur de descente selon le bac | 0–10000 | 1537 / 1450 |
| | Dist exit | Course à la sortie | 0–1000 | 102 |
| | Speed / Accel init | Mise à l'origine au démarrage | 100–5000 | 1000 / 400 |
| | Manual speed / accel | Mouvements de Manual Control | 10–1000 | 500 / 100 |
| **Shutter** | Speed / Accel | Rotation de l'obturateur | 100–5000 | 800 / 400 |
| | Step rev | Pas par tour d'obturateur | 100–1000 | 215 |
| | Flash ms | Durée de l'impulsion flash (pin 45) | 1–200 ms | 20 ms |
| **Scissor** | Speed / Accel | Cisaille, en pas complets | 1000–20000 | 8000 / 9000 |
| | Step open | Course d'ouverture | 50–2000 | 220 |
| **Servo** | Pos idle | Position de repos | 0–180° | 10 |
| | Open begin / end | Ouverture des bras | 0–180° | 10 / 125 |
| | Close begin / end | Fermeture des bras | 0–180° | 140 / 35 |
| | Time ms | Temps laissé au servo | 0–10000 | 1500 |

Les défauts sont ceux de `constants.h`. Une fois la machine calibrée, ce
sont les valeurs en EEPROM qui comptent (voir plus bas).

### Times

| Champ | Rôle | Plage | Défaut |
|---|---|---|---|
| Tank 1/3/5/../13 | Durée de bain des bacs impairs | 1–480 s | 25 s |
| Tank 2/4/../14 | Durée de bain des bacs pairs | 1–480 s | 20 s |
| Drip time | Égouttage après chaque bain | 5–480 s | 5 s |
| Red / Green / Blue time | Durées du pré-éclairage RGB (NeoPixel, pin 4) | 0–1000 ms | 100 / 25 / 12 ms |

### Data

En lecture seule : **Total** (nombre de bandes produites depuis toujours),
**Counter 1** et **Counter 2**. Ces trois compteurs augmentent de 1 à chaque
bande. Les entrées « Erase counter 1 » et « Erase counter 2 » remettent un
compteur à zéro.

<div class="note">Le code définit aussi un menu <strong>Shot</strong> : temps
de pose 1/4, 1/2, 1 s ou Bulb, nombre d'expositions, flashs on/off, réglage
pose par pose (Shot 1–4) et mode double exposition. Ce menu n'est
<strong>pas branché sur le Main menu</strong>, il est donc inaccessible depuis
l'écran. C'est cohérent avec le ticket <code>FlashMatik-y7s</code> sur les
paramètres d'exposition inutilisés.</div>

## Paramètres EEPROM (valeurs machine)

- `checkCode` = **10** ; dump complet au boot (`dumpParameters()`, attend `TXC0`).
- Bande papier (20 × 4,x cm) : `1797/3651/5361` pas (série 20/20,3 cm), `scissorStepOpened=220`,
  `rotStepPair=353`, `rotStepImpair=360`, cisaille 8000/9000 (coupe ≈ 311 ms).
- Saisie/calibration via le menu LCD ; `constants.h` ne contient que les défauts.
