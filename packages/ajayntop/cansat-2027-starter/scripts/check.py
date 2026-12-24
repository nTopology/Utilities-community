"""Clash and envelope checks, part against part, on the Python twin of the model."""
import itertools
import sys
import numpy as np
from model import PARTS, V, val

# wires and plugs run into the parts they serve and lie against each other
WIRING = ('harness', 'wires', 'connectors')

FUNCS = dict(max=np.maximum, min=np.minimum, abs=np.abs, sqrt=np.sqrt, sin=np.sin, cos=np.cos)
_code = {}


def evaluate(text, x, y, z, **over):
    if text not in _code:
        _code[text] = compile(text.replace('^', '**'), 'field', 'eval')
    return eval(_code[text], {**FUNCS, **V, **over, 'x': x, 'y': y, 'z': z})


def grid(lo, hi, step):
    axes = [np.arange(a + 0.137, b, step) for a, b in zip(lo, hi)]  # offset: never exactly on a face
    return np.meshgrid(*axes, indexing='ij')


def occupancy(name, step, **over):
    """Set of grid cells (global lattice) that the part fills."""
    cells = []
    for _, text, lo, hi in PARTS[name]['prims']:
        lo = np.floor(np.array(lo) / step) * step
        x, y, z = grid(lo, hi, step)
        m = evaluate(text, x, y, z, **over) < -0.05
        cells.append(np.stack([np.rint((v[m] - 0.137) / step).astype(np.int64) for v in (x, y, z)], 1))
    return np.unique(np.concatenate(cells), axis=0)


def key(c):
    return (c[:, 0] + 2000) * 4000 * 4000 + (c[:, 1] + 2000) * 4000 + (c[:, 2] + 2000)


def clashes(names, step=0.5, min_mm3=3.0, **over):
    occ = {k: occupancy(k, step, **over) for k in names}
    keys = {k: key(v) for k, v in occ.items()}
    out = []
    for a, b in itertools.combinations(names, 2):
        common = np.intersect1d(keys[a], keys[b], assume_unique=True)
        if common.size * step**3 > min_mm3:
            centre = (occ[a][np.isin(keys[a], common)].mean(0) * step + 0.137).round(1).tolist()
            out.append((a, b, round(common.size * step**3, 1), centre))
    return out, occ


def _main():
    step = 0.5
    out, occ = clashes(list(PARTS), step)
    wired = [c for c in out if any(w in c[0] or w in c[1] for w in WIRING)]
    print(f'wiring contacts: {len(wired)} pairs, largest:', sorted(wired, key=lambda c: -c[2])[:40])
    print('CLASHES stowed (part, part, mm3, centre):')
    for c in [c for c in out if c not in wired]:
        print('  ', c)
    print('OUTSIDE ENVELOPE:')
    bad = 0
    for k, p in PARTS.items():
        xyz = occ[k] * step + 0.137
        x, y, z = xyz.T
        r = np.hypot(x, y).max()
        if r > 65.5 or z.min() < 0 or z.max() > 190:
            print(f'   {k}: radius {r:.1f} z {z.min():.1f}..{z.max():.1f}'); bad += 1
        if p['group'] == 'pq':
            yq = y + V['OY']
            if np.abs(x).max() > 35 or yq.min() < -11.8 or yq.max() > 58 or z.min() < 55 or z.max() > 183:
                print(f'   {k}: |x| {np.abs(x).max():.1f} yq {yq.min():.1f}..{yq.max():.1f} z {z.min():.1f}..{z.max():.1f}'); bad += 1
    print('   none' if not bad else f'   {bad} problems')
    tip = occupancy('Magnetometer board', 0.5, BD=1)[:, 2].max() * 0.5 + 0.137
    print(f'boom tip beyond nadir edge when deployed: {tip - V["ZB"] - V["BPL"]:.1f} mm')
    pq = [k for k, p in PARTS.items() if p['group'] == 'pq']
    stowed_pq = {(a, b) for a, b, *_ in out}
    for pd, bd in [(0.1, 0), (0.3, 0.05), (0.5, 0.1), (0.6, 0.25), (0.8, 0.4), (1, 0.5), (1, 0.75), (1, 0.9), (1, 1)]:
        new = [c for c in clashes(pq, 0.6, PD=pd, BD=bd)[0] if (c[0], c[1]) not in stowed_pq]
        print(f'deploying PD={pd} BD={bd}, new clashes:', new or 'none')
    exit_path()


def exit_path():
    """PocketQube sliding out past the lid held open at 115 degrees (and hanging at 90), against every container part."""
    step = 0.8
    cell = lambda c: c * step + 0.137
    pq = np.concatenate([occupancy(k, step) for k, p in PARTS.items() if p['group'] == 'pq'])
    fixed = np.concatenate([occupancy(k, step) for k, p in PARTS.items() if p['group'] == 'container' and k != 'Latch pin'])
    hy, hz = val('(0*D-BL-OY-1.3*D)'), val('(H-2*D)')
    lid = cell(np.concatenate([occupancy(k, step) for k in ('Lid and hinge',)]))
    for deg in (115, 110, 105, 100):
        a = np.radians(deg)
        dy, dz = lid[:, 1] - hy, lid[:, 2] - hz
        swung = lid.copy()
        swung[:, 1], swung[:, 2] = hy + dy * np.cos(a) - dz * np.sin(a), hz + dy * np.sin(a) + dz * np.cos(a)
        obstacles = np.concatenate([fixed, np.rint((swung - 0.137) / step).astype(np.int64)])
        keys = np.unique(key(obstacles))
        worst = max((np.isin(key(pq + [0, 0, int(round(t / step))]), keys).sum() * step**3, t) for t in range(0, 200, 4))
        print(f'exit path, lid at {deg} deg: worst overlap {worst[0]:.1f} mm3 at {worst[1]} mm of travel')


if __name__ == '__main__':
    _main()
