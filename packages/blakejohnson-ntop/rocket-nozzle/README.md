# Rocket Nozzle

**Built with AI assistance (Claude Opus 5.5).**

A converging-diverging rocket nozzle built from its flow parameters.

![Rocket Nozzle](cover.gif)

## About

A converging-diverging rocket nozzle built from its flow parameters. Set the throat radius and the two area ratios and everything else follows: a Rao thrust-optimized bell, a throat arc on the Huzel and Huang convention, a converging cone, and a chamber stub.

The Flow Fields section carries the one-dimensional isentropic solution as scalar fields over the gas volume, so Mach Field, Static Pressure Field,

Static Temperature Field and Velocity Field can be displayed in the field

viewer and will follow any change to the contour. The Mach number is solved explicitly from the area ratio rather than iterated, and Area Ratio Residual

reports how far that approximation sits from the exact relation.

Two subsystems sit on the contour. Cooling Channels mills constant-width regenerative passages into the liner, leaving lands between them. Sizing wraps the channels in a jacket whose thickness varies along the length, sized at every station so the hoop stress reaches the allowable divided by the safety factor.

Six Validate blocks guard the geometry: two on the bell contour, one on the converging cone, one on the land between channels, one on the closeout thickness, and one on the Mach approximation. A seventh, Input Range Check, names any input set outside its published range. The published input ranges were measured against the first six. Throat Radius is the tightest of them, since the channel lands fail below it and the closeout runs away above it.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Throat Radius | real | Radius at the area minimum. Every other radius in the file is a multiple of it, and both the channel lands and the closeout scale against it. Min: 16 mm / Default: 20 mm / Max: 50 mm |
| Expansion Ratio | real | Exit area over throat area. Exit Radius is the square root of it, times Throat Radius. Min: 1.5 / Default: 16 / Max: 100 |
| Contraction Ratio | real | Chamber area over throat area. Chamber Radius is the square root of it, times Throat Radius. Min: 1.6 / Default: 4 / Max: 10 |
| Bell Percent Length | real | Bell length as a percentage of a 15 degree cone of the same area ratio. Min: 60 / Default: 80 / Max: 100 |
| Bell Entrance Angle | real | Wall angle where the bell leaves the throat arc. Min: 20 deg / Default: 25 deg / Max: 45 deg |
| Bell Exit Angle | real | Wall angle where the bell meets the exit plane. Min: 0 deg / Default: 10 deg / Max: 18 deg |
| Converging Half Angle | real | Wall angle of the cone running from the chamber down to the throat arc. Min: 10 deg / Default: 30 deg / Max: 60 deg |
| Chamber Length | real | Length of the cylindrical chamber section ahead of the converging cone. Min: 5 mm / Default: 60 mm / Max: 200 mm |
| Specific Heat Ratio | real | Ratio of specific heats of the gas in the nozzle. Often written k or gamma. Min: 1.1 / Default: 1.2 / Max: 1.67 |
| Hot Wall Thickness | real | Liner between the gas-side contour and the floor of the cooling channels. Min: 0.5 mm / Default: 2 mm / Max: 10 mm |
| Channel Count | real | Number of coolant channels around the circumference. Min: 10 / Default: 50 / Max: 60 |
| Channel Width | real | Width of one channel, constant along its length as a milled channel would be. Min: 0.5 mm / Default: 1.5 mm / Max: 2 mm |
| Channel Depth | real | Depth of the channels, measured outward from the liner. Min: 0.5 mm / Default: 3 mm / Max: 10 mm |
| Allowable Hoop Stress | real | Stress the closeout is allowed to carry. The closeout is sized so the hoop stress reaches this, divided by the safety factor. Min: 60 MPa / Default: 150 MPa / Max: 600 MPa |
| Design Safety Factor | real | Margin applied to the closeout sizing. Min: 1 / Default: 2 / Max: 5 |

## Use

1. Download `rocket-nozzle.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
