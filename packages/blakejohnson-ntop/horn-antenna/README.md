# Horn Antenna

**Built with AI assistance (Claude Opus 5.5).**

A pyramidal horn antenna designed from a target gain and frequency.

![Horn Antenna](cover.gif)

## About

A pyramidal horn antenna designed from a target gain and frequency.

The horn follows the standard pyramidal-horn design procedure. Chi is found by sampling, to balance the E-plane and H-plane design equation. The aperture size and flare length then follow in closed form.

The geometry is a six-plane frustum for the flare and a box for the feed waveguide, hollowed to the wall thickness. Validate blocks catch a failed chi search, a waveguide below cutoff and an aperture smaller than the waveguide.  **Refer to the Technical Diagram for dimension mapping: A/B (Aperture), L1/L2 (Slant Lengths).**

## Inputs

| Name | Type | Notes |
|---|---|---|
| Gain [dBi] | real | Target gain of the horn. The aperture and flare grow quickly with gain. Min: 15 dBi / Default: 25 dBi / Max: 35 dBi |
| Frequency [GHz] | real | Design frequency. Min: 6 GHz / Default: 11.5 GHz / Max: 22 GHz |
| Waveguide Width a | real | Inside broad-wall width of the feed waveguide. Min: 15 mm / Default: 30 mm / Max: 50 mm |
| Waveguide Height b | real | Inside narrow-wall height of the feed waveguide. Min: 5 mm / Default: 15 mm / Max: 30 mm |
| Waveguide Length | real | Length of the feed waveguide behind the throat. Min: 10 mm / Default: 50 mm / Max: 200 mm |
| Wall Thickness | real | Wall thickness of the horn and waveguide, measured across the width and height. Min: 1 mm / Default: 4 mm / Max: 15 mm |

## Use

1. Download `horn-antenna.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
