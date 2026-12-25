# Run in the CanSat model notebook: meshes the lid and the chute disc from the model's own bodies and exports them.
import os, time
HERE = r'C:\path\to\this\scripts\folder'   # edit before running
nb = notebook
nb.open_notebook(os.path.join(HERE, '..', 'cansat-2027-starter.ntop'))
MESHES = {'lid': ('Exit end - PETG printed', 0.5, 1.3), 'disc': ('Container - plywood', 0.8, 2.5)}   # body, feature size, edge length (mm)
MESHES['lid_fine'] = ('Exit end - PETG printed', 0.4, 1.0)
if 'ONLY' in globals(): MESHES = {k: MESHES[k] for k in ONLY}
os.makedirs(os.path.join(HERE, 'fe'), exist_ok=True)
sec = nb.add_section('03 FE meshes'); sec = sec['id'] if isinstance(sec, dict) else sec
def hid(f):
    b = nb.add_block(f, section_id=sec)['id']; nb.set_block_visibility(b, False); return b
for name, (body, feature, edge) in MESHES.items():
    t = time.time()
    m = hid('ntoptoolkits.design_analysis.fe_volume_mesh_from_implicit<implicit,real,real,geometric_order_enum>')
    nb.connect_block_property(body, '', m, 'Body')
    nb.set_block_input(m, 'Feature size', feature, 'mm'); nb.set_block_input(m, 'Edge length', edge, 'mm')
    nb.set_block_input(m, 'Geometric order', 1)
    nb.add_variable(name + ' mesh', m)
    print(name, 'mesh', nb.block_state(name + ' mesh'), round(time.time() - t, 1), 's')
    x = hid('export_fe_mesh<file_path,fe_mesh,unit_length_enum,list<fe_set>>')
    p = hid('core.var<text>'); nb.rename_variable(p, name + ' mesh path')
    nb.set_block_input(name + ' mesh path', 'Input', os.path.join(HERE, 'fe', name + '.bdf'))
    nb.connect_block_property(name + ' mesh path', '', x, 'Path')
    nb.connect_block_property(name + ' mesh', '', x, 'Mesh')
    nb.set_block_input(x, 'Units', 'mm')
    nb.add_variable(name + ' mesh file', x)
    st = nb.block_state(name + ' mesh file')
    f = os.path.join(HERE, 'fe', name + '.bdf')
    print(name, 'export', st, os.path.getsize(f) if os.path.exists(f) else 'NO FILE', round(time.time() - t, 1), 's')

