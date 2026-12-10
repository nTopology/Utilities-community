# Pipe Elbow

**Built with AI assistance (Claude Opus 5.5).**

A butt-weld pipe elbow with weld-prep bevels, sized against internal pressure.

![Pipe Elbow](cover.gif)

## About

A butt-weld pipe elbow with weld-prep bevels, sized against internal pressure.

The centerline is a straight inlet, an arc of the bend radius and a straight outlet, joined into one curve. A circle of the outside diameter is swept along it, and the bore is everything within the inside radius of the centerline. Each end face carries a single-V bevel with a root face.

The required wall follows the ASME B31.3 pressure formula, with the Lorenz factor raising the hoop stress on the inside of the bend. The maximum allowable pressure uses the minimum wall after mill tolerance.

Validate blocks keep every input inside its stated range, the minimum wall above the required wall, and the wall thinner than the pipe radius.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Pipe Outer Diameter | real | Outside diameter of the pipe the elbow joins. 114.3 mm is NPS 4. Min: 25.4 mm / Default: 114.3 mm / Max: 219.1 mm |
| Wall Thickness | real | Nominal wall thickness of the elbow. Min: 3 mm / Default: 6 mm / Max: 20 mm |
| Bend Radius Ratio | real | Centerline bend radius over pipe outer diameter. 1.5 is a long-radius elbow, 1 a short-radius one. Min: 1 / Default: 1.5 / Max: 5 |
| Bend Angle | real | Angle the flow turns through. Min: 15 deg / Default: 90 deg / Max: 180 deg |
| Tangent Length | real | Straight length at each end of the bend. Min: 25 mm / Default: 50 mm / Max: 300 mm |
| Bevel Angle | real | Weld-prep bevel at each end, measured from the end face. 0 deg gives square ends. Min: 0 deg / Default: 37.5 deg / Max: 45 deg |
| Design Pressure | real | Internal design pressure. Min: 0.1 MPa / Default: 5 MPa / Max: 10 MPa |
| Allowable Stress | real | Allowable stress of the elbow material at design temperature. 138 MPa is carbon steel pipe near ambient. Min: 100 MPa / Default: 138 MPa / Max: 250 MPa |

## Use

1. Download `pipe-elbow.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
