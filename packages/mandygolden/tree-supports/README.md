# Tree Supports

A custom block that grows tree supports under any implicit part, built only from native nTop
blocks. Each tree touches the part once, at a thin tip on a down-facing surface, then branches
onto a trunk and drops to the build plate. The output is the support body alone, with the part
subtracted.

![Tree Supports under a torus](cover.png)

## What you need

- **nTop 6.5.3 or newer.** Built and saved in 6.5.3.
- `Tree Supports.ntop` is the custom block on its own, with no other custom blocks inside it.
  Add it to a notebook from the Custom Blocks panel (import), or open the file to read the block.
  The default Part Body is a torus, so the file builds a sample on its own.

## How it works

The block's notebook has four sections. Each opens with a comment that lists its steps.

1. **Contact points.** Contact Spacing is sampled at random points inside the part and its
   smallest value becomes the base spacing. Manufacturing Support Beams places beams on every
   surface past the Overhang Angle at that spacing; their start points are the candidate
   contacts. A keep mask built from the local Contact Spacing filters the candidates, so a
   spacing field gives denser contacts where it is smaller.
2. **Junction fields.** Each contact gets a tip point, Tip Length below it. Fields snap the tip
   onto a grid with Trunk Spacing pitch and drop it at the Branch Angle to a junction. Clearance
   to the part is sampled along each branch; a branch that does not fit becomes a straight drop.
3. **Tree centrelines.** Ray casts take each trunk from its junction down to the part or the
   build plate. A second ray cast against the part offset by Branch Clearance finds trunks that
   would graze the part and turns them into straight drops.
   **Hole escape:** a tree that would land on the part (for example under a hole) casts eight
   rays at the Branch Angle into the space clear of the part and its upward support volume. An
   exit counts only if a straight drop from it reaches the build plate. The best exit is kept.
4. **Tree lattice.** The centrelines become one lattice graph. Strut diameter is a field of
   distance to the part: Tip Diameter at the surface, growing over Taper Length to Base Diameter.
   The part is subtracted.

## Inputs

| Input | Type | Default | What it does |
|---|---|---|---|
| Part Body | implicit | torus | Part to support. Overhangs are found on it, trees route around it, and it is subtracted from the output. |
| Build Plane | plane | XY plane | Build plate. Every trunk ends on it. Its normal must point up (+Z). |
| Overhang Angle | angle | 45° | Down-facing surfaces past this angle get contact points (same convention as Manufacturing Support Beams). |
| Contact Spacing | length field | 2.5 mm | Distance between contacts on an overhang. A field makes contacts denser where it is smaller. |
| Trunk Spacing | length field | 10 mm | Pitch of the grid where branches merge into trunks. Larger values give fewer trunks with longer branches. |
| Branch Angle | angle | 45° | Angle of each branch from vertical. Hole-escape branches leave at the same angle. |
| Branch Clearance | length | 1.5 mm | Gap kept between branches and the part. A branch that would pass closer drops straight down instead. |
| Tip Diameter | length field | 0.3 mm | Strut diameter where a tree touches the part. |
| Tip Length | length field | 1 mm | Length of the straight tip below each contact before the branch angles off. |
| Base Diameter | length field | 1 mm | Strut diameter of branches and trunks once fully tapered. |
| Taper Length | length | 4 mm | Distance from the part over which a strut grows from Tip Diameter to Base Diameter. |

Output: one implicit body holding all the supports, with the part subtracted. Field inputs also
accept a plain number.

## Checks

Measured in nTop 6.5.3 by ray casts from the tree feet and field samples, not by eye:

- Torus (default inputs): 60 contacts, 0 trees landing on the part (23 before hole escape). Every
  support sample inside the part lies within 0.6 mm of a contact.
- A bracket with two bores: 0 of 722 trees land on the part (346 before hole escape).
- Contact Spacing as a field (2.5 mm + 0.01 × z): 392 contact touch points instead of 691 at a
  constant 2.5 mm, none away from a contact.

## Tips and limits

- The build plane must be horizontal, with its normal along +Z.
- A contact with no clear exit at the Branch Angle keeps its landing on the part.
- The graze test samples along each trunk's own ray, not against neighbouring trees.
- Manufacturing Support Beams runs at one base spacing; a Contact Spacing field thins that grid
  afterwards, so very small minimum spacings cost time even where the field is large.

## Files

| File | What it is |
|---|---|
| `Tree Supports.ntop` | the custom block (1.0.0), annotated section by section |
| `cover.png` | the block's default torus with its supports, rendered in nTop |
| `LICENSE` | MIT License |

## License

Released under the MIT License; see `LICENSE`.

Built with AI assistance (Claude).
