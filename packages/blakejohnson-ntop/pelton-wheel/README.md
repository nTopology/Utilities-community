# Pelton Wheel

**Built with AI assistance (Claude Opus 5.5).**

A single-jet Pelton wheel sized from head and flow, with closed-form hydraulics and twin-cup buckets.

![Pelton Wheel](cover.gif)

## About

A single-jet Pelton wheel sized from head and flow, with closed-form hydraulics and twin-cup buckets.

Jet velocity and diameter come from the net head and flow, and every bucket dimension is a standard multiple of the jet diameter. The bucket count follows Tygun's rule, and runner speed, power and specific speed follow from the speed ratio.

Each bucket is two overlapping ellipsoid shells, cut at the opening plane, so the splitter ridge forms where the cups meet. A notch at the tip lets the jet through. The polar angle is folded by the bucket count, so one bucket field makes the whole ring, joined by stems to a disc and hub.

Validate blocks keep the jet ratio between 10 and 30 and the bore inside the disc. Within that jet ratio the specific speed stays in the single-jet Pelton range on its own.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Net Head | real | Net head at the nozzle. Min: 100 m / Default: 200 m / Max: 400 m |
| Flow Rate | real | Total flow through the single jet. Min: 0.025 m^3/s / Default: 0.05 m^3/s / Max: 0.1 m^3/s |
| Speed Ratio | real | Bucket speed over jet speed. Peak efficiency is near 0.46. Min: 0.44 / Default: 0.46 / Max: 0.48 |
| Pitch Circle Diameter | real | Diameter where the jet centerline meets the buckets. Min: 0.4 m / Default: 0.6 m / Max: 0.9 m |
| Shaft Bore | real | Hub bore diameter. Min: 40 mm / Default: 60 mm / Max: 80 mm |

## Use

1. Download `pelton-wheel.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
