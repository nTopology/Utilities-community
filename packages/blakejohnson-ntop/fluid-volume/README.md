# Fluid Volume

**Built with AI assistance (Claude Opus 5.5).**

Fluid inside a tank at a given attitude and fill level: the fluid body, its center of gravity, inertia, mass and volume.

## About

Fluid inside a tank at a given attitude and fill level: the fluid body, its center of gravity, inertia, mass and volume.

The tank is rotated by **Roll**, **Pitch** and **Yaw** about **Rotation Center**. The free surface (gravity along world -Z) is found by bisection so the fluid fills **Fill Fraction** of the tank volume. **Relative Error** is passed to Mass Properties.

**OUTPUTS**

0: Oriented Tank

1: Fluid Body (World Frame)

2: Fluid CG (World Frame)

3: Fluid Principal Moments

4: (Ixx, Iyy, Izz)

5: (Ixy, Ixz, Iyz)

6: Fluid Mass

7: Fluid Volume

## Inputs and output

| Name | Type | Notes |
|---|---|---|
| Tank |  |  |
| Rotation Center | point |  |
| Roll | real |  |
| Pitch | real |  |
| Yaw | real |  |
| Fluid Density |  |  |
| Fill Fraction | real | Fraction of tank volume filled with fluid (0-1). |
| Relative Error | real |  |
| *(output)* | tuple<implicit,implicit,point,vector,vector,vector,real,real> | |

## Use

1. Download `fluid-volume.ntop`.
2. In nTop, import it as a custom block (Imports panel > Import Block, or File > Import), then add it to a notebook from the block search.
3. Or open `fluid-volume.ntop` directly to see how the block is built.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
