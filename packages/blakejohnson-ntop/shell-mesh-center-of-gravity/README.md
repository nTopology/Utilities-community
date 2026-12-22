# Shell Mesh Center of Gravity

**Built with AI assistance (Claude Opus 5.5).**

Center of gravity of a thin surface mesh, such as a skin or panel.

## About

Center of gravity of a thin surface mesh, such as a skin or panel.

The mesh is converted to an implicit body, thickened by **Tolerance**, volume meshed and passed to Mass Properties. Use a Tolerance that is small relative to the part. A uniform shell is assumed.

## Inputs and output

| Name | Type | Notes |
|---|---|---|
| Shell Mesh |  |  |
| Tolerance  | real |  |
| *(output)* | point | |

## Use

1. Download `shell-mesh-center-of-gravity.ntop`.
2. In nTop, import it as a custom block (Imports panel > Import Block, or File > Import), then add it to a notebook from the block search.
3. Or open `shell-mesh-center-of-gravity.ntop` directly to see how the block is built.

## nTop version

Saved in nTop 6.3.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
