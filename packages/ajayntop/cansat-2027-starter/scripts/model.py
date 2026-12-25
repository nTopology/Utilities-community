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
    ('TR', 'Boom tube radius', 2.), ('REACH', 'Boom reach from nadir edge', 230.), ('D', 'One millimetre', 1.),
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
    'harness': ('#e0a81e', 'Diffuse', 1.5),
}

PARTS = {}  # name -> dict(group, mass, source, prims=[(material, field, lo, hi)])
_cur = None


def part(name, group, mass=None, source='vol'):
    global _cur
    _cur = PARTS[name] = dict(group=group, mass=mass, source=source, prims=[])


def n(v):
    return v if isinstance(v, str) else f'({round(v, 4)}*D)'


def val(e):
    return eval(n(e).replace('^', '**'), dict(V, sqrt=math.sqrt, sin=math.sin, cos=math.cos, min=min, max=max))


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
    fcyl('x', (HINGE_Y, HINGE_Z), 2.9, (-19.2, 19.2)), fcyl('x', (HINGE_Y, HINGE_Z), 0.85, (-19.2, 19.2)), fcyl('y', (0, PIN_Z), 1.6, (29, 43)),
    fcyl('z', (-51, 0), 5, (f'(H-{n(20)})', f'(H+{n(5)})')),
    fcyl('x', (HINGE_Y, f'({HINGE_Z}-{n(2.5)})'), 0.55, (-22, 22)),   # holes for the lid stop pins
    fbox((-15.2, 15.2), (f'({HINGE_Y}-{n(3.4)})', f'({YI0}+{n(0.1)})'), (f'(H-{n(4.5)})', f'(H+{n(5)})')),   # relief behind the hinge
    f'(0*D-(sqrt(x^2+y^2)+z-H-R+{n(1)})*0.7071)'])

SHELL_CUT = [fcyl('x', (0, 30), 5, (-70, 70)), fbox((54, 70), (-7.5, 7.5), (123, 141))]
SR = f'(R-{n(0.5)})'
part('Shell half, switch side (printed)', 'wrap')
cyl('wrap', 'z', (0, 0), SR, ('TD', HT), ri=f'({SR}-SW)', cut=SHELL_CUT + [f'(x-{n(0.15)})'])
cyl('wrap', 'z', (0, 0), f'({SR}-SW)', (f'(TD+{n(2.2)})', f'({HT}-{n(2.2)})'), ri=f'({SR}-2*SW)',
    cut=[span('x', -6, 4).join(('(0*D-', ')'))])      # 6 mm lap tongue under the other half
part('Shell half, camera side (printed)', 'wrap')
cyl('wrap', 'z', (0, 0), SR, ('TD', HT), ri=f'({SR}-SW)', cut=SHELL_CUT + [f'(0*D-x-{n(0.15)})'])

ARCS = f'(min(abs(x),abs(y))-{n(9)})'       # four short arcs, clear of the ribs and the seams
for name_, group_, z_ in (('Shell locating arcs, chute end', 'container', ('TD', f'(TD+{n(2)})')),
                          ('Shell locating arcs, exit end', 'exit', (f'({HT}-{n(2)})', HT))):
    part(name_, group_)
    cyl('ply', 'z', (0, 0), f'({SR}-SW-{n(0.1)})', z_, ri=f'({SR}-SW-{n(1.4)})',
        cut=[neg(ARCS), fbox((-7, 7), (50, 70), (0, 'H'))])

part('Bay, ribs and mounts', 'container')
box('petg', ('(0*D-BX-BW)', '(BX+BW)'), (YO0, YO1), ('TD', HT),
    cut=[fbox(('(0*D-BX)', 'BX'), (YI0, YI1), (0, 'H')), fcyl('y', (0, PIN_Z), 1.6, (29, 43)), fcyl('x', (0, 30), 4, (-40, 40)), fcyl('x', (-19, 178), 1.6, (30, 40))])
for sx in (1, -1):
    for sy in (1, -1):
        cx, cy = f'({sx}*(BX+BW-{n(0.5)}))', YO1 if sy > 0 else YO0
        ex, ey = sx * 44.2, sy * 44.2
        dx, dy = f'({n(ex)}-{cx})', f'({n(ey)}-{cy})'
        h = f'min(max(((x-{cx})*{dx}+(y-{cy})*{dy})/({dx}^2+{dy}^2),0),1)'
        add('petg', mx(f'(sqrt((x-{cx}-{dx}*{h})^2+(y-{cy}-{dy}*{h})^2)-{n(1.2)})', span('z', 'TD', HT), neg(BOLT), neg(span('z', *((137.5, 142.5) if sy > 0 else (53.5, 58.5))))),   # slot for the harness
            (min(sx * 30, ex), min(sy * 30, ey), 'TD'), (max(sx * 30, ex), max(sy * 30, ey), HT))
        cyl('petg', 'z', (f'({sx}*0.7071*BC)', f'({sy}*0.7071*BC)'), 3.6, ('TD', HT), ri=1.6)
for sy in (-22, 22):                       # carrier board standoffs
    for z in (66, 134):
        cyl('petg', 'x', (sy, z), 2.8, (-40.4, '(0*D-BX-BW)'), ri=1.1)
for sy in (-12, 12):                       # release camera standoffs
    for z in (148, 162):
        cyl('petg', 'x', (sy, z), 2.4, (-42, '(0*D-BX-BW)'), ri=1.0)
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
for x_ in ((-18, -12), (12, 18)):                       # two posts astride the lens bear on the PocketQube end face
    box('petg', x_, (Y(18), Y(30)), (Z(122.5), f'(H-{n(3)})'))
    box('black', x_, (Y(18), Y(30)), (Z(121.2), Z(122.5)))       # foam faces take up the rail play

part('Lid opening spring', 'exit', 0.8, 'est')
for sx in (-17.2, 17.2):
    cyl('silver', 'x', (HINGE_Y, HINGE_Z), 1.8, (sx - 1.6, sx + 1.6), ri=0.85)

part('Latch pin', 'container')
cyl('silver', 'y', (0, PIN_Z), 1.3, (29, 43.5))

part('Latch link wire', 'container', 0.3, 'est')
box('silver', (-0.5, 1.3), (42.2, 43.4), (183.4, 184.2))

part('Latch released sensor', 'container', 1.0, 'est')
box('black', (-3, 3), (49.6, 54), (175, 182.5))
box('brass', (-1, 1), (49.6, 50.6), (182.5, 185))

part('PocketQube clear sensor', 'container', 1.0, 'est')
box('black', (29.8, 34.8), (Y(3), Y(8)), (174, 183.4))
box('white', (29.8, 30.8), (Y(4), Y(7)), (178, 182))

part('Rail end stops', 'container')
for s_ in (1, -1):
    box('petg', sorted([s_ * 27, s_ * 35]), (Y(-4), Y(2.2)), (f'(ZB-{n(3)})', 'ZB'))

part('Tie rods, button heads, standoffs', 'container')
for sx in (1, -1):
    for sy in (1, -1):
        c = (f'({sx}*0.7071*BC)', f'({sy}*0.7071*BC)')
        cyl('silver', 'z', c, 1.4, (0.5, f'(H-{n(0.5)})'))
        cyl('silver', 'z', c, 2.85, (1.3, 3.0), ri=1.4)
        cyl('silver', 'z', c, 2.85, (f'(H-{n(3)})', f'(H-{n(1.3)})'), ri=1.4)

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

part('Container 5 V boost converter', 'container', 3.0, 'est')
left('pcb_blue', -43, -42, (-18, -2), (70, 84))
left('black', -46, -43, (-14, -6), (73, 81))
part('Container flex antenna', 'container', 1.0, 'est')
box('black', (20, 30), (-55, -54.4), (60, 100))
part('Cell retaining straps', 'container', 1.0, 'est')
box('black', (59.2, 60.2), (-10, 10), (78, 86), cut=[])
box('black', (43, 59.2), (-10, -9.4), (78, 86))
box('black', (43, 59.2), (9.4, 10), (78, 86))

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
box('fr4', (-43.6, -42), (-14.5, 14.5), (143, 167))
box('black', (-45.2, -43.6), (-7, 7), (148, 161))
box('black', (-58, -44), (-7, 7), (169, 179))
cyl('black', 'z', (-51, 0), 4.8, (179, 188))
cyl('silver', 'z', (-51, 0), 3.0, (188, 188.6))
box('white', (-46, -43.6), (-4, 4), (167, 169))
for sy in (-12, 12):
    for z in (148, 162):
        cyl('silver', 'x', (sy, z), 1.6, (-44.8, -43.6))

part('Latch servo SG90', 'container', 9.0, 'cat')
box('servo', (-24.5, -1.8), (38, 50.2), (153, 175.8))
box('servo', (-9, -6.5), (38, 50.2), (148.4, 153))
box('servo', (-9, -6.5), (38, 50.2), (175.8, 180.6))
cyl('servo', 'x', (44, 169.7), 5.9, (-1.8, 2.2))
cyl('white', 'x', (44, 169.7), 2.4, (2.2, 3.4))
box('white', (-0.6, 1.4), (41.5, 46.5), (169.7, 183.9))

# ================= PocketQube =================
part('Backplate', 'pq')
box('fr4', ('(0*D-BPW/2)', '(BPW/2)'), (Y('(0*D-BPT)'), Y(0)), ('ZB', '(ZB+BPL)'), cut=[fcyl('y', (0, Z(117)), 1.6, (Y(-5), Y(3)))] + [fcyl('y', (x_, Z(12)), 1.4, (Y(-5), Y(3))) for x_ in (-18, 18)])
for s in (-1, 1):
    for zq in (10, 118):
        pcyl('silver', 'y', (s * 14, zq), 2.0, (-2.8, -1.6))

part('Frame (printed)', 'pq')
wall = 1.2
windows = [fbox((-30, 30), (Y(6), Y(44)), (Z(20), Z(60))), fbox((-30, 30), (Y(6), Y(44)), (Z(74), Z(112))),
           fbox((-19, 19), (Y(30), Y(60)), (Z(20), Z(60))), fbox((-19, 19), (Y(30), Y(60)), (Z(74), Z(112)))]
inner = fbox((-25 + wall, 25 - wall), (Y(wall), Y(50 - wall)), (Z(8.2), Z(119.5)))
eye_hole = fcyl('z', (0, Y(19)), 1.7, (Z(5), Z(10)))
lens_hole = fcyl('z', (0, Y(25)), 10.5, (Z(115), Z(125)))
SPLIT_BASE, SPLIT_COVER = f'({Y(44)}-y)', f'(y-{Y(44.2)})'
grommets = [fcyl('z', (-1, Y(10)), 2.2, (Z(60), Z(75))), fcyl('z', (-16, Y(37)), 2.2, (Z(115), Z(124)))]
shell_cuts = [inner, lens_hole, eye_hole] + windows + grommets
box('frame', (-25, 25), (Y(0), Y(50)), (Z(7), Z(121)), cut=shell_cuts + [SPLIT_BASE])
pbox('frame', (-23.9, 23.9), (1.1, 44), (66, 68),
     cut=[fcyl('z', (0, Y(25)), 6.4, (Z(60), Z(75))), fbox((8.4, 18.8), (Y(27.2), Y(39.6)), (Z(60), Z(75))), grommets[0]])
SCREWS = [(sx_, zq_) for sx_ in (-21.4, 21.4) for zq_ in (11, 116.5)]
for sx_, zq_ in SCREWS:                                          # corner posts with heat-set inserts
    pbox('frame', sorted([sx_ - 2.6 * (1 if sx_ < 0 else -1), sx_ + 2.5 * (1 if sx_ < 0 else -1)]), (37, 44), (zq_ - 2.9, zq_ + 3.1),
         cut=[fcyl('y', (sx_, Z(zq_)), 1.6, (Y(38.8), Y(45)))])

part('Frame cover (printed)', 'pq')
box('frame', (-25, 25), (Y(0), Y(50)), (Z(7), Z(121)),
    cut=shell_cuts + [SPLIT_COVER] + [fcyl('y', (sx_, Z(zq_)), 1.9, (Y(40), Y(55))) for sx_, zq_ in SCREWS])
for sx_, zq_ in SCREWS:
    cyl('frame', 'y', (sx_, Z(zq_)), 2.5, (Y(44.2), Y(48.8)), ri=1.1)
    cyl('frame', 'y', (sx_, Z(zq_)), 2.5, (Y(48.7), Y(50)), ri=1.9)

part('Frame screws and inserts (4 x M2)', 'pq', 0.0, 'est')
for sx_, zq_ in SCREWS:
    cyl('brass', 'y', (sx_, Z(zq_)), 1.6, (Y(39), Y(44)), ri=1.0)
    cyl('silver', 'y', (sx_, Z(zq_)), 0.95, (Y(39.5), Y(48.8)))
    cyl('silver', 'y', (sx_, Z(zq_)), 1.85, (Y(48.8), Y(50)))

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
pbox('servo', (8.5, 17.7), (30, 48.6), (21, 33))
pcyl('servo', 'y', (13, 27), 3.0, (48.6, 49.2))
pbox('white', (0.6, 15), (49.2, 50.4), (32.6, 35))
pbox('frame', (17.7, 23.9), (44.2, 48.9), (23, 31))
part('Panel release line and pin', 'pq', 0.4, 'est')
pcyl('silver', 'z', (0, 51.3), 0.8, (25, 34))
pcyl('white', 'x', (51.3, 29), 0.4, (-26.2, 26.2))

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
part('Turntable bearing and support', 'pq', 2.0, 'est')
pcyl('silver', 'z', (0, 25), 8.6, (82, 84), ri=6.4)
pcyl('frame', 'z', (0, 25), 8.6, (69.5, 82), ri=7.4)
part('5 V boost converter (PocketQube)', 'pq', 3.0, 'est')
pmod('pcb_blue', 0.8, 2, (24, 42), (24, 37))
pmod('black', -1.6, 0.8, (30, 38), (26, 34))
part('RTC with coin cell (PocketQube)', 'pq', 3.0, 'est')
pmod('pcb_blue', 0.8, 2, (24, 40), (40, 50))
pcyl('silver', 'x', (34, 44), 5.0, (-1.4, 0.8))
part('Motor driver', 'pq', 1.5, 'est')
pmod('pcb_blue', 0.8, 2, (24, 40), (52, 64))
pmod('black', -0.4, 0.8, (29, 35), (55, 61))
part('Flex antenna (PocketQube)', 'pq', 1.0, 'est')
pbox('black', (-23.7, -23.1), (24, 44), (80, 112))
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
pbox('fr4', (-24, -8), (31, 43), (121, 122.6))
pbox('silver', (-21, -12), (34, 41), (122.6, 125.8))
pbox('black', (-24, -21.4), (32, 42), (122.6, 125))
pbox('red', (-23.4, -22), (35, 39), (125, 126.6))

part('Parachute eye and bolt', 'pq', 2.0, 'est')
pcyl('silver', 'x', (19, 3.2), 3.2, (-1, 1), ri=1.7)
pcyl('silver', 'z', (0, 19), 1.5, (6, 10))

part('Kill switches (two D2F lever)', 'pq', 1.0, 'cat')
for s in (-1, 1):
    pbox('black', sorted([s * 20, s * 25.8]), (-8.1, -1.6), (2, 14.8))
    pbox('silver', sorted([s * 25.8, s * 26.9]), (-6, -3), (4, 14))
    pcyl('red', 'y', (s * 23, 8), 1.2, (-8.8, -8.1))
    for zq in (3.5, 8.4, 13.3):
        pbox('brass', sorted([s * 22.4, s * 23.6]), (-9.8, -8.1), (zq - 0.5, zq + 0.5))

# ---------- solar panels: hinged on a line along z, swinging outward by PD x 90 degrees ----------
HX, HY = 26.5, 5.5
ANG = '(PD/D*1.570796)'
U, W = f'(abs(x)-{n(HX)})', f'((y+OY)-{n(HY)})'
S = f'({U}*sin({ANG})+{W}*cos({ANG}))'
T = f'({U}*cos({ANG})-{W}*sin({ANG}))'


def panel(mat, s, t, zq):
    add(mat, mx(span(S, *s), span(T, *t), span('z', Z(zq[0]), Z(zq[1]))),
        (-76, -26, Z(zq[0])), (76, 26, Z(zq[1])))


part('Solar panel boards', 'pq')
panel('fr4', (1.3, 45), (0, 1.2), (8, 120))
panel('fr4', (45, 46.6), (-0.2, 1.2), (26, 32))       # lug the release line loops over
part('Solar cells', 'pq', 16.0, 'est')
for s0 in (3, 24.5):
    for i in range(5):
        panel('solar', (s0, s0 + 19.5), (1.2, 2.8), (9.5 + 22 * i, 30 + 22 * i))
part('Panel hinges', 'pq', 3.6, 'est')
for s_ in (-1, 1):
    pcyl('brass', 'z', (s_ * HX, HY), 0.75, (10, 118))                    # 1.5 mm brass rod
    for zq in (14, 60, 110):                                              # frame knuckles
        pcyl('frame', 'z', (s_ * HX, HY), 1.4, (zq - 4, zq + 4), ri=0.8)
        pbox('frame', sorted([s_ * 25, s_ * 25.6]), (HY - 1.4, HY + 1.4), (zq - 4, zq + 4))
    for zq in (24, 96):                                                   # panel knuckles
        pcyl('frame', 'z', (s_ * HX, HY), 1.4, (zq - 5, zq + 5), ri=0.8)
part('Panel springs', 'pq', 0.6, 'est')
for s_ in (-1, 1):
    for zq in (36, 84):
        pcyl('brass', 'z', (s_ * HX, HY), 1.45, (zq - 3, zq + 3), ri=0.8)
part('Panel stops and open contacts', 'pq', 1.0, 'est')
for s_ in (-1, 1):
    for zq in (48, 72):
        pbox('frame', sorted([s_ * 25, s_ * 28.6]), (2.4, 3.8), (zq - 3, zq + 3))
        pbox('brass', sorted([s_ * 27.4, s_ * 28.6]), (3.8, 4.25), (zq - 1.5, zq + 1.5))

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
PINS = [neg(fcyl('x', (f'({HQ}-OY)', HZ), 1.0, (-6, 6))), neg(fcyl('x', (f'({EQ}-OY)', EZ), 1.0, (-6, 6))),
        neg(fcyl('x', (f'({EQ}-{DROP}-OY)', EZ), 1.0, (-6, 6)))]
add('carbon', mx(f'({rad1}-TR)', f'(1*D-{rad1})', *PINS), (-2, -154, 58), (2, -22, 305))
rad2 = f'sqrt(x^2+(y-({EQ}-{DROP}-OY))^2)'
add('carbon', mx(f'({rad2}-TR)', f'(1*D-{rad2})', span('z', EZ, f'({EZ}+{L}-{n(12)})'), *PINS), (-2, -154, 58), (2, -24, 420))
part('Boom hinges and springs', 'pq', 3.0, 'est')
for s in (-1, 1):
    box('brass', sorted([s * 2.1, s * 3.6]), (Y(-6.5), Y('(0*D-BPT)')), (f'({HZ}-{n(3)})', f'({HZ}+{n(3)})'), cut=[fcyl('x', (Y(-4), HZ), 1.0, (-6, 6))])
    add('brass', mx(fbox(sorted([s * 2.1, s * 3.6]), (f'({EQ}-{DROP}-{n(2)}-OY)', f'({EQ}+{n(2)}-OY)'),
                      (f'({EZ}-{n(3)})', f'({EZ}+{n(3)})')), PINS[1], PINS[2]), (-4, -154, 58), (4, -22, 305))
    add('silver', fcyl('x', (f'({EQ}-OY)', EZ), 1.9, sorted([s * 3.6, s * 5.0]), ri=1.1), (-6, -154, 58), (6, -22, 305))
    cyl('silver', 'x', (Y(-4), HZ), 1.9, sorted([s * 3.6, s * 5.0]), ri=1.1)
part('Boom hinge pins', 'pq', 0.8, 'est')
cyl('silver', 'x', (Y(-4), HZ), 0.95, (-5, 5))                             # brass in the build: no steel near the sensor
for q_ in (f'({EQ}-OY)', f'({EQ}-{DROP}-OY)'):
    add('brass', fcyl('x', (q_, EZ), 0.95, (-5, 5)), (-6, -154, 58), (6, -22, 305))

part('Boom latch leaves and open sensor', 'pq', 0.5, 'est')
pbox('brass', (-1.5, 1.5), (-2.0, -1.6), (123, 127))
add('brass', fbox((-1.5, 1.5), (f'({EQ}-{n(2.45)}-OY)', f'({EQ}-{n(2.05)}-OY)'), (f'({EZ}+{n(3)})', f'({EZ}+{n(6)})')),
    (-3, -154, 58), (3, -22, 305))

part('Boom release servo and hook', 'pq', 4.2, 'est')
pbox('servo', (9, 27), (-10.4, -1.8), (30, 42))
SHIFT = '(min(BD*20,D)*12/D*D)'
add('white', mx(span('x', f'({SHIFT}-{n(3)})', f'({SHIFT}+{n(9)})'), span('y', Y(-11.6), Y(-10.7)), span('z', Z(34), Z(37))),
    (-5, Y(-13), Z(33)), (23, Y(-9), Z(38)))

part('Magnetometer board', 'pq', 1.5, 'est')
for mat, dx, dy, dz in (('pcb_blue', (-5, 5), (-0.6, 0.6), (-12, 0)), ('black', (-1.5, 1.5), (0.6, 1.2), (-6, -3)),
                        ('white', (-4, 4), (-1.4, -0.6), (-11, -8))):
    yc = f'({EQ}-{DROP}-OY)'
    add(mat, fbox(dx, (f'({yc}+{n(dy[0])})', f'({yc}+{n(dy[1])})'), (f'({EZ}+{L}+{n(dz[0])})', f'({EZ}+{L}+{n(dz[1])})')),
        (-7, -154, 156), (7, -26, 420))

part('PocketQube parachute pack', 'chute', 0.0, 'est')
q = [f'max(abs(x)-{n(22)},0*D)', f'max(abs(y-{Y(23)})-{n(17)},0*D)', f'max(abs(z-{n(30)})-{n(16)},0*D)']
grooves = mn(*[f'(abs(z-{n(z)})-{n(0.7)})' for z in (16, 23, 30, 37, 44)])
body = f'(sqrt({q[0]}^2+{q[1]}^2+{q[2]}^2)-{n(6)})'
add('fabric', mx(body, neg(mx(grooves, neg(f'({body}+{n(1.0)})')))), (-28, -25, 8), (28, 22, 52))
cyl('silver', 'z', (0, Y(19)), 2.2, (52, 55.2))             # ball-bearing swivel
box('white', (-0.6, 0.6), (Y(18.4), Y(19.6)), (55.2, 55.9))

# ---------- lid: ledges against a load from outside, and a stop at 115 degrees ----------
part('Lid ledges', 'exit')
for sx_ in (-1, 1):
    box('petg', sorted([sx_ * 32, sx_ * 35]), (10, f'({YI1}-{n(5)})'), (f'(H-{n(5)})', f'(H-{n(3)})'))


def capsule(a, b, r):
    """Distance field of a round wire from point a to point b; coordinates may be expressions."""
    a, b = [n(v) for v in a], [n(v) for v in b]
    d = [f'({q}-{p})' for p, q in zip(a, b)]
    rel = [f'({ax}-{p})' for ax, p in zip('xyz', a)]
    h = f'min(max(({"+".join(f"{u}*{v}" for u, v in zip(rel, d))})/({"+".join(f"{v}^2" for v in d)}),0),1)'
    return f'(sqrt({"+".join(f"({u}-{v}*{h})^2" for u, v in zip(rel, d))})-{n(r)})'


def wire(mat, pts, r, box_=None):
    for a, b in zip(pts, pts[1:]):
        lo = [min(val(p), val(q)) - r for p, q in zip(a, b)]
        hi = [max(val(p), val(q)) + r for p, q in zip(a, b)]
        if box_:
            lo, hi = box_
        add(mat, capsule(a, b, r), lo, hi)


def P(x, yq, zq):
    return (x, Y(yq), Z(zq))


part('Lid stop nibs', 'exit', 0.1, 'est')
part_nibs = PARTS['Lid stop nibs']
for sx_ in ((-14, -12), (12, 14)):
    ang = math.radians(133)
    d = lambda rr: (f'({HINGE_Y}+{n(rr * math.cos(ang))})', f'({HINGE_Z}+{n(rr * math.sin(ang))})')
    (y0, z0), (y1, z1) = d(1.6), d(2.35)
    h_ = f'min(max(((y-{y0})*({y1}-{y0})+(z-{z0})*({z1}-{z0}))/(({y1}-{y0})^2+({z1}-{z0})^2),0),1)'
    add('petg', mx(f'(sqrt((y-{y0}-({y1}-{y0})*{h_})^2+(z-{z0}-({z1}-{z0})*{h_})^2)-{n(0.5)})', span('x', *sx_)),
        (sx_[0], val(HINGE_Y) - 3.2, val(HINGE_Z) - 0.5), (sx_[1], val(HINGE_Y) + 0.5, val(HINGE_Z) + 2.4))
part('Lid stop pins', 'exit', 0.2, 'est')
for sx_ in ((-21.5, -11.5), (11.5, 21.5)):
    cyl('silver', 'x', (HINGE_Y, f'({HINGE_Z}-{n(2.5)})'), 0.5, sx_)

part('Canopy extraction anchor and line', 'chute', 0.3, 'est')
cyl('silver', 'z', (0, Y(8)), 2.0, (6, 7.4), ri=1.0)
wire('white', [(0, Y(8), 7), (0, Y(8), 9), (0, Y(12), 12)], 0.4)

part('Cell strap (PocketQube)', 'pq', 0.3, 'est')
pbox('black', (-23, -3), (21.4, 22.1), (38, 42))
pbox('black', (-23, -22.2), (2.6, 21.4), (38, 42))
pbox('black', (-3.8, -3), (2.6, 21.4), (38, 42))
part('Solar voltage sense divider', 'pq', 0.2, 'est')
pbox('black', (1.2, 2), (9, 13), (22, 26))

# ---------- connectors (their mass is inside the wiring allowances) ----------
part('Container connectors (JST, 5)', 'container', 0.0, 'est')
for y_ in ((-18, -12), (-10, -4), (-2, 6), (8, 16)):
    box('white', (-46.4, -42), y_, (63, 68))
box('white', (-46.4, -43), (-12, -2), (135.4, 138))
part('PocketQube connectors (JST, 6)', 'pq', 0.0, 'est')
for yq_, zq_ in (((8, 13), (30, 36)), ((8, 13), (40, 46)), ((15, 21), (30, 36)), ((15, 21), (50, 56)), ((8, 13), (52, 58))):
    pbox('white', (-1.4, 2), yq_, zq_)
pbox('white', (4, 8), (44.4, 48.4), (35.6, 39))

# ---------- container harness: round bundles, stowed route (mass is inside the wiring allowance) ----------
part('Container harness', 'container', 0.0, 'est')
W = 1.0
wire('harness', [(49.5, 0, 101), (49.5, 0, 106), (48, 11, 112), (48, 11, 128), (50, 0, 132)], W)   # cell past the shelf to the switch
wire('harness', [(50, 0, 132), (48, 20, 138), (46, 40, 140), (40, 46.5, 140), (-40, 46.5, 140), (-46, 40, 134),
                 (-45, 29, 66), (-44.5, -15, 60), (-44.5, -15, 64)], W)                             # switch round the +y side to the board
wire('harness', [(-44.5, -7, 64), (-44.5, -7, 59), (-45, 28, 62), (-47, 39, 72), (-46, 42, 140), (-36, 47, 150), (-20, 44, 156)], W)   # latch servo
wire('harness', [(-36, 47, 150), (-30, 52, 160), (-28, 52, 182), (-6, 52, 182), (-2, 52, 179)], 0.7)   # latch released sensor
wire('harness', [(48, 11, 128), (42, -12, 130), (39.5, -19, 170), (39.5, -19, 178), (34, -19, 178)], 0.7)   # PocketQube clear sensor, through the bay wall
wire('harness', [(42, -12, 130), (43, -19, 123)], 0.7)                                              # buzzer
wire('harness', [(-44.5, 2, 64), (-44.5, 2, 58), (-46, -34, 56), (-46, -40, 56), (-38, -49, 56), (22, -53, 60), (24, -54.2, 62)], 0.7)   # antenna
wire('harness', [(-44.5, -7, 137), (-46, -7, 140), (-47, -8, 150), (-45, -8, 152)], 0.7)              # release camera

# ---------- PocketQube harness ----------
part('PocketQube harness', 'pq', 0.0, 'est')
wire('harness', [P(-0.5, 10.5, 33), P(-1.5, 4, 38), P(-1.5, 4, 61.5), P(-12, 9, 61)], 0.7)            # cell
wire('harness', [P(-0.5, 10.5, 43), P(-2, 5, 40), P(-2, 2.2, 14), P(-18, 2.2, 12), P(-18, -3.5, 12), P(-20.5, -4, 12)], 0.7)   # kill switch, left
wire('harness', [P(-2, 2.2, 14), P(18, 2.2, 12), P(18, -3.5, 12), P(20.5, -4, 12)], 0.7)             # kill switch, right
wire('harness', [P(-0.5, 10.5, 55), P(-1, 10, 62), P(-1, 10, 69), P(-2.5, 19, 68.8)], 0.8)   # slip ring
wire('harness', [P(-1, 10, 62), P(-1, 10, 112), P(-16, 37, 116), P(-16, 37, 121)], 0.8)              # USB and remove-before-flight
wire('harness', [P(-1, 10, 72), P(-13, 18, 72), P(-13, 33, 72)], 0.6)                                # buzzer
wire('harness', [P(0.5, 26, 14.8), P(-1, 14, 20), P(-1, 14, 26), P(-0.5, 17, 33)], 0.7)              # GNSS
wire('harness', [P(-0.5, 18, 53), P(-1, 10, 62)], 0.6)
wire('harness', [P(-0.5, 18, 33), P(-2, 17, 42)], 0.6)

part('Panel hinge wires', 'pq', 0.0, 'est')
for s_ in (-1, 1):
    u_ = f'({n(-0.5)}*cos({ANG})+{n(9)}*sin({ANG}))'        # point fixed on the inner face of the panel
    w_ = f'({n(9)}*cos({ANG})-({n(-0.5)})*sin({ANG}))'
    end = (f'({s_}*({n(HX)}+{u_}))', f'({n(HY)}+{w_}-OY)', Z(42))
    wire('harness', [(f'({s_}*{n(22)})', Y(9), Z(42)), (f'({s_}*{n(24.6)})', Y(10), Z(42)), end], 0.5,
         box_=((min(s_ * 20, s_ * 40), Y(-2), Z(40)), (max(s_ * 20, s_ * 40), Y(17), Z(44))))

part('Boom wires', 'pq', 0.0, 'est')
# inside both tubes, with a slack loop outside each hinge
on1 = lambda t: (0, f'({HQ}-{L}*sin({A1})*{t}-OY)', f'({HZ}+{L}*cos({A1})*{t})')
on2 = lambda d_: (0, f'({EQ}-{DROP}-OY)', f'({EZ}+{n(d_)})')
big = ((-8, -156, 56), (8, -18, 305))
wire('harness', [P(0, 2, 117), P(0, -1.8, 117), P(6.2, -5, 119), on1(f'({n(10)}/{L})')], 0.45, box_=big)
wire('harness', [on1(f'({n(10)}/{L})'), on1(f'(1-{n(10)}/{L})')], 0.45, box_=big)
wire('harness', [on1(f'(1-{n(10)}/{L})'), (6.4, f'({EQ}-{DROP}/2-OY)', EZ), on2(10)], 0.45, box_=big)
wire('harness', [on2(10), (0, f'({EQ}-{DROP}-OY)', f'({EZ}+{L}-{n(12)})')], 0.45, box_=big)

# allowances with no geometry: (name, group, grams, source)
ALLOWANCE = [
    ('Container wiring and connectors', 'container', 18, 'est'), ('Container small screws and inserts', 'container', 8, 'est'),
    ('Container parachute, lines, Kevlar', 'container', 25, 'est'), ('Wiring and connectors, including both deploy joints', 'pq', 16, 'est'),
    ('Small screws and inserts', 'pq', 6, 'est'), ('PocketQube parachute and lines', 'chute', 35, 'est'),
]
