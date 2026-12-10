# Spinal Implant

**Built with AI assistance (Claude Opus 5.5).**

A porous lumbar interbody cage: a lordotic wedge with toothed endplate faces, a solid perimeter, a graft window, and a sheet-gyroid core.

![Spinal Implant](cover.gif)

## About

A porous lumbar interbody cage: a lordotic wedge with toothed endplate faces, a solid perimeter, a graft window, and a sheet-gyroid core.

The footprint and graft window are rounded rectangles. The top face rises with the lordosis angle, and a sawtooth on both faces makes the anti-migration teeth. Solid walls run around the perimeter and the window, an inserter hole goes through the posterior wall, and the space between the walls is a sheet gyroid written as field math.

Lattice porosity, solid fraction and pore size come from closed-form gyroid estimates, along with the graft window volume.

Design checks flag the modeled pore-size band, the minimum sheet thickness, and clearance between the window and the perimeter wall.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Cage Width | real | Lateral width, x. Min: 24 mm / Default: 28 mm / Max: 34 mm |
| Cage Depth | real | Anterior-posterior depth, y. Min: 18 mm / Default: 22 mm / Max: 26 mm |
| Posterior Height | real | Height at the posterior wall. Min: 8 mm / Default: 11 mm / Max: 15 mm |
| Lordosis Angle | real | Wedge angle, taller anteriorly. Min: 0 deg / Default: 6 deg / Max: 12 deg |
| Wall Thickness | real | Solid perimeter and window walls. Min: 1.2 mm / Default: 1.5 mm / Max: 2.5 mm |
| Window Fraction | real | Graft window size as a fraction of the footprint. Min: 0.3 / Default: 0.4 / Max: 0.5 |
| Cell Size | real | Gyroid cell size. Min: 1.6 mm / Default: 2 mm / Max: 2.2 mm |
| Sheet Thickness | real | Gyroid sheet thickness. Min: 0.3 mm / Default: 0.35 mm / Max: 0.5 mm |
| Tooth Height | real | Height of the anti-migration teeth on both endplate faces. Min: 0.3 mm / Default: 0.6 mm / Max: 1 mm |

## Use

1. Download `spinal-implant.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
