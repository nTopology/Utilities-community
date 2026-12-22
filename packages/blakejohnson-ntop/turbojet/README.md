# Turbojet

**Built with AI assistance (Claude Opus 5.5).**

A small turbojet engine for a 20 lbf class flight study: a radial compressor, an annular combustor and an axial turbine on one shaft, inside a flanged case.

![Turbojet](cover.gif)

## About

A small turbojet engine for a 20 lbf class flight study: a radial compressor, an annular combustor and an axial turbine on one shaft, inside a flanged case

The compressor is a centrifugal impeller with splitter blades and a vaned diffuser. The annular combustor's liners and dome sit between the diffuser and the turbine nozzle guide vanes. The turbine rotor and the impeller share one shaft on two bearings.

The case is split into inlet, front and rear sections with bolted flanges and service ports, and ends in a convergent nozzle with a center cone. Fixed stations and case sizes set the frame; the inputs size the parts inside it.

Validate blocks keep the diffuser and turbine inside the case, the compressor eye and turbine blades well formed, and the case long enough for a nozzle. This is a preliminary geometry study, not validated hardware.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Compressor Exit Radius | real | Impeller tip radius. The diffuser and its backplate grow with it. Min: 32 mm / Default: 40 mm / Max: 41 mm |
| Compressor Eye Radius | real | Impeller inlet (eye) tip radius. Sets the shroud and the inlet bell opening. Min: 15 mm / Default: 28 mm / Max: 38 mm |
| Turbine Tip Radius | real | Turbine rotor tip radius. The nozzle guide vanes, tip shroud and outer combustor liner follow it. Min: 32 mm / Default: 40 mm / Max: 50 mm |
| Turbine Hub Radius | real | Turbine rotor hub radius. The guide vanes, inner liner and nozzle center cone follow it. Min: 15 mm / Default: 23 mm / Max: 38 mm |
| Case Length | real | Overall length of the engine case, inlet to nozzle exit. Min: 230 mm / Default: 270 mm / Max: 350 mm |
| Nozzle Exit Radius | real | Exit radius of the convergent nozzle. Min: 12 mm / Default: 22.5 mm / Max: 35 mm |
| Compressor Full Blade Count | real | Number of full-length impeller blades. Each has a splitter between it and the next. Min: 6 / Default: 12 / Max: 20 |
| Turbine Rotor Blade Count | real | Number of turbine rotor blades. Min: 15 / Default: 25 / Max: 40 |
| Compressor Backsweep | real | Impeller blade backsweep angle at the exit. Min: 0 deg / Default: 25 deg / Max: 45 deg |
| Rotor Tip Clearance | real | Radial gap between the turbine blade tips and the tip shroud. Min: 0.1 mm / Default: 0.3 mm / Max: 1 mm |

## Use

1. Download `turbojet.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
