# Cargo Ship

**Built with AI assistance (Claude Opus 5.5).**

A container ship hull with its superstructure, deck cargo, propeller and rudder.

![Cargo Ship](cover.gif)

## About

A container ship hull with its superstructure, deck cargo, propeller and rudder.

The hull is one field: a parallel midbody, a fine entrance with a bulbous bow, a raked stem and a transom stern, with a bilge radius and rise of floor. Length Overall, Beam, Draft and Freeboard set its size.

The deckhouse, bridge, funnel and radar mast stand on the deck. Containers stack on the hatch covers in Container Tiers. A propeller and a horned rudder sit aft, and Rudder Angle turns the rudder.

Axes: x forward from the transom, y to port, z up from the keel.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Length Overall | real | Length from the transom at deck level to the stem head. Min: 200 m / Default: 300 m / Max: 400 m |
| Beam | real | Maximum molded breadth, reached along the parallel midbody. Min: 28 m / Default: 40 m / Max: 60 m |
| Draft | real | Design waterline height above the baseline (keel). Min: 9 m / Default: 14 m / Max: 17 m |
| Freeboard | real | Height of the main deck above the design waterline amidships. Depth = Draft + Freeboard. Min: 6 m / Default: 10 m / Max: 14 m |
| Parallel Midbody Fraction | real | Length of the constant full-beam midbody as a fraction of Length Overall. Min: 0.1 / Default: 0.3 / Max: 0.45 |
| Entry Half Angle | real | Half angle of entrance: angle between the design waterline and the centerplane at the stem. Min: 8 deg / Default: 18 deg / Max: 35 deg |
| Stem Rake Angle | real | Forward lean of the stem above the waterline, from vertical. The stem is vertical below the waterline. Min: 0 deg / Default: 28 deg / Max: 35 deg |
| Bulb Length Fraction | real | Length the bulb projects forward of the forward perpendicular, as a fraction of Length Overall. Min: 0.02 / Default: 0.045 / Max: 0.06 |
| Transom Width Ratio | real | Transom breadth at deck level as a fraction of Beam. Min: 0.6 / Default: 0.85 / Max: 0.95 |
| Container Tiers | real | Number of containers stacked on deck in every bay. Whole numbers. Min: 1 / Default: 7 / Max: 10 |
| Rudder Angle | real | Rudder deflection about the stock axis. Positive turns the trailing edge to port. Min: -35 deg / Default: 0 deg / Max: 35 deg |

## Use

1. Download `cargo-ship.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
