---
title: "3D models and files"
weight: 50
ref: "05"
---

## Source of truth

- **Fusion 360** (cloud): main design "**SelfimatikV2 v286**"
  (183 components, 564 bodies) + "**camera v195**" design (photo module).
- The git repository holds the **exports**: STEP, STL, DXF.

## STEP exports (in this documentation)

| File | Content | Size |
|---|---|---|
| [SelfimatikV2_v286.step](../../models/SelfimatikV2_v286.step) | Full machine assembly | 34 MB |
| [camera_v2.step](../../models/camera_v2.step) | "camera v195" photo module: camera, shutter, paper feed, cutter (66 components) | 3.5 MB |
| [camera.step](../../models/camera.step) | ⚠️ Earlier export (Oct.), replaced by camera_v2 | 10 MB |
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
