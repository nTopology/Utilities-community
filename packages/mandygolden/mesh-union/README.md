# Mesh Union

A custom block that combines any number of closed meshes into one closed mesh without
remeshing. The meshes are cut only where they cross, and whole patches of the original
faces are kept or dropped. Away from the seams the output triangles are the input triangles.

![Input meshes and the Mesh Union result](cover.png)

## What you need

- **nTop 6.6.2 or newer.** Built and saved in 6.6.2.
- `Mesh Union.ntop` is the custom block. It contains one nested custom block, Patch Max Sample.
  Add it to a notebook from the Custom Blocks panel (import), or open the file to read the block.
- Native nTop blocks only. No scripts or external files.

## How it works

The block's notebook reads top to bottom in four commented steps.

1. **Split at seams.** Intersect Meshes (Protrusion Tolerance 0) cuts the parts where they
   cross. Merge and Weld joins the seam vertices, and Split Welded Mesh at 0 degrees returns one
   patch per seam-bounded region. A patch lies entirely on or entirely off the result surface.
2. **Boolean reference field.** An implicit union of the input bodies gives an inside and
   outside reference. It is used only as a field and is never meshed. The body is shifted by the
   Seam Tolerance along +X, -X, +Y, -Y, +Z and -Z and the six fields are combined.
3. **Classify patches.** A patch is kept when at least one of the six probes leaves the union
   by more than 0.3 x Seam Tolerance, which means the patch is on the outer surface. Patches
   with fewer than 9 faces are tested at one point each in a single pass. Larger patches are
   tested at 8 random points by the nested block.
4. **Output.** Merge and Weld joins the kept patches into one mesh.

## Inputs

| Input | Type | Default | What it does |
|---|---|---|---|
| Meshes | mesh list | none | Closed meshes to combine. Any number of parts, any sizes. |
| Seam Tolerance | length | 0.001 mm | Probe distance for the outside test, and the gap below which two parts count as touching. Keep it smaller than the thinnest wall or gap between the parts. An open result means it is too large. |
| Weld Distance | length | 0.0001 mm | Merge and Weld distance used to close the seams. |

Output: one mesh.

## Checks

Read from the output mesh properties in nTop 6.6.2 with the default inputs:

- Five parts (a box, two spheres, a torus and a gyroid lattice block): 126,578 faces, closed,
  edge and vertex manifold, oriented, no self-intersections.
- The same case at a Seam Tolerance of 0.01 mm returned an open mesh, because two parts pass
  within that distance of each other. This is why the default is 0.001 mm.

## Tips and limits

- Every input must be closed, manifold and free of self-intersections.
- Edges of two parts that lie exactly on each other are not handled.
- Very dense inputs produce many patches. A bracket joined to a 7.7 million face lattice split
  into 55,362 patches; a full run on that case has not been confirmed.

## Files

| File | What it is |
|---|---|
| `Mesh Union.ntop` | the custom block (1.0.9), commented step by step |
| `cover.png` | five input meshes and their union, rendered in nTop |
| `LICENSE` | MIT License |

See also the companion blocks Mesh Intersect and Mesh Subtract.

## License

Released under the MIT License; see `LICENSE`.

Built with AI assistance (Claude).
