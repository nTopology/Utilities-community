# Mesh Intersect

A custom block that returns the volume common to a list of closed meshes as one closed mesh,
without remeshing. The meshes are cut only where they cross, and the patches of the original
faces that bound the common volume are kept. Away from the seams the output triangles are the
input triangles.

![Two input meshes and the Mesh Intersect result](cover.png)

## What you need

- **nTop 6.6.2 or newer.** Built and saved in 6.6.2.
- `Mesh Intersect.ntop` is the custom block. It contains one nested custom block, Patch Max
  Sample. Add it to a notebook from the Custom Blocks panel (import), or open the file to read
  the block.
- Native nTop blocks only. No scripts or external files.

## How it works

The block's notebook reads top to bottom in four commented steps.

1. **Split at seams.** Intersect Meshes (Protrusion Tolerance 0) cuts the parts where they
   cross. Merge and Weld joins the seam vertices, and Split Welded Mesh at 0 degrees returns one
   patch per seam-bounded region. A patch lies entirely on or entirely off the result surface.
2. **Boolean reference field.** An implicit intersection of the input bodies gives an inside and
   outside reference. It is used only as a field and is never meshed. The body is shifted by the
   Seam Tolerance along +X, -X, +Y, -Y, +Z and -Z and the six fields are combined.
3. **Classify patches.** A patch is kept when at least one of the six probes lies inside every
   part by more than 0.3 x Seam Tolerance. Patches with fewer than 9 faces are tested at one
   point each in a single pass. Larger patches are tested at 8 random points by the nested block.
4. **Output.** A check stops the block with an error when no patch is kept. Merge and Weld then
   joins the kept patches into one mesh.

## Inputs

| Input | Type | Default | What it does |
|---|---|---|---|
| Meshes | mesh list | none | Closed meshes to intersect. They must all share a volume. |
| Seam Tolerance | length | 0.001 mm | Probe distance for the inside test. Keep it smaller than the thinnest wall or gap between the parts. An open result means it is too large. |
| Weld Distance | length | 0.0001 mm | Merge and Weld distance used to close the seams. |

Output: one mesh.

## Checks

Read from the output mesh properties in nTop 6.6.2 with the default inputs:

- A box and a torus that crosses it: 1,164 faces, closed, edge and vertex manifold, oriented,
  no self-intersections.

## Tips and limits

- Every input must be closed, manifold and free of self-intersections.
- Inputs with no common volume are meant to raise an error. That message has not been confirmed
  on a no-overlap case.
- Edges of two parts that lie exactly on each other are not handled.

## Files

| File | What it is |
|---|---|
| `Mesh Intersect.ntop` | the custom block (1.0.4), commented step by step |
| `cover.png` | two input meshes and their intersection, rendered in nTop |
| `LICENSE` | MIT License |

See also the companion blocks Mesh Union and Mesh Subtract.

## License

Released under the MIT License; see `LICENSE`.

Built with AI assistance (Claude).
