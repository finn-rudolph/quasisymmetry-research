"""Kernel proof producer for the T = 0 case of X85.
Run swarm/sw run X254 lean-pressure/gen/quartic_zero.py.
"""
from quartic_fixed import inp, b, emit, row, mon, tab
from quartic_circle import define


def emit_check(name, dep, body, extra=''):
    emit('Zero'+name, 'Zero'+dep, '\n'.join(body), extra)


def checked(out, name, t, comp, *, correction=False):
    tab(out, name, t)
    options = """-- Reduce the complete longitudinal or Jacobian correction in one check.
set_option maxHeartbeats 240000000 in
set_option maxRecDepth 1000000 in
""" if correction else ""
    out.append(f'''{options}theorem {name}_check : eqvO
    ({comp}) {name} = true := by
  decide +kernel
''')


def triple(out, name, t, comp):
    for k, value in zip('NLT', t):
        tab(out, name+k, value)
    out.append(f'''def {name} : TTab := ⟨{name}N, {name}L, {name}T⟩

theorem {name}_check : eqvT ({comp}) {name} = true := by
  decide +kernel
''')


def cubic():
    I = inp(3, True)
    x = b.shapeO(3, I, 2)
    tt = b.mulO(b.B, b.cstO(3, b.const(1)), b.hcO(3, b.eulerO(3, I, x)))
    y = (x[0], x[1], b.subO(x[2], tt))
    a = b.mulR(b.B, I.k2i, b.hcO(3, b.longO(3, I, y)))
    z = (b.addO(x[0], a), x[1], y[2])
    bb = b.mulR(b.B, I.k, b.intVO(6, b.hcO(2, b.jacO(2, I, z))))
    bf = (z[0], b.subO(z[1], bb), z[2])
    out = []
    triple(out, 'zx2', x, 'shapeO 3 (zeroIns 3) 2')
    checked(out, 'zt3', tt, 'mulO B (cstO 3 [(1, 0)]) (hcO 3 (eulerO 3 (zeroIns 3) zx2))')
    emit_check('Euler', '', out)
    out = []
    checked(out, 'za3', a, 'mulR B (zeroIns 3).k2i (hcO 3 (longO 3 (zeroIns 3) ⟨zx2.N, zx2.L, subO zx2.T zt3⟩))')
    checked(out, 'zb3', bb, '''mulR B (zeroIns 3).k (intVO (Nat.factorial 3)
      (hcO (3 - 1) (jacO (3 - 1) (zeroIns 3) ⟨addO zx2.N za3, zx2.L, subO zx2.T zt3⟩)))''')
    out.append('def zbf3 : TTab := ⟨addO zx2.N za3, subO zx2.L zb3, subO zx2.T zt3⟩')
    emit_check('Before', 'Euler', out)
    x = b.advTab(3, I, 3, bf)
    out = []
    triple(out, 'zx3', x, 'advT 3 (zeroIns 3) 3 zbf3')
    emit_check('Advance', 'Before', out)
    pu, pv = b.PuO(3, I, x), b.PvO(3, I, x)
    out = []
    checked(out, 'zpu', pu, 'PuO 3 (zeroIns 3) zx3')
    emit_check('Pu', 'Advance', out)
    out = []
    checked(out, 'zpv', pv, 'PvO 3 (zeroIns 3) zx3')
    q3 = row(b.termOf(3, pu, pv, 3), (2, 0), 24, mon(0, 0, 2, 2))
    out.append(define('zq3', q3))
    out.append('''theorem zq3_check :
    finalCheck 64 64 zq3 24 (2 * 256 ^ 0 + 2 * 256 ^ 2) 2 0 (termOf 3 zpu zpv 3) = true := by
  decide +kernel

def zt4 : OTab := mulO B (cstO 4 [(1, 0)]) (hcO 4 (addO (shiftUO zpu) (shiftVO zpv)))''')
    emit_check('Pv', 'Pu', out)
    tt = b.mulO(b.B, b.cstO(4, b.const(1)), b.hcO(4, b.addO(b.shiftUO(pu), b.shiftVO(pv))))
    return x, tt


def quartic(x, tt):
    I = inp(4, True)
    y = (x[0], x[1], b.subO(x[2], tt))
    a = b.mulR(b.B, I.k2i, b.hcO(4, b.longO(4, I, y)))
    z = (b.addO(x[0], a), x[1], y[2])
    bb = b.mulR(b.B, I.k, b.intVO(24, b.hcO(3, b.jacO(3, I, z))))
    bf = (z[0], b.subO(z[1], bb), z[2])
    out = []
    checked(out, 'za4', a, 'mulR B (zeroIns 4).k2i (hcO 4 (longO 4 (zeroIns 4) ⟨zx3.N, zx3.L, subO zx3.T zt4⟩))')
    emit_check('Long', 'Pv', out)
    out = []
    checked(out, 'zb4', bb, '''mulR B (zeroIns 4).k (intVO (Nat.factorial 4)
      (hcO (4 - 1) (jacO (4 - 1) (zeroIns 4) ⟨addO zx3.N za4, zx3.L, subO zx3.T zt4⟩)))''')
    out.append('def zbf4 : TTab := ⟨addO zx3.N za4, subO zx3.L zb4, subO zx3.T zt4⟩')
    emit_check('Jac', 'Long', out)
    return I, bf


def wparts(I, x, name, stage, shape, dep, before):
    w = b.WO(4, I, x)
    for i, piece in enumerate('NLT' if before else 'NL'):
        out = []
        checked(out, name+piece, w[i], f'(WO 4 (zeroIns 4) {shape}).{piece}')
        emit_check(stage+piece, dep, out)
        dep = stage+piece
    return dep


def entries(I, x, w, shape, parts, name, i, dep):
    for k, u in enumerate('uv'):
        h = i+k
        label = f'z{u}{h}{4-h}'
        entry = b.PuO(4, I, x) if u == 'u' else b.PvO(4, I, x)
        checked(parts, label, b.coeffO(h, 4-h, entry), f'coeffO {h} {4-h} (p{u}P 4 (zeroIns 4) {w} {shape})')
        emit_check(name+u, dep, parts, 'public import QS.Lib.QuarticRigidityTerminal' if name == 'F' and not k else '')
        dep, parts = name+u, []
    return dep


def terminal(I, bf):
    dep = wparts(I, bf, 'zw', 'W', 'zbf4', 'Jac', True)
    tm = b.terminalO(4, I, bf, 4)
    x = b.advTOf(I, 4, bf, tm)
    dep = entries(I, bf, 'zw', 'zbf4', ['def zw : TTab := ⟨zwN, zwL, zwT⟩\n'], 'F', 2, dep)
    out = ['''def freeTab : OTab :=
  mulO B (cstO 12 (zeroIns 4).nk)
    (subO (mulO B (cstO 1 [(3, 0)]) zv31) (mulO B (cstO 1 [(2, 0)]) zu22))
''']
    checked(out, 'zf', b.freeO(I, 4, tm), 'freeTab')
    out.append('def zx4 : TTab := addFree zbf4 4 zf')
    emit_check('Free', dep, out)
    dep = wparts(I, x, 'zwx', 'WX', 'zx4', 'Free', False)
    dep = entries(I, x, 'zwx', 'zx4', ['def zwx : TTab := ⟨zwxN, zwxL, zwT⟩\n'], 'Q', 3, dep)
    q4 = row(b.terminalO(4, I, x, 4), (3, 0), 180, mon(2, 2, 2, 2))
    out = ['def qTab : OTab := subO (mulO B (cstO 1 [(4, 0)]) zv40) zu31\n', define('zq4', q4)]
    out.append('''theorem zq4_check :
    finalCheck 64 64 zq4 36 (4 * 256 ^ 2) 0 0 qTab = true := by
  decide +kernel

def lineReduced (p : CPoly) : Bool :=
  p.all fun t => decide (digit t.2 4 = 0 ∧ digit t.2 5 = 0 ∧ digit t.2 7 = 0 ∧
    digit t.2 8 = 0 ∧ digit t.2 9 = 0 ∧ digit t.2 10 = 0 ∧ digit t.2 11 = 0)

theorem line3 : lineReduced zq3 = true := by decide +kernel
theorem line4 : lineReduced zq4 = true := by decide +kernel

def transverse : CPoly := [(414720, 256 ^ 2 + 10 * 256 ^ 6)]

theorem line_sum : checkSum [
    ([(1, 0)], transverse),
    ([(189, 4 * 256 ^ 6)], Project.select zq3 6 4 6),
    ([(1, 0)], Project.select zq4 6 4 10)] = true := by
  decide +kernel''')
    emit_check('Q4', dep, out, 'public import QS.Lib.QuarticRigidityCheck')


if __name__ == '__main__':
    terminal(*quartic(*cubic()))
