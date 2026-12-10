# Bolted Joint

**Built with AI assistance (Claude Opus 5.5).**

Fully parametric bolted joint: three plates clamped by a partially threaded hex head screw, two flat washers and a hex nut, with a bolted joint analysis driven by the same parameters.

![Bolted Joint](cover.gif)

## About

Fully parametric bolted joint: three plates clamped by a partially threaded hex head screw, two flat washers and a hex nut, with a bolted joint analysis driven by the same parameters. Units: IPS (in, lbf, psi). Coordinate system: origin on the bolt axis at the top face of Plate 1; +Z along the bolt axis toward the bolt head; +X along the plate length (load direction); +Y across the plate width.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Bolt Nominal Diameter | real | Major (nominal) thread diameter of the bolt. The head, washer and nut sizes are separate constants, so a larger bolt needs them changed too. Min: 0.25 in / Default: 0.25 in / Max: 0.5 in |
| Thread Pitch | real | Axial distance between adjacent thread crests (1 / threads per inch). Min: 0.0357 in / Default: 0.05 in / Max: 0.0769 in |
| Plate 1 Thickness | real | Thickness of Plate 1, the outer plate under the bolt head. Min: 0.125 in / Default: 0.375 in / Max: 0.75 in |
| Plate 2 Thickness | real | Thickness of Plate 2, the middle plate. It carries the full joint load in the opposite direction to the two outer plates. Min: 0.125 in / Default: 0.625 in / Max: 1 in |
| Plate 3 Thickness | real | Thickness of Plate 3, the outer plate on the nut side. Min: 0.125 in / Default: 0.375 in / Max: 0.75 in |
| Plate Length | real | Length of each plate along x. Min: 3 in / Default: 4 in / Max: 8 in |
| Plate Width | real | Width of each plate along y. The bolt sits on the width centerline. Min: 1.25 in / Default: 2 in / Max: 4 in |
| Plate Edge Distance | real | Distance along x from the bolt axis to the free end of each plate. The plates overlap by twice this distance. Min: 0.625 in / Default: 1 in / Max: 1.5 in |
| Washer Outer Diameter | real | Outside diameter of both flat washers. Min: 0.625 in / Default: 0.625 in / Max: 1.062 in |
| Preload Percent of Yield | real | Installed bolt preload as a percentage of the bolt's yield load (yield strength x tensile stress area). Min: 25 / Default: 66.7 / Max: 90 |
| Applied Tensile Load | real | External tensile load on the joint, per bolt, along the bolt axis. Min: 50 lbf / Default: 500 lbf / Max: 2000 lbf |
| Applied Shear Load | real | External shear load on the joint, per bolt. Plate 2 carries it one way and Plates 1 and 3 carry half each the other way (double shear). Min: 50 lbf / Default: 1000 lbf / Max: 3000 lbf |

## Use

1. Download `bolted-joint.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
