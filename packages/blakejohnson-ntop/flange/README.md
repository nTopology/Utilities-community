# Flange

**Built with AI assistance (Claude Opus 5.5).**

A blind flange with a bolt lug around each hole.

![Flange](cover.gif)

## About

A blind flange with a bolt lug around each hole.

A central hub and one lug per bolt hole are blended into a single lobed outline, so the web runs smoothly from lug to lug. The outline is cut to the plate thickness with chamfered edges.

The lugs and bolt holes are polar patterns about the flange axis, set by Bolt Hole Count. Each hole center sits one hole diameter outside the hub, and the holes are cut with the same chamfer.

A check flags bolt holes close enough to run into each other.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Hub Diameter | real | Diameter of the central hub that the lugs blend into. Min: 100 mm / Default: 183 mm / Max: 300 mm |
| Thickness | real | Thickness of the flange plate. Min: 10 mm / Default: 48 mm / Max: 80 mm |
| Bolt Hole Diameter | real | Diameter of each bolt hole. Each hole center sits one hole diameter outside the hub. Min: 10 mm / Default: 38 mm / Max: 60 mm |
| Bolt Hole Count | integer | Number of bolt holes and lugs, evenly spaced around the hub. Min: 3 / Default: 6 / Max: 12 |
| Chamfer Size | real | Size of the chamfer on the plate edges and the bolt holes. Min: 0.5 mm / Default: 1.2 mm / Max: 5 mm |

## Use

1. Download `flange.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
