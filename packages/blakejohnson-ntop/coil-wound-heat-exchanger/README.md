# Coil-Wound Heat Exchanger

**Built with AI assistance (Claude Opus 5.5).**

The exchanger axis is global Z, with the wound bundle centered at the origin.

![Coil-Wound Heat Exchanger](cover.gif)

## About

The exchanger axis is global Z, with the wound bundle centered at the origin. Three tube-side nozzles are spaced 120 degrees apart at each end; shell-side nozzles point along opposite X directions. The hot-fluid, cold-fluid and solid-wall bodies partition the complete exchanger envelope.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Tube OD | real | Bundle tube outer diameter. Min: 18 mm / Default: 19.05 mm / Max: 20.5 mm |
| Tube Wall | real | Bundle tube wall thickness. Min: 1.2 mm / Default: 1.65 mm / Max: 2.5 mm |
| Tube Layers | real | Number of wound tube layers (integer). Min: 8 / Default: 8 / Max: 9 |
| Winding Angle | real | Target helix angle; tubes per layer (multiple of 3) and turns per layer follow. Min: 8 deg / Default: 9 deg / Max: 10 deg |
| Spacer Thickness | real | Radial gap between layers (radial pitch = Tube OD + this). Min: 3 mm / Default: 4 mm / Max: 5 mm |
| Axial Tube Gap | real | Gap between tubes of one layer (also the tube-sheet ligament). Min: 3 mm / Default: 4 mm / Max: 4.5 mm |
| Spacer Contact Overlap | real | Spacer bars bite into the tube walls by this much; avoids line contacts in CFD. Min: 0.2 mm / Default: 0.5 mm / Max: 1 mm |
| Core OD | real | Solid core cylinder (mandrel) the layers are wound on. Min: 65 mm / Default: 76.1 mm / Max: 78 mm |
| Wound Length | real | Length of the helical section. Min: 500 mm / Default: 740 mm / Max: 1200 mm |
| Tube Sheet Nozzle Offset | real | Radius of the tube-side nozzle triangle; tube sheets and pigtails follow. Min: 136 mm / Default: 137 mm / Max: 141 mm |
| Shell Wall | real | Wall of the shell, heads and tube-sheet hoods. Min: 5 mm / Default: 8 mm / Max: 12 mm |
| Tube Nozzle OD | real | Tube-side nozzle neck OD (DN50 at default). Min: 48.3 mm / Default: 60.3 mm / Max: 73 mm |
| Shell Nozzle OD | real | Shell-side nozzle neck OD (DN100 at default). Min: 88.9 mm / Default: 114.3 mm / Max: 141.3 mm |

## Use

1. Download `coil-wound-heat-exchanger.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
