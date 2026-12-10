# Inertia Tensor Components from Implicit Body

**Built with AI assistance (Claude Opus 5.5).**

Moments and products of inertia of an implicit body with a density field, computed with Mass Properties.

## About

Moments and products of inertia of an implicit body with a density field, computed with Mass Properties.

Outputs a list of six values in this order: Ixx, Iyy, Izz, Ixy, Iyz, Ixz. **Relative Error** is passed to Mass Properties.

## Inputs and output

| Name | Type | Notes |
|---|---|---|
| Body |  |  |
| Density | real_field |  |
| Relative Error | real |  |
| *(output)* | list<real> | |

## Use

1. Download `inertia-tensor-components.ntop`.
2. In nTop, import it as a custom block (Imports panel > Import Block, or File > Import), then add it to a notebook from the block search.
3. Or open `inertia-tensor-components.ntop` directly to see how the block is built.

## nTop version

Saved in nTop 5.54.2. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
