---
title: "3D models and files"
weight: 50
ref: "05"
---

## Source of truth

- **Fusion 360** (cloud): main design "**SelfimatikV2 v292**"
  (209 components, 730 bodies) + "**camera v197**" design (photo module).
- Illustrations: [animations](../mecanique/animations/), [full and exploded views](../mecanique/eclates/).
- The git repository holds the **exports**: STEP, STL, DXF.

## STEP exports (in this documentation)

| File | Content | Size |
|---|---|---|
| [SelfimatikV2_v292.step.zip](../../models/SelfimatikV2_v292.step.zip) | Full machine assembly: 7 arms, Y and rotation motors in place, Y, cutter and paper belts | 14 MB (79 MB unzipped) |
| [camera_v197.step](../../models/camera_v197.step) | "camera v197" photo module: camera, shutter, paper feed, cutter and its drive (72 components) | 9 MB |
| [camera.step](../../models/camera.step) | ⚠️ Earlier export (Oct.), replaced by camera_v197 | 10 MB |
| [exit.step](../../models/exit.step) | Paper delivery (exit board) | 3 MB |
| [sptH2010.step](../../models/sptH2010.step) | H2010 optical sensor mount | 42 KB |

## Printed parts — `3D/stl/`

⚠️ The files at the root of `3D/stl/` are **obsolete** (from before the
reorganisation). The reference folders:

| Folder | Content |
|---|---|
| `spider/` | Carousel: arm hub (sptArms_7), bearing holders, servo mount, `openCloseMechanism/` (gear, rod, cartWithGear) |
| `camera/`, `camera/housing/` | Housing, shutter (plate, ring, sptBearingShutter), lens mount, endstop, hatch |
| `feedDown/` | Cutting mechanism: frames (capot1/3_Frame, frame1/2), porteLame, sliderLame, bearing holders |
| `deliveryUnit/` | Paper delivery: structureExit, rails 1-3, shim, basStructure |
| `common/` | gearRod8mm, reinforced rollers, heater holder |
| `tests/`, `tools/` | Test parts / tooling (cutToolForRod…) |

## DXF — `3D/dxf/` and `design/`

Laser/vinyl cuts: stickers, marquee, tank shelves, LED matrix cover, camera
frame, paper box, ringFlash… (`design/` holds the final PDF/SVG files).

## Conventions

- One Fusion component ↔ one file name (without the `(Symétrie miroir)`,
  `(n)`, `vN` suffixes, which are instancing duplicates).
- McMaster parts are modelled in the design with their reference
  (see [BOM](../mecanique/bom/)); they are **not** printed.
