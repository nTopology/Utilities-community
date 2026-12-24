# Static load cases at 30 g in their own notebook: import the meshes exported by fe_mesh.py, then boundary
# conditions and Static Analysis only. Run dims(), build(name), export(name, kind).
import sys, importlib, time, os
HERE = r'C:\path\to\this\scripts\folder'   # edit before running
sys.path.insert(0, HERE) if HERE not in sys.path else None
import model; importlib.reload(model)
nb = notebook
M = model
n, V = M.n, M.val
G = 30 * 9.81
PQ_KG, ALL_KG = 0.287, 0.900
TOP_N = 100.0   # upper CanSat resting on the lid under boost, assumed

def cylz(x, y, r, z0, z1): return M.fcyl('z', (x, y), r, (z0, z1))

bolts = [(f'({sx}*0.7071*BC)', f'({sy}*0.7071*BC)') for sx in (1, -1) for sy in (1, -1)]
ymid = f'(({M.YI0}+{M.YI1})/2)'
CASES = {
    'lid': dict(
        title='Lid under PocketQube and its chute, 30 g',
        lo=(-37, -44, 179), hi=(37, 36, 191), E=2000.0, nu=0.38, rho=1.27,
        restraints=[(M.mx(M.fcyl('x', (M.HINGE_Y, M.HINGE_Z), 0.9, (-16, 16)), f'(z-{M.HINGE_Z})'), ('Ux', 'Uy', 'Uz')),
                    (M.mx(M.fcyl('y', (0, M.PIN_Z), 1.6, (29, 43)), f'(z-{M.PIN_Z}+{n(1.1)})'), ('Uz',))],
        load=M.mn(*[M.fbox(x, (M.Y(18), M.Y(30)), ('(H-3.05*D)', '(H-2.95*D)')) for x in ((-18, -12), (12, 18))]),   # the two posts
        force=(0.0, 0.0, round(PQ_KG * G, 1))),
    'disc': dict(
        title='Chute disc, cords pulling, held by the four tie-rod washers, 30 g',
        lo=(-67, -67, -1), hi=(67, 67, 7), E=8000.0, nu=0.30, rho=0.68,
        restraints=[(M.mn(*[cylz(x, y, 3.0, 2.9, 3.1) for x, y in bolts]), ('Ux', 'Uy', 'Uz'))],
        load=M.mn(cylz(10, 0, 5, 5.9, 6.1), cylz(-10, 0, 5, 5.9, 6.1)),
        force=(0.0, 0.0, -round(ALL_KG * G, 1))),
}

exec(open(os.path.join(HERE, 'dens.py')).read())

# load from outside: the lid rests on the two ledges, the hinge and the latch
CASES['lid_top'] = dict(CASES['lid'], title='Lid loaded from outside, resting on the ledges', mesh='lid',
    restraints=CASES['lid']['restraints'] + [(M.mx(f'({n(32)}-abs(x))', M.span('y', 10, f'({M.YI1}-{n(5)})'), M.span('z', f'(H-{n(3.05)})', f'(H-{n(2.95)})')), ('Uz',))],
    load=M.fbox((-28, 28), (f'({M.YI0}+{n(6)})', f'({M.YI1}-{n(6)})'), (f'(H-{n(0.05)})', f'(H+{n(0.05)})')),
    force=(0.0, 0.0, -TOP_N))

CASES['lid_fine'] = dict(CASES['lid'], title='Lid, finer mesh check')

def sid(name):
    s = nb.add_section(name); return s['id'] if isinstance(s, dict) else s
def hid(f, sec):
    b = nb.add_block(f, section_id=sec)['id']; nb.set_block_visibility(b, False); return b
def con(s, t, i, p=''): nb.connect_block_property(s, p, t, i)
def wrap(name, b): nb.add_variable(name, b); return name

def dims():
    sec = sid('00 Dimensions')
    with nb.paused_updates():
        keys, vals = hid('core.list<text>', sec), hid('core.list<real_field>', sec)
        d = hid('core.dictionary<list<text>,list<real_field>>', sec)
        for i, (k, name, v) in enumerate(M.LEN + M.RATIO):
            var = hid('core.var<real>', sec); nb.rename_variable(var, name); nb.set_block_input(name, 'Input', v, 'mm')
            t = hid('core.var<text>', sec); nb.rename_variable(t, 'key ' + k); nb.set_block_input('key ' + k, 'Input', k)
            f = hid('core.var<real_field>', sec); nb.rename_variable(f, 'field ' + k); con(name, 'field ' + k, 'Input', 'scalar field')
            if i == 0:
                nb.set_block_input(keys, '0', k); con('field ' + k, vals, '0'); con(keys, d, 'Keys'); con(vals, d, 'Values')
            else:
                nb.append_to_list('key ' + k, d, 'Keys'); nb.append_to_list('field ' + k, d, 'Values')
        wrap('Dimensions', d)

def implicit(name, expr, lo, hi, sec):
    e = hid('evaluate_imp_expression<text,real,dictionary<text,real_field>>[5.30.0]', sec)
    nb.set_block_input(e, 'Expression', expr); nb.set_block_input(e, 'Dimensionality', 1.0, 'mm')
    con('Dimensions', e, 'Variables'); wrap(name + ' field', e)
    bb = hid('create_bounding_box<point,point>', sec)
    nb.set_block_input(bb, 'Point 1', tuple(map(float, lo)), 'mm'); nb.set_block_input(bb, 'Point 2', tuple(map(float, hi)), 'mm')
    sb = hid('set_bounding_box<real_field,bounding_box>[1.1.0]', sec)
    con(name + ' field', sb, 'Scalar Field'); con(bb, sb, 'Bounding Box')
    v = hid('core.var<implicit>', sec); con(sb, v, 'Input', 'body'); nb.rename_variable(v, name)
    return name

def build(name):
    c = CASES[name]; t = time.time(); sec = sid(f'{name}: {c["title"]}')
    N = lambda s: f'{name} {s}'
    mesh = hid('import_fe_mesh<file_path,unit_length_enum>', sec)
    p = hid('core.var<text>', sec); nb.rename_variable(p, N('mesh path')); nb.set_block_input(N('mesh path'), 'Input', os.path.join(HERE, 'fe', c.get('mesh', name) + '.bdf'))
    con(N('mesh path'), mesh, 'Path'); nb.set_block_input(mesh, 'Units', 'mm')
    wrap(N('mesh'), mesh)

    def boundary(label, expr):
        implicit(N(label + ' selector'), expr, c['lo'], c['hi'], sec)
        b = hid('fe_boundary_by_implicit<fe_mesh,fe_boundary_enum,implicit,bool,real,text>[5.52.0]', sec)
        con(N('mesh'), b, 'Mesh'); con(N(label + ' selector'), b, 'Body')
        nb.set_block_input(b, 'Entity', 0); nb.set_block_input(b, 'Tolerance', 0.05, 'mm')
        return b

    items = []
    for i, (expr, dofs) in enumerate(c['restraints']):
        r = hid('displacement_restraint<boundary,real,real,real,real,real,real,frame>', sec)
        con(boundary(f'support{i}', expr), r, 'Boundary')
        for d in ('Ux', 'Uy', 'Uz'):
            if d in dofs: nb.set_block_input(r, d, 0.0, 'mm')
            else: nb.set_block_input(r, d, 1.0, 'mm'); nb.clear_block_input(r, d)   # empty = free; a default 0 is not emptied
        items.append(wrap(N(f'restraint{i}'), r))
    f = hid('force<boundary,vector,frame>', sec)
    con(boundary('load', c['load']), f, 'Boundary'); nb.set_block_input(f, 'Vector', c['force'], 'N')
    items.append(wrap(N('force'), f))

    el = hid('isotropic_elastic_property<real_field,real_field>', sec)
    nb.set_block_input(el, "Young's Modulus", c['E'], 'MPa'); nb.set_block_input(el, "Poisson's Ratio", c['nu'])
    pl = hid('core.list<isotropic_material_property>', sec); con(el, pl, '0')
    mat = hid('isotropic_material<list<isotropic_material_property>,real_field>', sec); con(pl, mat, 'Properties')
    con(density_var(N('density'), c['rho'], sec), mat, 'Density')
    att = hid('solid_attribute<material,frame,implicit>', sec); con(mat, att, 'Material')
    dom = hid('solid_domain<fe_mesh,list<solid_attribute>>', sec); con(N('mesh'), dom, 'Mesh'); con(att, dom, 'Attributes')
    sm = hid('simulation_model<list<fe_domain>,list<connector>>', sec); con(dom, sm, 'Domains')
    sa = hid('static_analysis<fe_model,list<boundary_condition>>', sec); con(sm, sa, 'Model')
    bcs = hid('core.list<boundary_condition>', sec); con(items[0], bcs, '0'); con(bcs, sa, 'Load Case')
    for it in items[1:]: nb.append_to_list(it, sa, 'Load Case')
    wrap(N('result'), sa)
    print(name, 'graph built', round(time.time() - t, 1), 's')

def export(name, kind):
    """kind: 'von_mises_stress' or 'displacement'. Writes every node to CSV."""
    sec = sid(f'{name} {kind} export')
    path = os.path.join(HERE, 'fe', f'{name}_{kind}.csv'); os.makedirs(os.path.dirname(path), exist_ok=True)
    pm = hid(f'{kind}_point_map<analysis_result,integer>' + ('[1.1.0]' if kind == 'von_mises_stress' else ''), sec)
    con(f'{name} result', pm, 'Analysis Result')
    xp = hid('export_point_map<file_path,%s_point_map,unit_length_enum>' % ('real' if kind == 'von_mises_stress' else 'vector'), sec)
    p = hid('core.var<text>', sec); nb.rename_variable(p, f'{name} {kind} path'); nb.set_block_input(f'{name} {kind} path', 'Input', path)
    con(f'{name} {kind} path', xp, 'Path'); con(pm, xp, 'Point Map')
    nb.set_block_input(xp, 'Units', 'mm')
    wrap(f'{name} {kind} file', xp)
    print(nb.block_state(f'{name} {kind} file'), path)
