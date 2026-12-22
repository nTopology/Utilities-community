# Heat Sink

**Built with AI assistance (Claude Opus 5.5).**

A parametric aluminum heat sink for a CPU package.

![Heat Sink](cover.gif)

## About

A parametric aluminum heat sink for a CPU package.

A rectangular base plate carries a straight-fin array running the length of the plate. One fin is patterned across the plate, so Fin Count sets the pitch and Fin Thickness sets what is left as the gap between fins.

Four mounting holes sit at a fixed inset from the plate corners. That inset also sets the plain border around the finned area, which is one hole radius and a clearance wider, so the fins and the holes cannot collide.

Two Validate blocks read the modelâ€™s own fields rather than its inputs: one measures the gap between neighboring fins, the other the plate left between a mounting hole and the edge it sits nearest. Each fails when its clearance drops below the minimum sitting next to it.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Base Length | real | Plate dimension along the fins. Min: 20 mm / Default: 40 mm / Max: 120 mm |
| Base Width | real | Plate dimension across the fins. The fins are spread over what is left of it inside Fin Margin. Min: 36 mm / Default: 40 mm / Max: 120 mm |
| Base Thickness | real | Solid plate between the die face and the fin roots. Min: 1.5 mm / Default: 2.5 mm / Max: 15 mm |
| Fin Count | real | Number of fins across the plate. Min: 2 / Default: 20 / Max: 23 |
| Fin Thickness | real | Thickness of one fin. Min: 0.4 mm / Default: 0.75 mm / Max: 0.9 mm |
| Fin Height | real | Fin height above the top of the base plate. Min: 2 mm / Default: 25 mm / Max: 50 mm |
| Mounting Hole Diameter | real | Clearance hole for the mounting screw. Min: 1.6 mm / Default: 2.5 mm / Max: 4.5 mm |
| Mounting Hole Inset | real | Distance from a plate corner to the hole center, along both edges. Min: 2 mm / Default: 3 mm / Max: 5 mm |

## Use

1. Download `heat-sink.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
