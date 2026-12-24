# Builds the CanSat model in the nTop console on an empty notebook: one body per material and assembly.
import sys, importlib, time
HERE = r'C:\path\to\this\scripts\folder'   # edit before running
sys.path.insert(0, HERE) if HERE not in sys.path else None
import model; importlib.reload(model)
nb = notebook

ASSEMBLY = {'container': 'Container', 'exit': 'Exit end', 'wrap': 'Shell', 'pq': 'PocketQube', 'chute': 'PQ parachute'}
LABEL = {'ply': 'plywood', 'wrap': 'PETG', 'petg': 'PETG printed', 'frame': 'PETG frame', 'fr4': 'FR4 green', 'pcb_blue': 'PCB blue',
         'black': 'black plastic', 'silver': 'steel and aluminium', 'brass': 'brass contacts', 'servo': 'servo case',
         'sleeve': 'cell sleeve', 'white': 'white nylon', 'red': 'red plastic', 'solar': 'solar cells', 'carbon': 'carbon tube',
         'fabric': 'ripstop', 'harness': 'wiring'}

def bodies():
    out = {}
    for p in model.PARTS.values():
        for mat, field, lo, hi in p['prims']:
            out.setdefault((p['group'], mat), []).append((field, lo, hi))
    return {f'{ASSEMBLY[g]} - {LABEL[m]}': (g, m, v) for (g, m), v in out.items()}
BODIES = bodies()

def hid(f, sec):
    b = nb.add_block(f, section_id=sec)['id']; nb.set_block_visibility(b, False); return b
def con(s, t, i, p=''): nb.connect_block_property(s, p, t, i)
def wrap(name, b): nb.add_variable(name, b); return name

def build():
    def section(name):
        s = nb.add_section(name); return s['id'] if isinstance(s, dict) else s
    s_in, s_parts = section('01 Dimensions'), section('02 Bodies by material')
    with nb.paused_updates():
        keys, vals = hid('core.list<text>', s_in), hid('core.list<real_field>', s_in)
        d = hid('core.dictionary<list<text>,list<real_field>>', s_in)
        for i, (k, name, v) in enumerate(model.LEN + model.RATIO):
            var = hid('core.var<real>', s_in); nb.rename_variable(var, name); nb.set_block_input(name, 'Input', v, 'mm')
            t = hid('core.var<text>', s_in); nb.rename_variable(t, 'key ' + k); nb.set_block_input('key ' + k, 'Input', k)
            f = hid('core.var<real_field>', s_in); nb.rename_variable(f, 'field ' + k); con(name, 'field ' + k, 'Input', 'scalar field')
            if i == 0:
                nb.set_block_input(keys, '0', k); con('field ' + k, vals, '0'); con(keys, d, 'Keys'); con(vals, d, 'Values')
            else:
                nb.append_to_list('key ' + k, d, 'Keys'); nb.append_to_list('field ' + k, d, 'Values')
        wrap('Dimensions', d)
        for name, (g, m, prims) in BODIES.items():
            e = hid('evaluate_imp_expression<text,real,dictionary<text,real_field>>[5.30.0]', s_parts)
            nb.set_block_input(e, 'Expression', model.mn(*[p[0] for p in prims])); nb.set_block_input(e, 'Dimensionality', 1.0, 'mm')
            con('Dimensions', e, 'Variables'); wrap(name + ' field', e)
            lo = tuple(float(min(p[1][i] for p in prims)) for i in range(3))
            hi = tuple(float(max(p[2][i] for p in prims)) for i in range(3))
            bb = hid('create_bounding_box<point,point>', s_parts)
            nb.set_block_input(bb, 'Point 1', lo, 'mm'); nb.set_block_input(bb, 'Point 2', hi, 'mm')
            sb = hid('set_bounding_box<real_field,bounding_box>[1.1.0]', s_parts)
            con(name + ' field', sb, 'Scalar Field'); con(bb, sb, 'Bounding Box')
            v = hid('core.var<implicit>', s_parts); con(sb, v, 'Input', 'body'); nb.rename_variable(v, name)

def paint():
    for name, (g, m, prims) in BODIES.items():
        colour, style, rho = model.MAT[m]
        nb.set_block_visibility(name, True)
        try:
            view.set_display_style(name, style); view.set_color_rgb(name, colour)
        except RuntimeError as err:
            print(name, 'NOT COLOURED:', err)

t = time.time(); build(); print('built', round(time.time() - t, 1), 's,', len(BODIES), 'bodies')
