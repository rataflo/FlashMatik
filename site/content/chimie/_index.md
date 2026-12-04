---
title: "Chimie — RA4 et noir et blanc"
weight: 40
---

## Ce que la machine fait (confirmé)

Le process de développement est mécanique et piloté par le firmware
(machine à états `DevState`) :

1. Le carrousel **ROT** positionne la cuve (7 bras / 14 cuves).
2. L'axe **Y** descend la pellicule dans le bac, **agite** (175 pas) et
   remonte.
3. **3 bacs chauffés à 35 °C** (résistances type aquarium, pin 12, impulsion
   10 s) — développement, fixation, lavage.
4. Séjours : 25 s (position paire) / 20 s (impaire), goutte à goutte 5 s.
5. Séchage (séchoir) puis sortie papier (axe EXIT, UNO).

Toutes les durées/températures sont dans l'**EEPROM** (menu LCD) — les valeurs
ci-dessus sont celles de la machine actuelle.

## RA4 (couleur)

Process couleur négatif-positif. Les temps courts et la température 35 °C sont
cohérents avec un dev/fix/lavage express type « auto-process » RA4.

<div class="warn">⚠️ <strong>À confirmer</strong> : produits exacts
(développeur / fixateur / bain final), dilutions, volumes par bac, fréquence
de renouvellement. → voir <a href="../questions/">la question chimie</a>.</div>

## Noir et blanc

Le dossier de référence contient le PDF *« 150 DIY Black and White Popular
Photographic Formulas »* (`doc/`) — formules historiques DIY.

<div class="warn">⚠️ <strong>À confirmer</strong> : quelle recette est
effectivement utilisée en machine (et si la machine est configurée pour un
process N&amp;B ou RA4 en production). → voir la page
<a href="../questions/">À compléter</a>.</div>

## Sécurité (rappel général)

- Chimie photo : gants et aération ; ne pas mélanger dév/fix.
- Bacs chauffés à 35 °C : brûlure + vapeurs.
- Les résistances sont des éléments type aquarium : vérifier l'étanchéité.
