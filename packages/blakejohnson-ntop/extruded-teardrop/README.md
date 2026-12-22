# Extruded Teardrop

**Built with AI assistance (Claude Opus 5.5).**

A flat teardrop: a round end that tapers to a point, extruded to a set thickness.

![Extruded Teardrop](cover.gif)

## About

A flat teardrop: a round end that tapers to a point, extruded to a set thickness.

The outline comes from one tapered beam. It starts at Top Location with no thickness and widens to Teardrop Width along Direction. The beam stops half a width short, so its rounded end lands at Teardrop Length.

The beam is sectioned through its axis and extruded equally to both sides by Thickness.

A check flags a teardrop too short for its width.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Top Location | point | Point at the narrow top of the teardrop. |
| Direction | vector | Direction from the top toward the round end. Any non-zero vector. |
| Teardrop Length | real | Distance from the top to the far edge of the round end. Min: 0.75 mm / Default: 1.5 mm / Max: 10 mm |
| Teardrop Width | real | Width of the round end. Min: 0.3 mm / Default: 1 mm / Max: 2.5 mm |
| Thickness | real | Depth of the teardrop, extruded equally to both sides of its axis. Min: 0.2 mm / Default: 1 mm / Max: 5 mm |

## Use

1. Download `extruded-teardrop.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
