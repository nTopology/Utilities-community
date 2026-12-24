import csv, math, sys
for name in sys.argv[1:]:
    d = [list(map(float, r)) for r in csv.reader(open(f'fe/{name}_displacement.csv'))]
    s = [float(r[3]) / 1e6 for r in csv.reader(open(f'fe/{name}_von_mises_stress.csv'))]
    fixed = [r[:3] for r in d if math.hypot(*r[3:6]) < 1e-12 or abs(r[5]) < 1e-12]
    cells = {}
    for p in fixed: cells.setdefault(tuple(int(c // 2) for c in p), []).append(p)
    def near(p, rad):
        k = [int(c // 2) for c in p]
        return any(math.dist(p, q) < rad for i in (-1, 0, 1) for j in (-1, 0, 1) for l in (-1, 0, 1) for q in cells.get((k[0]+i, k[1]+j, k[2]+l), []))
    far = [i for i, r in enumerate(d) if not near(r[:3], 1.5)]
    def stat(label, cond):
        ids = [i for i in far if cond(d[i])]
        if not ids: return
        m = max(ids, key=s.__getitem__)
        print(f'{name} {label}: peak {s[m]:.1f} MPa at {[round(c, 1) for c in d[m][:3]]}, {len(ids)} nodes')
    print(name, 'max deflection %.2f mm' % (1000 * max(math.hypot(*r[3:6]) for r in d)))
    stat('all, over 1.5 mm from restraints', lambda r: True)
    if name.startswith('lid'):
        stat('plate', lambda r: r[2] >= 186.9 and r[1] > -35)
        stat('hinge webs and knuckles', lambda r: r[1] <= -35)
        stat('latch tongue', lambda r: r[1] > 30 and r[2] < 186.9)
