---
title: "FlashMatik — cabine photo automatique"
---

**FlashMatik** (machine « Selfimatik ») est une cabine photo **autoportrée et
autonome** : le client se place, paie (cashless MDB ou pièces), la machine
expose, **développe la pellicule 35 mm sur place** (chimie chaude), coupe,
sèche et restitue la photo.

## Architecture globale

```
┌────────────────────────────┐   USB 115200            ┌──────────────────────────────┐
│   RASPBERRY PI (supervision)│ ◄──────────────────────► │  CARTE PRINCIPALE MKS GEN_L V2.1 │
│  main.py   : orchestration │   /dev/flashmatik (CH340)│  (Arduino MEGA 2560 intégré)     │
│  camera.py : prises de vue │   + connecteur optique   │  firmware SelfimatikV2           │
│  cashless  : paiement MDB  │     d'isolement          │  axes : ROT, Y, PAPER,           │
│  pièces    : GPIO 14       │                          │  SCISSOR, SHUTTER + servo         │
└────────────────────────────┘                          └───────┬──────────────────────────┘
                                          UART 115200 (SW)      │             │ 24V DC
                                                                 ▼             ▼
                                                    TMC2226 ×5        alimentations 24/12/5 V DC

+ carte secondaire « exit board » (Arduino UNO, firmware DeliveryUnit) :
  sortie papier fin de développement (stepper UNO D4)
```

| Bloc | Contenu |
|---|---|
| [Mécanique](mecanique/) | Les 7 axes, carrousel de cuves, BOM, pièces imprimées |
| [Électronique](electronique/) | MKS GEN_L, TMC2226, pins, capteurs, alimentation, flashs |
| [Logiciel](logiciel/) | Firmware Mega (C++), Raspberry Pi (Python), UNO, déploiement |
| [Chimie](chimie/) | Process RA4 et noir et blanc, bacs chauffés |
| [Modèles 3D](modeles/) | STEP, STL, DXF, bibliothèque Fusion 360 |
| [À compléter](questions/) | ❓ Questions ouvertes — **réponds ici**, réponses exportables |

## Statut

- **V1** de la documentation publique, générée depuis le dépôt git et le design
  Fusion 360 « SelfimatikV2 v286 » (183 composants).
- Objectif : **tout open source** (mécanique, électronique, logiciel, chimie).
- Les valeurs « machine » (EEPROM) priment sur les défauts du code ; en cas de
  divergence, le code et les mesures au banc gagnent.
