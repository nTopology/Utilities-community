# Density variable: nTop's console has no density unit string, so build it as mass / volume.
def density_var(name, g_per_cm3, sec):
    def h(f):
        b = notebook.add_block(f, section_id=sec)['id']; notebook.set_block_visibility(b, False); return b
    a = h('multiply<real,real>'); notebook.set_block_input(a, 'Operand A', 10.0, 'mm'); notebook.set_block_input(a, 'Operand B', 10.0, 'mm')
    v = h('multiply<real,real>'); notebook.connect_block_property(a, '', v, 'Operand A'); notebook.set_block_input(v, 'Operand B', 10.0, 'mm')
    d = h('divide<real,real>'); notebook.set_block_input(d, 'Operand A', g_per_cm3, 'g'); notebook.connect_block_property(v, '', d, 'Operand B')
    notebook.add_variable(name, d)
    f = h('core.var<real_field>'); notebook.rename_variable(f, name + ' field'); notebook.connect_block_property(name, 'scalar field', name + ' field', 'Input')
    return name + ' field'
