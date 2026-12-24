# Summarise exported nodal results: python post.py lid disc
import sys, csv, math
for name in sys.argv[1:]:
    for kind in ('displacement', 'von_mises_stress'):
        rows = [list(map(float, r)) for r in csv.reader(open(f'fe/{name}_{kind}.csv')) if r and r[0].strip()[0] in '-0123456789']
        print(name, kind, len(rows), 'nodes, columns', len(rows[0]))
        if kind == 'displacement':
            mag = [math.hypot(*r[3:6]) for r in rows]
            i = max(range(len(rows)), key=mag.__getitem__)
            print('  max |u| (file units) %.6g at %s' % (mag[i], [round(c, 1) for c in rows[i][:3]]))
            print('  nodes with zero displacement:', sum(m < 1e-12 for m in mag))
        else:
            v = sorted(r[3] for r in rows)
            i = max(range(len(rows)), key=lambda k: rows[k][3])
            print('  max %.5g at %s; 99.9th %.5g; 99th %.5g' % (v[-1], [round(c, 1) for c in rows[i][:3]], v[int(.999 * len(v))], v[int(.99 * len(v))]))
