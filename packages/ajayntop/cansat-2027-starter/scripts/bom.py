"""Parts list and mass budget from the model. Writes bom.csv."""
import csv
import math
import numpy as np
from check import evaluate, grid
from model import PARTS, ALLOWANCE, MAT, V

STEP = 0.3


def volume_mass_centre(name):
    """Mass of a modelled part from volume x material density, and its centroid."""
    mass, moment, cells = 0.0, np.zeros(3), 0
    for mat, text, lo, hi in PARTS[name]['prims']:
        step = STEP if max(np.subtract(hi, lo)) < 150 else 0.45
        x, y, z = grid(lo, hi, step)
        m = evaluate(text, x, y, z) < 0
        g = m.sum() * step**3 / 1000 * MAT[mat][2]
        if m.any():
            mass += g
            moment += g * np.array([x[m].mean(), y[m].mean(), z[m].mean()])
    return mass, moment / max(mass, 1e-9)


rows = []
for name, p in PARTS.items():
    vmass, centre = volume_mass_centre(name)
    grams = p['mass'] if p['mass'] is not None else vmass
    rows.append((name, {'exit': 'container', 'wrap': 'container'}.get(p['group'], p['group']), grams, p['source'], centre))
for name, group, grams, source in ALLOWANCE:
    rows.append((name, group, grams, source, None))

with open('bom.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['part', 'assembly', 'grams', 'source'])
    for name, group, grams, source, _ in rows:
        w.writerow([name, group, round(grams, 1), source])

total = {g: sum(r[2] for r in rows if r[1] == g) for g in ('container', 'pq', 'chute')}
for name, group, grams, source, _ in sorted(rows, key=lambda r: -r[2]):
    if grams >= 5:
        print(f'  {grams:6.1f} g  {source}  {group:9s} {name}')
all_up = sum(total.values())
weighed = sum(r[2] for r in rows if r[3] == 'est')
print(f"container {total['container']:.0f} g, PocketQube {total['pq']:.0f} g, PocketQube chute {total['chute']:.0f} g")
print(f'TOTAL {all_up:.0f} g (rule 800 to 1000); {weighed:.0f} g of it is typical-value estimates')

# PocketQube centre of mass, stowed (wiring and screws left at the centre)
ref = np.array([0, 25 - V['OY'], V['ZB'] + 64])
moment = sum(r[2] * (r[4] - ref) for r in rows if r[1] == 'pq' and r[4] is not None)
off = moment / total['pq']
print(f'PocketQube centre of mass from body centre: x {off[0]:.1f}, y {off[1]:.1f}, z {off[2]:.1f} mm (limit 10)')

# parachute diameters for these masses, flat sheet Cd 0.8, air 1.15 kg/m3
dia = lambda kg, v: math.sqrt(4 / math.pi * 2 * kg * 9.81 / (1.15 * 0.8 * v * v))
d_c = dia(all_up / 1000, 11.0)
after = 11.0 * math.sqrt(total['container'] / all_up)
print(f'container chute {d_c*1000:.0f} mm (11.0 m/s full, {after:.1f} m/s after release); '
      f"PocketQube chute {dia((total['pq'] + total['chute'])/1000, 4.0)*1000:.0f} mm")
