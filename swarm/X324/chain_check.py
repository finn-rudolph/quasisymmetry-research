"""19π to both M279 chains, including the third pole. Exact over Q.

swarm/sw run X324 -u swarm/X324/chain_check.py
Input polynomials read directly from the Lean files. Reconstruct the pivots from
19 through degree four. Never delete a pole in a pivot or in the tested rows.
"""
from pathlib import Path
import sys
import traceback
from emit_values import decode, raw_lean, ORDER
from brief.lean_rows import (Lean, A, Ai, om, omi, b, ki, k, u, g, IX, ZERO, ONE,
                             normal, slot, K_form, names, variables)

M279DIR = Path(__file__).resolve().parents[1] / 'M330/m279/lean-pressure/QS/Data'
I, V = g['I2'], g['V']
COMMON = [('Q2',0,1,'b11'), ('C32',0,1,'c21'), ('Q2',1,0,'b02')]
EARLY = {
    1: COMMON + [('Q3',-1,0,'b20'), ('C32',1,0,'j2'), ('Q3',1,0,'c12'),
                 ('Q2',0,0,'pp'), ('C32',0,0,'I4'), ('Q3',0,0,'c30'), ('Q3',0,1,'U')],
    2: COMMON + [('C32',1,0,'j2'), ('Q3',1,0,'c12'), ('Q2',-1,0,'b20'),
                 ('Q2',0,0,'pp'), ('Q3',-1,0,'c30'), ('C32',0,0,'I4')]}
LATE = [('C43',0,0,'e13'), ('C42',0,1,'e31'), ('C43',0,1,'e04'),
        ('C42',1,0,'e22'), ('Q4',1,0,'e40'), ('Q4',0,0,'pp2')]


def subst(z, values):
    return normal(z.compose(*(values.get(name,g[name]) for name in names))) if z else ZERO


def pivot(rows, seq, values, show):
    """Update solved values by substitution. Every pivot has a Laurent unit slope."""
    for row, j, e, key in seq:
        f = subst(slot(rows[row], j, e), values)
        s = f.derivative(IX[key])
        assert key not in values and set(variables(s)) <= {'A','Ai','om','omi'} and len(s) == 1
        inv = subst(s, {'A': Ai, 'Ai': A, 'om': omi, 'omi': om}) / s.leading_coefficient()**2
        assert normal(inv*s) == ONE
        z = normal((s*g[key] - f) * inv)
        assert not z.derivative(IX[key]) and not subst(f, {key:z})
        for name, old in list(values.items()):
            if old.derivative(IX[key]):
                values[name] = subst(old, {key:z})
        values[key] = z
        if show:
            print(f'  {row}[{j},{e}] -> {key} slope {s}')
    for row, j, e, _ in seq:
        assert not subst(slot(rows[row], j, e), values)


def lower(a, show=False):
    """Pivots in the physical chart, r₃ and r₄ present."""
    p = Lean(a, c03=False)
    X = p.leading()
    rows, values = {}, {}
    shapes = {1:X}
    for m in range(2,5):
        X = shapes[m] = p.advance(m,X)
        term = p.terminal(X,m)
        assert not term.coeff(m-2,1)
        rows[f'Q{m}'] = normal((m-1)*p.n*term.coeff(m-1,0))
        for i in range(2,m):
            rows[f'C{m}{i}'] = term.coeff(m-1-i,i)
    pivot(rows, EARLY[a], values, show)
    if a == 1:
        assert values['U'] == 0 and values['j2'] == om*(1-2*A*I**2)/4-V
        # First disk-column frame vertical component, F = residue of b u³/K.
        N,L,_ = shapes[3]
        z3 = subst(ki*L.p[3] - b*ki*N.p[3], values)
        F = slot(z3, -1, 1)
        assert F and not (F - F.derivative(IX['u'])*u/3)
        F = F // u**3
        assert all(j >= 0 for j,e in K_form(z3-b*ki**2*u**3*F))
        q4 = subst(rows['Q4'], values)
        neg = {i:f for i,f in K_form(q4).items() if i[0]<0}
        assert neg == {(-2,0):normal(-12*om**2*I**2*F/5),
                       (-1,0):normal(3*om**2*(5-2*A*I**2)*F/5)}
        assert normal(slot(q4,-1) - A*slot(q4,-2)/2 - 3*om**2*F) == 0
        assert subst(F, {'I2':ZERO}) == (A-Ai)*om**2/3 + ONE/2
        assert not F.derivative(IX['V'])
    else:
        F = ZERO
    pivot(rows, LATE + ([('C43',1,0,'U')] if a == 2 else []), values, show)
    assert len(values)==16 and not values['U']
    assert all(set(variables(z)) <= set(ORDER[:6]) for z in values.values())
    return p, shapes, rows, values, F


def m279(module, name):
    return normal(decode((M279DIR / f'Projected{module}.lean').read_text(), name, ORDER[:6]))


def quotient(z,F):
    """Exact Laurent quotient in Q[A^±,ω^±,I,V], checking the product afterwards."""
    if not z:
        return ZERO
    assert F
    def clear(f):
        f = normal(f)
        a,w = f.degrees()[IX['Ai']], f.degrees()[IX['omi']]
        return normal(f*A**a*om**w), A**a*om**w, Ai**a*omi**w
    top,_,r = clear(z)
    bot,l,_ = clear(F)
    q = normal((top // bot)*l*r)
    assert normal(q*F-z)==0
    return q


def match(module, name, z, F=ZERO):
    """Read the actual integer scale from the artifact and retain the r₃ multiplier."""
    y = m279(module, name)
    # Use a primitive generator after clearing, so a unit power cannot change remainders.
    if F:
        prim = normal(F * A**F.degrees()[IX['Ai']] * om**F.degrees()[IX['omi']])
        m = A**max(h.degrees()[IX['Ai']] for h in (z,y)) * om**max(h.degrees()[IX['omi']] for h in (z,y))
        zr,yr = [normal(h*m) % prim for h in (z,y)]
    else:
        zr,yr = z,y
    assert zr and yr
    c = yr.leading_coefficient() / zr.leading_coefficient()
    assert c and c*zr == yr, (name,c)
    q = quotient(normal(c*z-y),F)
    assert normal(c*z-y-q*F)==0
    print(f'  {c} * tested = {module}.{name} + q * F; terms {len(z)} -> {len(y)}; q has {len(q)} terms')
    return c,q


def check(a,raw,record):
    print('type',a)
    _, shapes, rows, values, F = lower(a,show=True)
    record += ['', f'Type {a}. Lower values after all sixteen solves, retaining all poles.']
    record.extend(f'{name} = {z}' for name,z in values.items())
    def compare(module,name,z,f=ZERO):
        scale,multiplier = match(module,name,z,f)
        record.append(f'{scale} * tested - {module}.{name} = F * ({multiplier})')
    def at(row,j):
        return subst(slot(rows[row],j), values)
    if a == 1:
        N,L,_ = shapes[4]
        z4 = subst(ki*L.p[4] - b*ki*N.p[4], values)
        J = subst(slot(z4,-1,1), {'u':ONE,'v':ZERO})
        D,H,L = at('C42',0), subst(raw['H'],values), subst(raw['L'],values)
        record += ['',f'F = {F}',f'J = {J}',f'D = {D}',
                   'Tested expressions in order are F, D, J, H, L.']
        compare('FullConvert','rawF',F)
        compare('FullConvert','rawD',D,F)
        compare('FullConvert','rawJ',J,F)
        compare('FullPole','Hreg',H,F)
        compare('FullPole','L83',L,F)
        quotient(normal(H + 8*om**2*I**2*J/3),F)
        # Lreg would discard the independent fourth pole test.
        lreg = m279('FullEval','Lreg')
        assert normal(m279('FullPole','L83')*480 + m279('FullPole','qJ')*m279('FullConvert','rawJ')-lreg)==0
        assert normal(m279('FullPole','Hreg')+2*om**2*I**2*m279('FullConvert','rawJ'))==0
        print('  FullPole.H_rel and L_rel match with r4 retained, arbitrary V.')
    else:
        q,c = at('Q4',-1),at('C42',0)
        assert q.derivative(IX['V']) == -8*om/5
        assert c.derivative(IX['V']) == -16*A/15
        assert not values['j2'].derivative(IX['V'])
        record += ['', f'q = {q}', f'c = {c}', 'Here F = 0. Tested expressions in order are Q, M, P, B.']
        compare('HalfConvert','rawQ',at('Q3',0))
        compare('HalfConvert','rawM',normal(3*om*c-2*A*q))
        compare('HalfConvert','rawP',normal(values['j2']*subst(q,{'V':ZERO})))
        B = subst(raw['B'],values)
        compare('HalfEval','Breg',B)
        assert B == -2*om**3*(A*((I-A*om)**2+13*om**2)-10*(I-A*om)*om-2)/3
        print('  Half speed q and c slopes in V:',q.derivative(IX['V']),c.derivative(IX['V']))


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    raw = raw_lean()
    record = ['# Generated by chain_check.py. Symbols as in NL1a §4.',
              '# A*Ai = om*omi = 1. I2, V independent. Every multiplier checked by multiplication.']
    for a in (1,2):
        check(a,raw,record)
    Path(__file__).with_name('chain_values.txt').write_text('\n'.join(record)+'\n')
    print('PASS. Unstripped 19 to M279 in both speeds over Q, without specializing V or dividing by I.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
