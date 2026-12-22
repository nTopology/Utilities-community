# Liquid Cooling Plate

**Built with AI assistance (Claude Opus 5.5).**

A liquid cooling plate with a serpentine channel full of staggered fins, two port tubes and four screw holes.

![Liquid Cooling Plate](cover.gif)

## About

A liquid cooling plate with a serpentine channel full of staggered fins, two port tubes and four screw holes.

The channel follows a path of straight runs joined by turns, set by Number of Turns, Channel Spacing and Channel Span. The plate is a rounded rectangle sized from the extents of that path plus one Channel Width on every side, so it grows with the channel.

Fins are small rectangles repeated at Fin Spacing, given a wave, staggered in three rows and remapped to follow the path. Thin pins line the channel walls the same way.

A tube at each end of the path forms the inlet and the outlet. Validate blocks fail when neighboring channel runs close up, and when staggered fins come too close together.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Number of Turns | real | Number of turns in the serpentine channel. Min: 2 / Default: 6 / Max: 10 |
| Channel Spacing | real | Distance between neighboring channel runs. Min: 15 mm / Default: 20 mm / Max: 40 mm |
| Channel Span | real | Length of the straight channel runs along x. Min: 50 mm / Default: 100 mm / Max: 200 mm |
| Plate Height | real | Height of the plate. Min: 20 mm / Default: 35 mm / Max: 60 mm |
| Channel Width | real | Width of the channel. The plate edge sits one channel width outside the path. Min: 4 mm / Default: 12 mm / Max: 16 mm |
| Bottom Thickness | real | Thickness of the closed floor under the channel. Min: 1 mm / Default: 3 mm / Max: 10 mm |
| Fin Length | real | Length of each fin across the channel. Min: 3 mm / Default: 8 mm / Max: 12 mm |
| Fin Thickness | real | Thickness of each fin. Min: 0.3 mm / Default: 1 mm / Max: 2 mm |
| Fin Spacing | real | Pitch of the fins along the channel path. Min: 4 mm / Default: 9 mm / Max: 15 mm |
| Screw Hole Radius | real | Radius of the four corner screw holes. Min: 1 mm / Default: 2 mm / Max: 4 mm |

## Use

1. Download `liquid-cooling-plate.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
