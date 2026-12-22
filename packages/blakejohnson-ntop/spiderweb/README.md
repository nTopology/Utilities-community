# Spiderweb

**Built with AI assistance (Claude Opus 5.5).**

A flat spider web built as a periodic lattice on a cylindrical cell map.

![Spiderweb](cover.gif)

## About

A flat spider web built as a periodic lattice on a cylindrical cell map.

One unit cell holds a sagging thread and two radial spokes, drawn as a three-point control curve and two line segments. The cell map repeats it around a disc, so Spoke Count sets the sectors and Ring Spacing the distance between rings.

The lattice is thickened to Thread Thickness, sectioned through its mid-plane and extruded to a flat plate.

A Validate block fails when the threads grow thick enough to close the gaps between rings.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Web Radius | real | Radius of the disc the web fills. Min: 4 mm / Default: 10 mm / Max: 30 mm |
| Ring Spacing | real | Radial distance from one ring of threads to the next. Min: 1 mm / Default: 2 mm / Max: 5 mm |
| Spoke Count | integer | Number of radial spokes, and of sectors between them. Min: 3 / Default: 10 / Max: 24 |
| Thread Thickness | real | Diameter of every thread and spoke. Min: 0.1 mm / Default: 0.4 mm / Max: 1.4 mm |
| Thread Sag Ratio | real | How far each thread dips toward the center between two spokes, as a fraction of Ring Spacing. Min: 0 / Default: 0.4 / Max: 0.8 |
| Web Thickness | real | Thickness of the flat web along z. Min: 0.2 mm / Default: 1 mm / Max: 5 mm |

## Use

1. Download `spiderweb.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
