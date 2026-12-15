# Mesh Subtract

A custom block that cuts a list of tool meshes out of a target mesh and returns one closed
mesh, without remeshing. The meshes are cut only where they cross. Target faces outside the
tools and tool faces inside the target are kept as they were, with the tool faces flipped.

![A box target with three tools, and the Mesh Subtract result](cover.png)

## What you need

- **nTop 6.6.2 or newer.** Built and saved in 6.6.2.
- `Mesh Subtract.ntop` is the custom block. It contains one nested custom block, Patch Max
  Sample. Add it to a notebook from the Custom Blocks panel (import), or open the file to read
  the block.
- Native nTop blocks only. No scripts or external files.

## How it works

The block's notebook reads top to bottom in four commented steps.

1. **Split at seams.** The target and the tools with reversed normals go into Intersect Meshes
   (Protrusion Tolerance 0), which cuts them where they cross. Merge and Weld joins the seam
   vertices, and Split Welded Mesh at 0 degrees returns one patch per seam-bounded region.
2. **Boolean reference field.** An implicit subtraction of the tool bodies from the target body
   gives an inside and outside reference. It is used only as a field and is never meshed. The
   body is shifted by the Seam Tolerance along +X, -X, +Y, -Y, +Z and -Z and the six fields are
   combined.
3. **Classify patches.** A patch is kept when at least one of the six probes lies inside the
   target and outside every tool by more than 0.3 x Seam Tolerance. Patches with fewer than 9
   faces are tested at one point each in a single pass. Larger patches are tested at 8 random
   points by the nested block.
4. **Output.** Merge and Weld joins the kept patches, and Align Mesh Normals orients the result.

## Inputs

| Input | Type | Default | What it does |
|---|---|---|---|
| Target | mesh | none | Closed mesh to cut from. |
| Tools | mesh list | none | Closed meshes to remove. Any number, any sizes. |
| Seam Tolerance | length | 0.001 mm | Probe distance for the inside test. Keep it smaller than the thinnest wall or gap between the parts. An open result means it is too large. |
| Weld Distance | length | 0.0001 mm | Merge and Weld distance used to close the seams. |

Output: one mesh.

## Checks

Read from the output mesh properties in nTop 6.6.2 with the default inputs:

- A box target with three tools (two spheres and a torus): 2,534 faces, closed, edge and vertex
  manifold, oriented, no self-intersections.
- The same case at a Seam Tolerance of 0.01 mm returned an open mesh with 46 faces missing,
  because two tools pass within 0.0002 mm of the target's faces. This is why the default is
  0.001 mm.

## Tips and limits

- Every input must be closed, manifold and free of self-intersections.
- Tools that remove the whole target give an empty result.
- Edges of two parts that lie exactly on each other are not handled.

## Files

| File | What it is |
|---|---|
| `Mesh Subtract.ntop` | the custom block (1.0.3), commented step by step |
| `cover.png` | a box target with three tools and the cut result, rendered in nTop |
| `LICENSE` | MIT License |

See also the companion blocks Mesh Union and Mesh Intersect.

## License

Released under the MIT License; see `LICENSE`.

Built with AI assistance (Claude).
