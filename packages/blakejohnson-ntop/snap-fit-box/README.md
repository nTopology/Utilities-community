# Snap-Fit Box

**Built with AI assistance (Claude Opus 5.5).**

A two-part box and lid with a locating lip and two snap-fit cantilevers.

![Snap-Fit Box](cover.gif)

## About

A two-part box and lid with a locating lip and two snap-fit cantilevers.

The outside of the closed box is one curvature-continuous envelope. The body and the lid are both cut from it at the parting seam, so their outside faces line up however the box is reshaped. The cavity is that envelope reduced by the wall thickness, and the locating lip is the cavity reduced again by the radial clearance, so the fit follows the box rather than being set on its own.

Each short end wall carries a tapered cantilever on the lid and a catch window on the body. The beam thins from root to tip at the usual half-root proportion, and its hook is ramped underneath so the lid closes by being pushed down.

Lid Display Lift raises the drawn lid clear of the body. It is presentation only: the mating faces and the snaps do not move.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Length | real | Outside length of the box, along x. Min: 45 mm / Default: 100 mm / Max: 400 mm |
| Width | real | Outside width of the box, along y. Min: 45 mm / Default: 70 mm / Max: 300 mm |
| Overall Height | real | Outside height of the closed box, from the floor to the top of the lid. Min: 25 mm / Default: 40 mm / Max: 150 mm |
| Corner Radius | real | Extent of the corner transition along each face. The corner is curvature-continuous rather than a circular fillet, so it reaches further along the face than a fillet of the same number would. Min: 5 mm / Default: 20 mm / Max: 34 mm |
| Wall Thickness | real | Side wall thickness on the straight faces. Thickness through the blended corners varies. Min: 1 mm / Default: 3 mm / Max: 18 mm |
| Floor Thickness | real | Thickness of the box floor at its flat center. Min: 0.5 mm / Default: 2.5 mm / Max: 18 mm |
| Lid Thickness | real | Distance from the top of the lid down to the parting seam. Min: 2 mm / Default: 8 mm / Max: 24 mm |
| Lip Depth | real | Depth the locating lip reaches below the body rim. Min: 0.5 mm / Default: 5 mm / Max: 29 mm |
| Radial Clearance | real | Per-side gap between the lip and the cavity on the straight faces. Min: 0.02 mm / Default: 0.25 mm / Max: 2 mm |
| Snap Beam Length | real | Free length of each snap cantilever, from its relieved root to its tip. Min: 2 mm / Default: 14 mm / Max: 29 mm |

## Use

1. Download `snap-fit-box.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
