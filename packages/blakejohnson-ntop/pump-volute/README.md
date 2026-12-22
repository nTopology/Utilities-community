# Pump Volute

**Built with AI assistance (Claude Opus 5.5).**

A single-scroll pump casing with an axial suction port, a rounded cutwater, and tangential discharge.

![Pump Volute](cover.gif)

## About

A single-scroll pump casing with an axial suction port, a rounded cutwater, and tangential discharge.

Impeller diameter and clearance set the central chamber. Scroll cross-sectional area grows linearly with collected flow around the circumference, reaching Flow Rate / Design Throat Velocity at the discharge. Axial width stays constant.

The throat velocity is a continuity estimate, not a pump head or efficiency prediction. Wall Thickness specifies radial and axial construction thickness; angular scroll growth means it is not a uniform normal offset. An impeller clearance envelope remains available as a hidden reference.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Impeller Diameter | real | Outside diameter of the mating impeller. Min: 100 mm / Default: 160 mm / Max: 250 mm |
| Radial Clearance | real | Gap between the impeller tip and the base scroll radius. Min: 2 mm / Default: 4 mm / Max: 8 mm |
| Axial Width | real | Internal flow-passage depth. Min: 15 mm / Default: 25 mm / Max: 45 mm |
| Flow Rate | real | Design volumetric flow; 0.006 m^3/s is 6 L/s. Min: 0.002 m^3/s / Default: 0.006 m^3/s / Max: 0.015 m^3/s |
| Design Throat Velocity | real | Mean velocity used to size the final scroll section. Min: 3 m/s / Default: 4 m/s / Max: 7 m/s |
| Wall Thickness | real | Radial and axial casing wall allowance. Min: 3 mm / Default: 4 mm / Max: 8 mm |
| Discharge Length | real | Straight tangential discharge extension. Min: 70 mm / Default: 100 mm / Max: 180 mm |
| Tongue Radius | real | Rounded union radius used at the internal cutwater. Min: 1 mm / Default: 2 mm / Max: 4 mm |

## Use

1. Download `pump-volute.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
