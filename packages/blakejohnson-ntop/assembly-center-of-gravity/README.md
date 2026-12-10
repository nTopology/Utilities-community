# Assembly Center of Gravity

**Built with AI assistance (Claude Opus 5.5).**

Mass-weighted center of gravity of an assembly.

## About

Mass-weighted center of gravity of an assembly.

**Mass List** holds each part's mass and **CoG List** each part's center of gravity, in the same order. The output point is sum(m_i * r_i) / sum(m_i).

## Inputs and output

| Name | Type | Notes |
|---|---|---|
| Mass List |  |  |
| CoG List |  |  |
| *(output)* | point | |

## Use

1. Download `assembly-center-of-gravity.ntop`.
2. In nTop, import it as a custom block (Imports panel > Import Block, or File > Import), then add it to a notebook from the block search.
3. Or open `assembly-center-of-gravity.ntop` directly to see how the block is built.

## nTop version

Saved in nTop 6.3.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
