# Intake Manifold

**Built with AI assistance (Claude Opus 5.5).**

An intake manifold with one inlet and a row of outlets on each side, with the matching fluid volume.

![Intake Manifold](cover.gif)

## About

An intake manifold with one inlet and a row of outlets on each side, with the matching fluid volume.

The outlet points on one side are mirrored about the inlet. A spline runs from the inlet to each outlet, square to both openings. The channel radius ramps from Inlet Radius to Outlet Radius along the drop.

The walls are the centerlines offset by the radius plus Wall Thickness, and the fluid is the same centerlines offset by the radius alone. The channels merge with a blend that fades out at the flanges.

A round flange closes the inlet and a two-bolt flange sits on each outlet. The output is a list of two bodies: walls, then fluid volume.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Wall Thickness | real | Wall thickness of every channel. Min: 3 mm / Default: 10 mm / Max: 30 mm |
| Inlet Radius | real | Inside radius of each channel at the inlet. Min: 40 mm / Default: 80 mm / Max: 150 mm |
| Outlet Radius | real | Inside radius of each channel at its outlet. Min: 15 mm / Default: 40 mm / Max: 65 mm |
| Blend Radius | real | Blend radius where the channels merge near the inlet. Min: 1 mm / Default: 10 mm / Max: 40 mm |
| Flange Height | real | Thickness of the inlet flange and of the outlet flanges. Min: 3 mm / Default: 10 mm / Max: 30 mm |
| Chamfer Size | real | Chamfer on the flange edges. Min: 0.1 mm / Default: 0.5 mm / Max: 4 mm |
| Bolt Hole Count | integer | Number of bolt holes in the inlet flange. Each outlet flange has two. Min: 2 / Default: 4 / Max: 12 |
| Bolt Hole Diameter | real | Diameter of every bolt hole. Min: 5 mm / Default: 15 mm / Max: 35 mm |
| Inlet Horizontal Point | real | Position of the inlet along the outlet rows, measured from the first outlet. Min: 0 mm / Default: 500 mm / Max: 900 mm |
| Inlet Point Height | real | Height of the inlet above the outlets. Min: 150 mm / Default: 350 mm / Max: 900 mm |
| Outlet Separation | real | Distance between neighboring outlets in each row. Min: 190 mm / Default: 200 mm / Max: 600 mm |

## Use

1. Download `intake-manifold.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
