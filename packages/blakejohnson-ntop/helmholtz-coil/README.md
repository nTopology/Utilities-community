# Helmholtz Coil

**Built with AI assistance (Claude Opus 5.5).**

A Helmholtz coil pair with its magnetic field computed everywhere in closed form.

![Helmholtz Coil](cover.gif)

## About

A Helmholtz coil pair with its magnetic field computed everywhere in closed form.

Two coaxial windings sit on spools one coil radius apart, joined by four struts. The windings, spools and struts are each one field, so radius, spacing and pack size are just inputs.

Each winding is a loop of N turns. Its axial and radial field use the exact loop formulas with complete elliptic integrals K and E, from polynomial approximations good to 4e-5, so |B| is a field over the whole space. The center field and the on-axis uniformity at R/4 are closed-form values, and the uniform region, where |B| stays within 1% of the center field, is a body of its own.

Current density, wire length, resistance and power are reported. Validate blocks hold the current density under the air-cooled limit, the spacing near the Helmholtz condition, and the winding pack thin enough for the loop model.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Coil Radius | real | R, the mean radius of each winding. Min: 100 mm / Default: 150 mm / Max: 250 mm |
| Separation Ratio | real | Coil spacing over R. 1 is the Helmholtz condition. Min: 0.9 / Default: 1 / Max: 1.1 |
| Turns per Coil | real | Number of turns in each winding. Enter a whole number. Min: 50 / Default: 100 / Max: 250 |
| Current | real | Current through each coil in amperes. The notebook stores the numeric ampere value. Min: 0.5 A / Default: 2 A / Max: 3 A |
| Winding Width | real | Axial width of each winding pack. Min: 10 mm / Default: 20 mm / Max: 30 mm |
| Winding Depth | real | Radial depth of each winding pack. Min: 5 mm / Default: 10 mm / Max: 20 mm |
| Former Wall | real | Wall thickness of the spools and struts. Min: 2 mm / Default: 3 mm / Max: 5 mm |

## Use

1. Download `helmholtz-coil.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
