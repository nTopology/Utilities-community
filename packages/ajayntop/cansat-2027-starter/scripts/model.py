"""CanSat model made of real parts: named dimensions, then each part as a set of field primitives.

The same formula text builds the nTop notebook (build_cansat.py) and is evaluated in Python (check.py, bom.py).
Lengths mm. Z is the container axis: chute disc z=0, exit (lid) z=H. In flight the container hangs inverted.
PocketQube parts are placed with yq (height above the top face of the backplate) and zq (above ZB).
Part mass source: "cat" = vendor figure, "est" = typical value, not weighed, "vol" = model volume x density.
"""
import math

LEN = [  # key, notebook name, value in mm
    ('R', 'Container radius', 65.5), ('H', 'Container height', 190.), ('TD', 'Disc thickness', 6.),
    ('SW', 'Shell wall', 1.2), ('BW', 'Bay wall', 2.), ('BX', 'Bay half width', 35.),
    ('BH', 'Bay height above rail', 58.), ('BL', 'Bay depth below rail', 14.), ('BC', 'Bolt circle radius', 57.5),
    ('BPW', 'Backplate width', 58.), ('BPL', 'Backplate length', 128.), ('BPT', 'Backplate thickness', 1.6),
    ('OY', 'PocketQube offset from axis', 24.2), ('ZB', 'PocketQube start height', 55.),
    ('TR', 'Boom tube radius', 2.), ('REACH', 'Boom reach from nadir edge', 221.), ('D', 'One millimetre', 1.),
]
RATIO = [('PD', 'Panel deploy (0 to 1 mm)', 0.), ('BD', 'Boom deploy (0 to 1 mm)', 0.)]
V = {k: v for k, _, v in LEN + RATIO}

# material: (colour, nTop display style, density g/cm3)
MAT = {
    'ply': ('#c49a6c', 'Diffuse', 0.68), 'wrap': ('#e8edf455', 'Shiny Plastic', 1.27),
    'petg': ('#3f6fc4', 'Shiny Plastic', 1.27), 'frame': ('#e8e6df', 'Shiny Plastic', 1.27),
    'fr4': ('#1f7a45', 'Shiny Plastic', 1.85), 'pcb_blue': ('#1b4a8a', 'Shiny Plastic', 1.85),
    'black': ('#1b1c1f', 'Shiny Plastic', 1.2), 'silver': ('#c3c7cd', 'Brushed Metal', 7.85),
    'brass': ('#c9a54a', 'Brushed Metal', 8.5), 'servo': ('#2467d6cc', 'Shiny Plastic', 1.2),
    'sleeve': ('#2e8f7a', 'Shiny Plastic', 2.5), 'white': ('#f1f1ee', 'Diffuse', 1.1),
    'red': ('#c22d22', 'Shiny Plastic', 1.2), 'solar': ('#14205a', 'Shiny Plastic', 2.3),
    'carbon': ('#2c2e33', 'Brushed Metal', 1.55), 'fabric': ('#f07d1e', 'Diffuse', 0.3),
}

PARTS = {}  # name -> dict(group, mass, source, prims=[(material, field, lo, hi)])
_cur = None


def part(name, group, mass=None, source='vol'):
    global _cur
    _cur = PARTS[name] = dict(group=group, mass=mass, source=source, prims=[])


def n(v):
    return v if isinstance(v, str) else f'({round(v, 4)}*D)'


def val(e):
    return eval(n(e).replace('^', '**'), dict(V, sqrt=math.sqrt))


def tree(op, a):
    return a[0] if len(a) == 1 else f'{op}({tree(op, a[:len(a)//2])},{tree(op, a[len(a)//2:])})'


def mx(*a):
    return tree('max', list(a))


def mn(*a):
    return tree('min', list(a))


def neg(a):
    return f'(0*D-{a})'


def span(v, lo, hi):
    return f'max({n(lo)}-{v},{v}-{n(hi)})'


def add(mat, field, lo, hi):
    _cur['prims'].append((mat, field, [val(v) - 1 for v in lo], [val(v) + 1 for v in hi]))


def fbox(x, y, z):
    return mx(span('x', *x), span('y', *y), span('z', *z))


def box(mat, x, y, z, cut=()):
    f = fbox(x, y, z)
    add(mat, mx(f, *map(neg, cut)) if cut else f, (x[0], y[0], z[0]), (x[1], y[1], z[1]))


AXES = dict(x=('y', 'z', 'x'), y=('x', 'z', 'y'), z=('x', 'y', 'z'))


def fcyl(ax, c, r, along, ri=None):
    u, v, w = AXES[ax]
    rad = f'sqrt(({u}-{n(c[0])})^2+({v}-{n(c[1])})^2)'
    side = f'({rad}-{n(r)})' if ri is None else f'max({rad}-{n(r)},{n(ri)}-{rad})'
    return mx(side, span(w, *along))


def cyl(mat, ax, c, r, along, ri=None, cut=()):
    u, v, w = AXES[ax]
    lo = {u: f'({n(c[0])}-{n(r)})', v: f'({n(c[1])}-{n(r)})', w: along[0]}
    hi = {u: f'({n(c[0])}+{n(r)})', v: f'({n(c[1])}+{n(r)})', w: along[1]}
    f = fcyl(ax, c, r, along, ri)
    add(mat, mx(f, *map(neg, cut)) if cut else f, [lo[k] for k in 'xyz'], [hi[k] for k in 'xyz'])


def Y(yq):
    return f'({n(yq)}-OY)'


def Z(zq):
    return f'(ZB+{n(zq)})'


def pbox(mat, x, yq, zq, cut=()):
    box(mat, x, (Y(yq[0]), Y(yq[1])), (Z(zq[0]), Z(zq[1])), cut)


def pcyl(mat, ax, c, r, along, ri=None):
    """c and along are given in (x, yq, zq) terms for the chosen axis."""
    if ax == 'z':
        cyl(mat, ax, (c[0], Y(c[1])), r, (Z(along[0]), Z(along[1])), ri)
    elif ax == 'x':
        cyl(mat, ax, (Y(c[0]), Z(c[1])), r, along, ri)
    else:
        cyl(mat, ax, (c[0], Z(c[1])), r, (Y(along[0]), Y(along[1])), ri)


HT = '(H-TD)'
YI0, YI1 = '(0*D-BL-OY)', '(BH-OY)'            # bay inner faces
YO0, YO1 = '(0*D-BL-BW-OY)', '(BH+BW-OY)'      # bay outer faces
BR = '(sqrt((abs(x)-0.7071*BC)^2+(abs(y)-0.7071*BC)^2))'
BOLT = mn(f'({BR}-{n(1.6)})', mx(f'({BR}-{n(3.6)})', f'min(z-{n(3)},H-{n(3)}-z)'))
HINGE_Y, HINGE_Z, PIN_Z = f'({YI0}-{n(1.3)})', f'(H-{n(2)})', f'(H-TD+{n(0.3)})'

# ================= container structure =================
part('Chute disc', 'container')
cyl('ply', 'z', (0, 0), 'R', (0, 'TD'), cut=[fcyl('z', (10, 0), 2.5, (-1, 7)), fcyl('z', (-10, 0), 2.5, (-1, 7)), BOLT])

part('Exit disc', 'exit')
cyl('ply', 'z', (0, 0), 'R', (HT, 'H'), cut=[
    fbox(('(0*D-BX)', 'BX'), (YI0, YI1), (f'(H-{n(20)})', f'(H+{n(5)})')), BOLT,
    fcyl('x', (HINGE_Y, HINGE_Z), 2.9, (-16, 16)), fcyl('x', (HINGE_Y, HINGE_Z), 0.85, (-19.2, 19.2)), fcyl('y', (0, PIN_Z), 1.6, (29, 43)),
    fcyl('z', (0, -51), 5, (f'(H-{n(20)})', f'(H+{n(5)})')),
    f'(0*D-(sqrt(x^2+y^2)+z-H-R+{n(1)})*0.7071)'])

part('Shell (printed)', 'wrap')
cyl('wrap', 'z', (0, 0), f'(R-{n(0.5)})', ('TD', HT), ri=f'(R-{n(0.5)}-SW)',
    cut=[fcyl('x', (0, 30), 5, (-70, 70)), fbox((54, 70), (-7.5, 7.5), (123, 141))])

part('Bay, ribs and mounts', 'container')
box('petg', ('(0*D-BX-BW)', '(BX+BW)'), (YO0, YO1), ('TD', HT),
    cut=[fbox(('(0*D-BX)', 'BX'), (YI0, YI1), (0, 'H')), fcyl('y', (0, PIN_Z), 1.6, (29, 43))])
for sx in (1, -1):
    for sy in (1, -1):
        cx, cy = f'({sx}*(BX+BW-{n(0.5)}))', YO1 if sy > 0 else YO0
        ex, ey = sx * 45.5, sy * 45.5
        dx, dy = f'({n(ex)}-{cx})', f'({n(ey)}-{cy})'
        h = f'min(max(((x-{cx})*{dx}+(y-{cy})*{dy})/({dx}^2+{dy}^2),0),1)'
        add('petg', mx(f'(sqrt((x-{cx}-{dx}*{h})^2+(y-{cy}-{dy}*{h})^2)-{n(1.2)})', span('z', 'TD', HT), neg(BOLT)),
            (min(sx * 30, ex), min(sy * 30, ey), 'TD'), (max(sx * 30, ex), max(sy * 30, ey), HT))
        cyl('petg', 'z', (f'({sx}*0.7071*BC)', f'({sy}*0.7071*BC)'), 3.6, ('TD', HT), ri=1.6)
for sy in (-22, 22):                       # carrier board standoffs
    for z in (66, 134):
        cyl('petg', 'x', (sy, z), 2.8, (-40.4, '(0*D-BX-BW)'), ri=1.1)
for sx in (-12, 12):                       # release camera standoffs
    for z in (120.5, 144.5):
        cyl('petg', 'y', (sx, z), 2.4, (-41, YO0), ri=1.0)
for z0, z1 in ((148.2, 152.9), (175.9, 181)):   # latch servo ears
    box('petg', (-11.5, -9), (YO1, 50), (z0, z1))
for z0, z1 in ((58, 62), (102, 106)):          # cell holder pads
    box('petg', ('(BX+BW)', 40), (-10, 10), (z0, z1))
box('petg', ('(BX+BW)', 55), (-9, 9), (120.5, 123))   # switch shelf

part('Rail', 'container')
for s in (1, -1):
    xs = sorted([f'({s}*(BPW/2-{n(2)}))', f'({s}*BX)'], key=val)
    slot = fbox(sorted([f'(0*D-{s}*D)', f'({s}*(BPW/2+{n(0.5)}))'], key=val),
                (Y('(0*D-BPT-0.2*D)'), Y(0.2)), (0, 'H'))
    box('petg', xs, (Y('(0*D-BPT-2.2*D)'), Y(2.2)), ('ZB', HT), cut=[slot])

part('Lid and hinge', 'exit')
box('petg', (f'(0*D-BX+{n(0.5)})', f'(BX-{n(0.5)})'), (f'({YI0}+{n(1.5)})', f'({YI1}-{n(0.5)})'), (f'(H-{n(3)})', 'H'))   # hinge edge set in so it swings clear
cyl('petg', 'x', (HINGE_Y, HINGE_Z), 1.9, (-15, 15), ri=0.8)          # one full-width barrel: the pin is held by the exit disc
box('petg', (-15, 15), (f'({HINGE_Y}+{n(0.8)})', f'({YI0}+{n(1.5)})'), (f'(H-{n(3)})', 'H'))
TY0, TY1 = f'({YI1}-{n(3.8)})', f'({YI1}-{n(0.8)})'                    # latch tongue inner and outer faces
box('petg', (-7, 7), (TY0, TY1), (f'(H-TD-{n(3.6)})', f'(H-{n(2.5)})'), cut=[fcyl('y', (0, PIN_Z), 1.5, (27, 43))])
add('petg', mx(span('x', -7, 7), span('y', f'({TY0}-{n(2)})', f'({TY0}+{n(0.2)})'), span('z', f'(H-{n(5)})', f'(H-{n(2.8)})'),
               f'(({TY0}-y+(H-{n(3)})-z-{n(2)})*0.7071)'),                 # 2 mm chamfer at the tongue root
    (-7, f'({TY0}-{n(2)})', f'(H-{n(5)})'), (7, f'({TY0}+{n(0.2)})', f'(H-{n(2.8)})'))
cyl('silver', 'x', (HINGE_Y, HINGE_Z), 0.8, (-19, 19))

part('Latch pin', 'container')
cyl('silver', 'y', (0, PIN_Z), 1.3, (29, 42.5))

part('Tie rods, nuts, washers', 'container')
for sx in (1, -1):
    for sy in (1, -1):
        c = (f'({sx}*0.7071*BC)', f'({sy}*0.7071*BC)')
        cyl('silver', 'z', c, 1.4, (0.5, f'(H-{n(0.5)})'))
        cyl('silver', 'z', c, 3.0, (0.6, 3.0), ri=1.4)
        cyl('silver', 'z', c, 3.0, (f'(H-{n(3)})', f'(H-{n(0.6)})'), ri=1.4)

# ================= container electronics =================
part('Container carrier board', 'container')
box('fr4', (-42, -40.4), (-27, 27), (62, 138))
for sy in (-22, 22):
    for z in (66, 134):
        cyl('silver', 'x', (sy, z), 2.0, (-43.6, -42))


def left(mat, x0, x1, y, z):
    box(mat, (x0, x1), y, z)


part('Container ESP32 (XIAO S3)', 'container', 3.0, 'est')
left('black', -43, -42, (-19, -1.2), (112, 133))
left('silver', -45.4, -43, (-16, -5), (115, 126))
left('silver', -46.2, -43, (-14.5, -5.5), (128.5, 135))
for y in (-18.2, -2.0):
    left('brass', -44.2, -43, (y - 0.6, y + 0.6), (113, 132))
part('Barometer BMP390', 'container', 1.5, 'est')
left('pcb_blue', -43, -42, (4, 22), (114, 130))
left('silver', -43.8, -43, (11, 13), (121, 123))
left('white', -45, -43, (5, 21), (127, 129))
part('Current sensor INA219', 'container', 2.5, 'est')
left('pcb_blue', -43, -42, (-24, 0), (86, 106))
left('black', -44.2, -43, (-14, -9), (93, 98))
left('silver', -44, -43, (-22, -16), (101, 104))
left('black', -51, -43, (-9, -1), (87, 99))
part('RTC DS3231 with coin cell', 'container', 3.5, 'est')
left('pcb_blue', -43, -42, (4, 26), (84, 107))
left('black', -44.6, -43, (6, 14), (97, 105))
cyl('silver', 'x', (17, 92), 6.2, (-45.2, -43))

part('Container cell 18350', 'container', 25.0, 'cat')
cyl('sleeve', 'z', (49.5, 0), 9.25, (64.5, 99.5))
cyl('silver', 'z', (49.5, 0), 4.5, (99.5, 100.5))
part('Container cell holder, leaf contacts', 'container', 8.0, 'est')
box('black', (40, 43), (-10, 10), (60, 104), cut=[fcyl('z', (49.5, 0), 9.4, (62, 102))])
box('black', (43, 52), (-10, 10), (60, 62))
box('black', (43, 52), (-10, 10), (102, 104))
box('brass', (44, 52), (-3, 3), (62, 64.5))
box('brass', (44, 52), (-3, 3), (100.5, 102))

part('Power rocker switch', 'container', 3.0, 'est')
box('black', (52, 63), (-7, 7), (123, 140.5))
box('red', (63, 64.4), (-4, 4), (126, 138))
for y in (-3, 3):
    box('brass', (48, 52), (y - 0.4, y + 0.4), (130, 134))
part('Container buzzer', 'container', 2.0, 'est')
cyl('black', 'x', (-19, 122), 6.0, ('(BX+BW)', 45.7))
cyl('silver', 'x', (-19, 122), 1.5, (45.7, 46.0))

part('Release camera recorder (RunCam Split 4)', 'container', 10.2, 'cat')
box('fr4', (-14.5, 14.5), (-42.6, -41), (118, 147))
box('black', (-7, 7), (-44.2, -42.6), (126, 139))
box('silver', (-13, -5), (-44.8, -42.6), (119, 130))
box('black', (-7, 7), (-58, -44), (165, 179))
cyl('black', 'z', (0, -51), 4.8, (179, 188))
cyl('silver', 'z', (0, -51), 3.0, (188, 188.6))
box('white', (-4, 4), (-44.6, -42.6), (147, 165))
box('white', (-4, 4), (-46, -44), (163, 165))
for sx in (-12.75, 12.75):
    for z in (120.5, 144.5):
        cyl('silver', 'y', (sx, z), 1.6, (-43.8, -42.6))

part('Latch servo SG90', 'container', 9.0, 'cat')
box('servo', (-24.5, -1.8), (38, 50.2), (153, 175.8))
box('servo', (-9, -6.5), (38, 50.2), (148.4, 153))
box('servo', (-9, -6.5), (38, 50.2), (175.8, 180.6))
cyl('servo', 'x', (44, 169.7), 5.9, (-1.8, 2.2))
cyl('white', 'x', (44, 169.7), 2.4, (2.2, 3.4))
box('white', (-0.6, 1.4), (41.5, 46.5), (169.7, 183.9))

# ================= PocketQube =================
part('Backplate', 'pq')
box('fr4', ('(0*D-BPW/2)', '(BPW/2)'), (Y('(0*D-BPT)'), Y(0)), ('ZB', '(ZB+BPL)'))
for s in (-1, 1):
    for zq in (10, 118):
        pcyl('silver', 'y', (s * 14, zq), 2.0, (-2.8, -1.6))

part('Frame (printed)', 'pq')
wall = 1.2
windows = [fbox((-30, 30), (Y(6), Y(44)), (Z(20), Z(60))), fbox((-30, 30), (Y(6), Y(44)), (Z(74), Z(112))),
           fbox((-19, 19), (Y(30), Y(60)), (Z(20), Z(60))), fbox((-19, 19), (Y(30), Y(60)), (Z(74), Z(112)))]
inner = fbox((-25 + wall, 25 - wall), (Y(wall), Y(50 - wall)), (Z(8.2), Z(119.5)))
usb = fbox((-30, -20), (Y(27), Y(45)), (Z(17), Z(47)))
lens_hole = fcyl('z', (0, Y(25)), 10.5, (Z(115), Z(125)))
box('frame', (-25, 25), (Y(0), Y(50)), (Z(7), Z(121)), cut=[inner, lens_hole, usb] + windows)
pbox('frame', (-23.9, 23.9), (1.1, 48.9), (66, 68),
     cut=[fcyl('z', (0, Y(25)), 6.4, (Z(60), Z(75))), fbox((8.4, 18.8), (Y(27.2), Y(39.6)), (Z(60), Z(75)))])

part('GNSS module (M10, 25 mm patch)', 'pq', 14.0, 'cat')
pbox('fr4', (-13, 13), (12, 38), (14, 15.6))
pbox('white', (-12.5, 12.5), (12.5, 37.5), (10, 14))
pbox('silver', (-4, 4), (21, 29), (9.4, 10))
pbox('black', (-6, 6), (19, 31), (15.6, 17))

part('Cell 18350', 'pq', 25.0, 'cat')
pcyl('sleeve', 'z', (-13, 12), 9.25, (22.5, 57.5))
pcyl('silver', 'z', (-13, 12), 4.5, (57.5, 58.5))
part('Cell holder, leaf contacts', 'pq', 8.0, 'est')
pbox('black', (-23, -3), (1.2, 2.6), (18, 62))
pbox('black', (-23, -3), (2.6, 16), (18, 20))
pbox('black', (-23, -3), (2.6, 16), (60, 62))
pbox('brass', (-16, -10), (2.6, 14), (20, 22.5))
pbox('brass', (-16, -10), (2.6, 14), (58.5, 60))

part('Carrier board', 'pq')
pbox('fr4', (2, 3.6), (3, 47), (18, 65))
for yq in (6, 44):
    for zq in (21, 62):
        pcyl('silver', 'x', (yq, zq), 1.6, (0.8, 2))
pbox('frame', (-0.5, 2), (1.2, 8), (18.5, 23.5))


def pmod(mat, x0, x1, yq, zq):
    pbox(mat, (x0, x1), yq, zq)


part('ESP32 (XIAO S3)', 'pq', 3.0, 'est')
pmod('black', 3.6, 4.6, (5, 23), (36, 57))
pmod('silver', 4.6, 7.0, (8, 19), (39, 50))
pmod('silver', 4.6, 7.8, (9.5, 18.5), (52, 58))
for yq in (5.8, 22):
    pmod('brass', 4.6, 5.8, (yq - 0.6, yq + 0.6), (37, 56))
part('IMU BNO085', 'pq', 3.0, 'est')
pmod('pcb_blue', 3.6, 4.6, (26, 46), (38, 58))
pmod('black', 4.6, 5.8, (33, 39), (45, 51))
pmod('white', 4.6, 7.6, (28, 38), (54, 57.5))
part('Barometer BMP390 (PocketQube)', 'pq', 1.5, 'est')
pmod('pcb_blue', 3.6, 4.6, (28, 46), (19, 35))
pmod('silver', 4.6, 5.4, (36, 38), (26, 28))
part('Current sensor INA219 (PocketQube)', 'pq', 2.5, 'est')
pmod('pcb_blue', 3.6, 4.6, (5, 24), (21, 34))
pmod('black', 4.6, 5.8, (12, 17), (25, 30))

part('Panel release servo (3.7 g)', 'pq', 3.7, 'est')
pbox('servo', (10.5, 19.2), (5, 24), (20, 40))
pcyl('servo', 'x', (20, 34), 3.5, (19.2, 22))
pbox('white', (22, 23.6), (17, 23), (28, 36))
pbox('frame', (19.2, 23.9), (1.2, 5), (20, 40))

part('Yaw gear motor N20 with encoder', 'pq', 11.0, 'est')
pbox('silver', (8.6, 18.6), (27.4, 39.4), (59, 74))
pbox('brass', (8.6, 18.6), (27.4, 39.4), (74, 83))
pbox('fr4', (8.6, 18.6), (27.4, 39.4), (57.4, 59))
pcyl('silver', 'z', (13.6, 33.4), 1.5, (83, 87))
pcyl('brass', 'z', (13.6, 33.4), 3.6, (84, 87))
part('Slip ring, 12.5 mm', 'pq', 5.0, 'est')
pcyl('black', 'z', (0, 25), 6.25, (68, 82))
pcyl('silver', 'z', (0, 25), 3.0, (82, 84))
pcyl('black', 'z', (0, 25), 8.0, (68, 69.5))
part('Camera turntable gear (printed)', 'pq', 2.0, 'est')
pcyl('frame', 'z', (0, 25), 12.4, (84, 87), ri=3.0)

part('Camera recorder (RunCam Split 4)', 'pq', 10.2, 'cat')
pbox('fr4', (-14.5, 14.5), (10.5, 39.5), (88, 89.6))
pbox('black', (-7, 7), (27, 37), (87, 88))
pbox('silver', (-14, -5), (12, 24), (89.6, 93))
pbox('black', (-7, 7), (18, 32), (92, 108))
pcyl('black', 'z', (0, 25), 6.0, (108, 120))
pcyl('silver', 'z', (0, 25), 3.8, (120, 120.8))
for s in (-1, 1):
    for t in (-1, 1):
        pcyl('frame', 'z', (s * 5.5, 25 + t * 5.5), 1.2, (89.6, 92))

part('Buzzer', 'pq', 2.0, 'est')
pcyl('black', 'z', (-13, 38), 6.0, (68, 77.5))
pcyl('silver', 'z', (-13, 38), 1.5, (77.5, 77.9))

part('USB umbilical and RBF switch', 'pq', 4.0, 'est')
pbox('fr4', (-23.8, -22.2), (28, 44), (18, 46))
pbox('silver', (-24.8, -23.8), (31, 40), (21, 28))
pbox('black', (-22.2, -18), (31, 41), (36, 44))
pbox('red', (-25, -23.8), (33, 39), (38, 42))

part('Kill switches (two D2F lever)', 'pq', 1.0, 'cat')
for s in (-1, 1):
    pbox('black', sorted([s * 20, s * 25.8]), (-8.1, -1.6), (2, 14.8))
    pbox('silver', sorted([s * 25.8, s * 26.9]), (-6, -3), (4, 14))
    pcyl('red', 'y', (s * 23, 8), 1.2, (-8.8, -8.1))
    for zq in (3.5, 8.4, 13.3):
        pbox('brass', sorted([s * 22.4, s * 23.6]), (-9.8, -8.1), (zq - 0.5, zq + 0.5))

# ---------- solar panels: hinged on a line along z, swinging outward by PD x 90 degrees ----------
HX, HY = 26.5, 4
ANG = '(PD/D*1.570796)'
U, W = f'(abs(x)-{n(HX)})', f'((y+OY)-{n(HY)})'
S = f'({U}*sin({ANG})+{W}*cos({ANG}))'
T = f'({U}*cos({ANG})-{W}*sin({ANG}))'


def panel(mat, s, t, zq):
    add(mat, mx(span(S, *s), span(T, *t), span('z', Z(zq[0]), Z(zq[1]))),
        (-76, -26, Z(zq[0])), (76, 26, Z(zq[1])))


part('Solar panel boards', 'pq')
panel('fr4', (1.45, 45), (0, 1.2), (8, 120))
part('Solar cells', 'pq', 16.0, 'est')
for s0 in (3, 24.5):
    for i in range(5):
        panel('solar', (s0, s0 + 19.5), (1.2, 2.8), (9.5 + 22 * i, 30 + 22 * i))
part('Panel hinges', 'pq', 3.0, 'est')
for s in (-1, 1):
    for zq in (14, 46, 78, 110):
        pcyl('brass', 'z', (s * HX, HY), 1.4, (zq - 5, zq + 5))

# ---------- boom: link 1 swings about a hinge near the nadir edge, link 2 stays parallel to the axis ----------
HZ, HQ, DROP = f'(ZB+BPL-{n(3)})', n(-4), n(4.5)
L = f'((ZB+BPL+REACH-{HZ})/2)'
A1 = '(3.141593*(1-BD/D))'
EQ = f'({HQ}-{L}*sin({A1}))'
EZ = f'({HZ}+{L}*cos({A1}))'
YQ = '(y+OY)'
h = f'min(max((({YQ}-{HQ})*(0-sin({A1}))+(z-{HZ})*cos({A1}))/{L},0),1)'

part('Boom carbon tubes', 'pq')
rad1 = f'sqrt(x^2+({YQ}-{HQ}+{L}*sin({A1})*{h})^2+(z-{HZ}-{L}*cos({A1})*{h})^2)'
add('carbon', mx(f'({rad1}-TR)', f'(1*D-{rad1})'), (-2, -147, 63), (2, -24, 296))
rad2 = f'sqrt(x^2+(y-({EQ}-{DROP}-OY))^2)'
add('carbon', mx(f'({rad2}-TR)', f'(1*D-{rad2})', span('z', EZ, f'({EZ}+{L})')), (-2, -148, 63), (2, -26, 410))
part('Boom hinges and springs', 'pq', 3.0, 'est')
for s in (-1, 1):
    box('brass', sorted([s * 2.1, s * 3.6]), (Y(-6.5), Y('(0*D-BPT)')), (f'({HZ}-{n(3)})', f'({HZ}+{n(3)})'))
    add('brass', fbox(sorted([s * 2.1, s * 3.6]), (f'({EQ}-{DROP}-{n(2)}-OY)', f'({EQ}+{n(2)}-OY)'),
                      (f'({EZ}-{n(3)})', f'({EZ}+{n(3)})')), (-4, -150, 58), (4, -24, 300))
    add('silver', fcyl('x', (f'({EQ}-OY)', EZ), 1.9, sorted([s * 3.6, s * 5.0]), ri=1.1), (-6, -148, 58), (6, -24, 300))
    cyl('silver', 'x', (Y(-4), HZ), 1.9, sorted([s * 3.6, s * 5.0]), ri=1.1)
part('Magnetometer board', 'pq', 1.5, 'est')
for mat, dx, dy, dz in (('pcb_blue', (-6, 6), (-0.6, 0.6), (-12, 0)), ('black', (-1.5, 1.5), (0.6, 1.2), (-6, -3)),
                        ('white', (-5, 5), (-1.6, -0.6), (-11, -8))):
    yc = f'({EQ}-{DROP}-{n(3.2)}-OY)'
    add(mat, fbox(dx, (f'({yc}+{n(dy[0])})', f'({yc}+{n(dy[1])})'), (f'({EZ}+{L}+{n(dz[0])})', f'({EZ}+{L}+{n(dz[1])})')),
        (-7, -152, 156), (7, -28, 410))

part('PocketQube parachute pack', 'chute', 0.0, 'est')
q = [f'max(abs(x)-{n(22)},0*D)', f'max(abs(y-{Y(23)})-{n(17)},0*D)', f'max(abs(z-{n(30)})-{n(16)},0*D)']
grooves = mn(*[f'(abs(z-{n(z)})-{n(0.7)})' for z in (16, 23, 30, 37, 44)])
body = f'(sqrt({q[0]}^2+{q[1]}^2+{q[2]}^2)-{n(6)})'
add('fabric', mx(body, neg(mx(grooves, neg(f'({body}+{n(1.0)})')))), (-28, -25, 8), (28, 22, 52))
box('white', (-3, 3), (Y(19), Y(27)), (52, 55))

# allowances with no geometry: (name, group, grams, source)
ALLOWANCE = [
    ('Container wiring and connectors', 'container', 15, 'est'), ('Container small screws and inserts', 'container', 8, 'est'),
    ('Container parachute, lines, Kevlar', 'container', 25, 'est'), ('Wiring and connectors', 'pq', 12, 'est'),
    ('Small screws and inserts', 'pq', 6, 'est'), ('PocketQube parachute and lines', 'chute', 35, 'est'),
]
