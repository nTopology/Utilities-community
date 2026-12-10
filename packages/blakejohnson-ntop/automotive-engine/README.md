# Automotive Engine

**Built with AI assistance (Claude Opus 5.5).**

A parametric inline-six engine assembly at a fixed crank angle of zero degrees.

![Automotive Engine](cover.gif)

## About

A parametric inline-six engine assembly at a fixed crank angle of zero degrees.

Bore, stroke, rod length, cylinder pitch and compression height define the cylinder layout and slider-crank placement. Journal, flywheel and valve sizes control secondary proportions.

The housing contains the cylinder bores, coolant jacket, bearing supports and head passages. Shared seeds and placement lists assemble the pistons, rods, valves and springs.

Geometric guards check selected wall separations and rod-cap clearance within the crankcase cavity.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Bore | real | Cylinder diameter; sets the transverse scale of the pistons, housing details and valvetrain. Min: 82 mm / Default: 86 mm / Max: 88 mm |
| Stroke | real | Piston travel; crank radius is half this value and rod/piston placement follows the fixed crank phase. Min: 82 mm / Default: 86 mm / Max: 90 mm |
| Rod Length | real | Connecting-rod center distance; changes rod inclination and deck height independently of stroke. Min: 140 mm / Default: 145 mm / Max: 152 mm |
| Bore Pitch | real | Cylinder center spacing; shifts the repeated components, journals and housing ends together. Min: 91 mm / Default: 91 mm / Max: 98 mm |
| Compression Height | real | Wrist-pin center to piston crown; raises the deck while retaining the shared piston-length proportion. Min: 28 mm / Default: 30 mm / Max: 32 mm |
| Main Journal Diameter | real | Main-bearing journal diameter; bearing bores and crankshaft journal radii follow this value. Min: 56 mm / Default: 60 mm / Max: 64 mm |
| Flywheel Diameter | real | Flywheel outside diameter; the ring-gear tooth pattern follows the outer radius. Min: 250 mm / Default: 280 mm / Max: 300 mm |
| Valve Size Factor | real | Valve-head scale relative to bore; 1 gives intake/exhaust diameters of 33/28 mm at an 86 mm bore. Min: 0.9 / Default: 1 / Max: 1.04 |

## Use

1. Download `automotive-engine.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
