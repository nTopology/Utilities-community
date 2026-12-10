# Golf Putter

**Built with AI assistance (Claude Opus 5.5).**

A mallet putter with a 3D-printed head: a gyroid lattice core, depowder ports, and a shaft and grip to full club length.

![Golf Putter](cover.gif)

## About

A mallet putter with a 3D-printed head: a gyroid lattice core, depowder ports, and a shaft and grip to full club length.

The head is a half-moon mallet: a flat-faced front section with a half-circle back. Every edge is rounded, and the face is cut at the loft angle. A hosel boss with a shaft bore sits on the heel corner at the lie angle.

The head is a shell around a cavity, with a thicker wall behind the face. A sheet gyroid, built from field math, fills the cavity and fuses into the shell. Its two interleaved channel networks have no closed pockets.

Two depowder ports go through the sole, each under a lattice-free pocket that both channel networks open into. Validate blocks keep the channels wide enough to drain and the proportions buildable.

The shaft runs up the lie axis from the hosel to the club length, tapering from the hosel bore to the butt, with a tapered grip at the top.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Head Width | real | Heel-to-toe width of the head, at the face. Min: 90 mm / Default: 100 mm / Max: 115 mm |
| Head Depth | real | Front-to-back depth of the head. The back is a half circle across the full width. Min: 65 mm / Default: 90 mm / Max: 110 mm |
| Head Height | real | Height of the head from the sole to the top surface. Min: 18 mm / Default: 25 mm / Max: 32 mm |
| Wall Thickness | real | Thickness of the outer shell: sole, top and sides. Min: 0.8 mm / Default: 1.5 mm / Max: 3 mm |
| Face Thickness | real | Thickness of the solid face wall behind the striking face. Min: 2 mm / Default: 4 mm / Max: 8 mm |
| Loft Angle | real | Face loft, leaning the face back from vertical. Min: 0 deg / Default: 3 deg / Max: 6 deg |
| Cell Size | real | Gyroid cell size. Sets the size of the powder channels and the density of the core. Min: 6 mm / Default: 8 mm / Max: 14 mm |
| Lattice Wall Thickness | real | Thickness of the gyroid sheet. Min: 0.4 mm / Default: 0.8 mm / Max: 1.5 mm |
| Port Diameter | real | Diameter of the two depowder ports in the sole. Min: 3 mm / Default: 5 mm / Max: 8 mm |
| Club Length | real | Club length, measured along the shaft from the ground to the butt end of the grip. Min: 762 mm (30 in) / Default: 864 mm (34 in) / Max: 965 mm (38 in) |

## Use

1. Download `golf-putter.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
