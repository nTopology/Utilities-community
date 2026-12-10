# Pumpkin

**Built with AI assistance (Claude Opus 5.5).**

A small pumpkin charm with a twisted stem and a hole for hanging it.

![Pumpkin](cover.gif)

## About

A small pumpkin charm with a twisted stem and a hole for hanging it.

The body starts as one closed spline rib, turned into a beam of Rib Thickness and copied evenly around the vertical axis. The copies are smoothed together into one rounded, lobed shape.

The stem is a four-point star section, extruded, twisted and blended onto the top. A teardrop-shaped hole through the stem takes a thread or jump ring.

The model is built with -y as up.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Rib Thickness | real | Diameter of each rib beam before smoothing. Thicker ribs give a rounder pumpkin. Min: 7 mm / Default: 10 mm / Max: 14 mm |
| Rib Count | integer | Number of ribs around the pumpkin, evenly spaced. Min: 7 / Default: 10 / Max: 16 |
| Stem Size | real | Width of the square that the star-shaped stem section is built from. Also sizes the hanging hole. Min: 1.5 mm / Default: 2 mm / Max: 4 mm |
| Stem Height | real | Length of the stem above the pumpkin. Min: 3 mm / Default: 5 mm / Max: 10 mm |
| Twist Rate | real | Twist of the stem per millimeter of height. Min: 0 deg/mm / Default: 10 deg/mm / Max: 30 deg/mm |
| Blend Radius | real | Fillet where the stem meets the pumpkin; the hanging hole uses twice this. Min: 0.5 mm / Default: 1 mm / Max: 2 mm |

## Use

1. Download `pumpkin.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
