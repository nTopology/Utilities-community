# Lid opening sweep: rotate the lid's solid cells about the hinge axis and test them against the fixed parts.
import sys, numpy as np
sys.path.insert(0, '.')
if len(sys.argv) > 1: sys.path.insert(0, sys.argv[1])
from model import PARTS, val, HINGE_Y, HINGE_Z
from check import occupancy, evaluate
hy, hz = val(HINGE_Y), val(HINGE_Z)
pts = np.concatenate([occupancy(k, 0.4) for k in ('Lid and hinge', 'Lid stop nibs')]) * 0.4 + 0.137
pts = pts[np.hypot(pts[:, 1] - hy, pts[:, 2] - hz) > 2.0]          # leave out barrel and pin
fixed = [k for k, p in PARTS.items() if k not in ('Lid and hinge', 'Lid stop nibs', 'Latch pin')]
for deg in (1, 3, 6, 10, 20, 45, 90, 105, 110, 115, 120, 125):
    a = np.radians(deg); dy, dz = pts[:, 1] - hy, pts[:, 2] - hz
    x, y, z = pts[:, 0], hy + dy*np.cos(a) - dz*np.sin(a), hz + dy*np.sin(a) + dz*np.cos(a)
    hits = []
    for k in fixed:
        m = np.zeros(len(x), bool)
        for _, f, lo, hi in PARTS[k]['prims']: m |= evaluate(f, x, y, z) < -0.05
        if m.sum() * 0.064 > 1: hits.append((k, round(float(m.sum()) * 0.064, 1)))
    print(deg, 'deg', hits or 'clear')
