# AM Heat Exchanger

**Built with AI assistance (Claude Opus 5.5).**

A two-fluid heat exchanger with a TPMS core, port baffles and a housing, built for additive manufacturing.

![AM Heat Exchanger](cover.gif)

## About

A two-fluid heat exchanger with a TPMS core, port baffles and a housing, built for additive manufacturing

The design space is a core cylinder with a transition cone at each end. Oil enters along the axis above the core, through a shell whose thickness ramps up from a start height, and leaves through a tube down the core's center. The second fluid enters and leaves through oblique ports that meet the cones. A housing wall surrounds every passage and is opened at the four ports.

A TPMS wall and a matching one-parameter divider split the core into two interleaved channels. At each port a baffle closes the other fluid's channel, so each port feeds only its own side.

The solid is blended and trimmed to the design-space envelope, and the cold and hot fluid domains are the matching volumes for CFD. A Validate block keeps the TPMS wall thin enough, relative to the cell size, for both channels to stay open.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Core Height | real | Height of the annular TPMS core. Min: 50 mm / Default: 100 mm / Max: 200 mm |
| Core Radius | real | Outer radius of the core. Min: 20 mm / Default: 30 mm / Max: 50 mm |
| TPMS Wall Thickness | real | Thickness of the TPMS wall between the two fluids. The port baffles use the same thickness. Min: 0.3 mm / Default: 1 mm / Max: 1.8 mm |
| TPMS Bias | real | Shifts the surface that divides the two fluids, trading channel volume between the hot and cold sides. Min: -2 mm / Default: 0 mm / Max: 2 mm |
| Cell Size | real | TPMS cell size, the same in x, y and z. Sets the channel scale for both fluids. Min: 6 mm / Default: 10 mm / Max: 20 mm |
| Housing Wall Thickness | real | Thickness of the housing wall around the core and ports. Min: 0.5 mm / Default: 1 mm / Max: 3 mm |
| Fluid Inlet Radius | real | Radius of the fluid (cold side) inlet port. Min: 3 mm / Default: 5 mm / Max: 10 mm |
| Oil Inlet Radius | real | Radius of the oil (hot side) inlet port. Min: 3 mm / Default: 5 mm / Max: 10 mm |

## Use

1. Download `am-heat-exchanger.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
