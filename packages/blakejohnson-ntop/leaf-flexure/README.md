# Leaf Flexure

**Built with AI assistance (Claude Opus 5.5).**

A monolithic leaf flexure connecting two drilled mounting pads.

![Leaf Flexure](cover.gif)

## About

A monolithic leaf flexure connecting two drilled mounting pads.

Leaf length, thickness, and width define the compliant span. Pad size, mounting-hole diameter, and rounded root transitions follow those dimensions. The saved geometry is unloaded.

Rotational stiffness uses Euler-Bernoulli pure-moment bending, K = E I / L. Full Stroke Angle gives nominal bending stress, multiplied by a user-supplied root stress factor. The yield guard includes the requested safety factor. These are small-angle estimates for a slender leaf, not an FE stress solution or a fatigue qualification.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Leaf Length | real | Clear compliant span between the mounting pads. Min: 12 mm / Default: 20 mm / Max: 40 mm |
| Leaf Thickness | real | Leaf thickness in the bending direction. Min: 0.3 mm / Default: 0.6 mm / Max: 1.2 mm |
| Leaf Width | real | Width perpendicular to the bending plane. Min: 8 mm / Default: 12 mm / Max: 24 mm |
| Full Stroke Angle | real | One-sided rotation under an applied end moment. Min: 0.5 deg / Default: 3 deg / Max: 8 deg |
| Youngs Modulus | real | Linear elastic material modulus. Min: 50 GPa / Default: 71 GPa / Max: 210 GPa |
| Yield Strength | real | Material yield strength used by the static guard. Min: 200 MPa / Default: 450 MPa / Max: 1000 MPa |
| Safety Factor | real | Required ratio of yield strength to estimated peak stress. Min: 1.2 / Default: 1.5 / Max: 3 |
| Root Stress Factor | real | Multiplier on nominal beam stress for root concentration; calibrate for the actual root geometry. Min: 1 / Default: 1.5 / Max: 3 |

## Use

1. Download `leaf-flexure.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
