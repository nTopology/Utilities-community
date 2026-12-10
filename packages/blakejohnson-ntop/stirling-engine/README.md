# Stirling Engine

**Built with AI assistance (Claude Opus 5.5).**

A tabletop Stirling engine assembly with a finned displacer cylinder and a separate power cylinder.

![Stirling Engine](cover.gif)

## About

A tabletop Stirling engine assembly with a finned displacer cylinder and a separate power cylinder. Two connecting rods couple the displacer and power piston to a common crankshaft and flywheel. Crank Angle sets the assembly pose. Clearance checks evaluate the fit of moving parts and the space needed on the base plate.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Power Bore Diameter | real | Inside diameter of the power cylinder. The power piston is this size less twice the piston radial clearance. Min: 12 mm / Default: 16 mm / Max: 24 mm |
| Power Stroke | real | Travel of the power piston, twice the power crank radius. Min: 10 mm / Default: 16 mm / Max: 24 mm |
| Displacer Diameter | real | Outside diameter of the displacer. The displacer cylinder bore adds the displacer radial gap on each side. Min: 20 mm / Default: 26 mm / Max: 40 mm |
| Displacer Cylinder Length | real | Inside length of the displacer cylinder barrel, from the cold end cap to the start of the domed hot end. Min: 70 mm / Default: 100 mm / Max: 140 mm |
| Cold Fin Count | real | Number of cooling fins on the cold section of the displacer cylinder. Enter a whole number. Min: 3 / Default: 6 / Max: 10 |
| Flywheel Diameter | real | Outside diameter of the flywheel rim. It also sets the axis height, so the flywheel always clears the base. Min: 60 mm / Default: 90 mm / Max: 120 mm |
| Flywheel Cutout Count | real | Number of circular cutouts in the flywheel web, which leaves the same number of spokes. Enter a whole number. Min: 3 / Default: 5 / Max: 8 |
| Base Length | real | Requested length of the base plate along the cylinder axes. The plate grows automatically if the engine plus the edge margin needs more. Min: 200 mm / Default: 260 mm / Max: 340 mm |
| Base Width | real | Requested width of the base plate along the crankshaft. The plate grows automatically if the engine plus the edge margin needs more. Min: 110 mm / Default: 140 mm / Max: 200 mm |

## Use

1. Download `stirling-engine.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
