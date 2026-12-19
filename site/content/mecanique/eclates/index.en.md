---
title: "Views of the machine"
weight: 10
---

Views taken from the Fusion 360 model (SelfimatikV2 v292, camera v197). In the
exploded views, parts are spread out to show how they fit together; colours only help tell them
apart. Names `in code` are the part names in Fusion 360.

## The machine in motion

A simplified cycle, based on the model and the travel values of the firmware:
311 mm travel, 35 mm agitation, rotation by one tank (25.7°). Speeds are not
real. Arm opening and the waiting time between baths are not shown. The tanks
and the delivery unit are transparent so that the strips can be seen.

![Machine in motion](../../../images/mouvements-en.gif)

## Full machine

<div class="vues">

![Front, left side](../../../images/machine-avant-gauche.jpg)

![Front, right side](../../../images/machine-avant-droite.jpg)

![Rear, left side](../../../images/machine-arriere-gauche.jpg)

![Rear, right side](../../../images/machine-arriere-droite.jpg)

</div>

Front, left side · Front, right side · Rear, left side · Rear, right side.

| No. | Part |
|---:|---|
| 1 | Housing |
| 2 | Paper roll magazine (`paperBox`) |
| 3 | Shutter |
| 4 | Paper feed and cutter |
| 5 | Arm opener |
| 6 | Y column and 7-arm carousel |
| 7 | Paper delivery |
| 8 | 14 tanks of 2.25 L |

## Housing

![Housing](../../../images/boitier-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | Roll magazine `paperBox` |
| 2 | Top panel |
| 3 | Bottom panel |
| 4 | Front panel |
| 5 | Counter frame |
| 6 | Rear panel |
| 7 | Left panel |
| 8 | Right panel |
| 9 | Partition |
| 10 | Lid brackets `lidFix1` to `3` |
| 11 | Lens mount `sptObjectif1` |
| 12 | Mirror and its mount |

## Shutter

![Shutter](../../../images/obturateur-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | `plaqueObturateur` |
| 2 | `obturator` disc |
| 3 | `bagueObturateur` |
| 4 | Nut and washer |
| 5 | 5972K91 bearing |
| 6 | Ø 8 mm shaft |
| 7 | `sptBearingShutter` |
| 8 | 5972K91 bearing |
| 9 | `endstopShutter` |
| 10 | GT2 pulley on the shaft |
| 11 | GT2 belt |
| 12 | 40T motor pulley |
| 13 | NEMA17 motor |
| 14 | Endstop microswitch |

## Paper feed

![Paper feed](../../../images/avance-papier-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | NEMA17 motor |
| 2 | 20T pulley |
| 3 | GT2 belt ≈ 200 mm |
| 4 | 60T pulley |
| 5 | 5972K91 bearing |
| 6 | `sptZZ6008` |
| 7 | Ø 8 mm shafts |
| 8 | `structPaperFeeder` |
| 9 | Rollers and `gearRod8mm` gear |
| 10 | `trappePaperFeeder` |
| 11 | `knobPaper` knob |

## Paper feed-down

![Paper feed-down](../../../images/descente-papier-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | `backUp` |
| 2 | `upFront` |
| 3 | `backDown` |
| 4 | `downFront` |
| 5 | Ø 8 mm shafts |
| 6 | Rollers |
| 7 | Bearing mounts `sptBearing1` and `2` |
| 8 | GT2 belt, synchronised with the paper feed |
| 9 | GT2 pulley |

## Cutter

The motor drives the intermediate shaft (7) through the short belt (4); the shaft pulls the blade cart through the long belt (10).

![Cutter](../../../images/cutter-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | NEMA17 motor |
| 2 | `frame2` |
| 3 | 40T pulley |
| 4 | 158-2GT belt |
| 5 | 20T pulley |
| 6 | 608 bearing |
| 7 | Ø 8 mm shaft, ≈ 63 mm |
| 8 | 20T pulley |
| 9 | 608 bearing |
| 10 | Cart belt, ≈ 426 mm |
| 11 | Smooth tensioner |
| 12 | 20T return pulley |
| 13 | Ø 8 mm shaft |
| 14 | Ø 6 × 173 mm rods |
| 15 | 2 LM6UU |
| 16 | `sliderLame` |
| 17 | Utility blade |
| 18 | `porteLame` |

## Carousel

![Carousel](../../../images/carrousel.jpg)

| No. | Part |
|---:|---|
| 1 | 14 tanks |
| 2 | 7 arms with their carrier |
| 3 | `sptArms_7` hub |
| 4 | Rotation motor |
| 5 | `sptNemaRot` |
| 6 | Y motor with brake 17BK05-07 |
| 7 | `sptStepperY` |
| 8 | 500 mm aluminium extrusion |

## Arm (×7)

The two cart halves clamp the LM6UU bearings and the top of the arm. The carrier bolts to the outer side of the arm.

![Arm (×7)](../../../images/bras-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | `sptArms_7` hub |
| 2 | 2 stainless tubes Ø 6 mm, ≈ 98 mm |
| 3 | `sptLM6U_Upper_tight_1mm` |
| 4 | 2 LM6UU |
| 5 | `sptLM6U_Lower_tight_1mm` |
| 6 | Stainless M3 screw |
| 7 | `arm_short` |
| 8 | `carrier_Min1mm_gap1mm` |
| 9 | `stopper_new` |
| 10 | `posPen_vertical` |

## Carousel rotation

No belt: the pinion (3) meshes directly with the ring of the hub (4).

![Carousel rotation](../../../images/rotation-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | NEMA17 motor |
| 2 | `sptNemaRot` |
| 3 | 17-tooth pinion |
| 4 | `sptArms_7` hub, 105-tooth ring |
| 5 | 6814-2RS bearing |
| 6 | `carriageSlider` |
| 7 | Guide wheels on the extrusion |

## Y axis

The open belt is closed on the carriage with zip ties (not shown).

![Y axis](../../../images/axe-y-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | Motor with brake 17BK05-07 |
| 2 | `sptStepperY` |
| 3 | GT2 pulley |
| 4 | GT2 belt, loop ≈ 980 mm |
| 5 | 500 mm aluminium extrusion |
| 6 | Lower idler `PulleyGT2NoTeeth` |
| 7 | `sptStructSpider` |

## Y motor with brake (17BK05-07)

StepperOnline **17BK05-07**: 42.2 × 42.2 × 60.1 mm + 32 mm brake, 72 Ncm, 2.0 A, 24 V 0.5 Nm brake. [Drawing](https://www.oyostepper.com/images/upload/File/17BK05-07.pdf).

![Y motor with brake (17BK05-07)](../../../images/moteur-y-17bk05-07.jpg)

## Arm opener

![Arm opener](../../../images/ouvreur-eclate.jpg)

| No. | Part |
|---:|---|
| 1 | `sptServo` |
| 2 | MG996R servo |
| 3 | Servo horn |
| 4 | `gear` |
| 5 | `cartWithGear` |
| 6 | 4 LM6UU |
| 7 | 2 rods ≈ 317 mm |
| 8 | `sptRod` |

## Paper delivery

The rollers and belts of the delivery unit still have to be repositioned in the model: they are not shown.

![Paper delivery](../../../images/sortie-papier.jpg)

| No. | Part |
|---:|---|
| 1 | `structureExit` |
| 2 | `exit_bottom_autophotoNYC` |
| 3 | `railExit3` |
