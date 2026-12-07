"""M151 (group 4): parse JSL20b's printed second-order QS equations (arXiv:2003.06388 LaTeX source, eqs. sandra1,
qseqs2fin with M_3 and M_4 = bar M_4/(8 F_0 etabar^4 kappa^8), appendix bb1-bb4) into sympy.
The LaTeX source is read from scratch/M151/jsl_src/main.tex (not in git)."""
import re
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication, convert_xor

SRC = '/home/d92/Code/mhd/scratch/M151/jsl_src/main.tex'
k, kp, kpp, kppp, sg, sp_, spp, ta, tp, tpp, eb, B0, F0 = sp.symbols('k kp kpp kppp sg sp spp ta tp tpp eb B0 F0')
NAMES = dict(k=k, kp=kp, kpp=kpp, kppp=kppp, sg=sg, sp=sp_, spp=spp, ta=ta, tp=tp, tpp=tpp, eb=eb, B0=B0, F0=F0, pi=sp.pi,
             psi31c=sp.Symbol('psi31c'), psi31s=sp.Symbol('psi31s'), psi33c=sp.Symbol('psi33c'), psi33s=sp.Symbol('psi33s'),
             phi33c=sp.Symbol('phi33c'), phi33s=sp.Symbol('phi33s'))


def frac(s):
    while '\\frac' in s:
        i = s.index('\\frac')
        j = i + 5
        args = []
        for _ in range(2):
            while s[j] == ' ':
                j += 1
            assert s[j] == '{', s[i:i + 40]
            d, j0 = 0, j
            while True:
                if s[j] == '{':
                    d += 1
                elif s[j] == '}':
                    d -= 1
                    if d == 0:
                        break
                j += 1
            args.append(s[j0 + 1:j])
            j += 1
        s = s[:i] + '((' + args[0] + ')/(' + args[1] + '))' + s[j:]
    return s


def conv(s):
    s = s.replace('\\left', '').replace('\\right', '').replace('\\nonumber', '')
    s = re.sub(r"(\\kappa|\\sigma|\\tau)\s+'", r"\1'", s)
    s = s.replace('[', '(').replace(']', ')')
    s = s.replace('{\\overline \\eta}', ' eb ').replace('\\overline \\eta', ' eb ')
    s = s.replace('\\pi', ' pi ').replace('B_0', ' B0 ').replace('F_0', ' F0 ')
    for name, base in (('\\kappa', 'k'), ('\\sigma', 'sg'), ('\\tau', 'ta')):
        p1, p2, p3 = {'k': ('kp', 'kpp', 'kppp'), 'sg': ('sp', 'spp', 'sppp'), 'ta': ('tp', 'tpp', 'tppp')}[base]
        s = s.replace(name + "^{'2}", ' (' + p1 + ')^2 ').replace(name + "^{'3}", ' (' + p1 + ')^3 ')
        s = s.replace(name + "'''", ' ' + p3 + ' ').replace(name + "''", ' ' + p2 + ' ').replace(name + "'", ' ' + p1 + ' ')
        s = s.replace(name, ' ' + base + ' ')
    for a in ('31', '33'):
        for b in ('c', 's'):
            for f in ('psi', 'phi'):
                s = s.replace('\\%s_{%s}^{%s}' % (f, a, b), ' %s%s%s ' % (f, a, b)).replace('\\%s_{%s}^%s' % (f, a, b), ' %s%s%s ' % (f, a, b))
    s = frac(s)
    s = s.replace('{', '(').replace('}', ')')
    s = re.sub(r'\^\s*(\d+)', r'**\1', s).replace('^', '**')
    assert '\\' not in s, s[s.index('\\'):s.index('\\') + 30]
    return parse_expr(s, local_dict=NAMES, transformations=standard_transformations + (implicit_multiplication, convert_xor))


def load():
    t = open(SRC).read()

    def grab(label):
        i = t.index('\\label{eq:%s}' % label)
        j = t.rfind('\\begin{dmath}', 0, i)
        return t[j + len('\\begin{dmath}'):i].strip().rstrip(',').rstrip('.')
    out = {}
    for L in ('sandra1', 'sandra2', 'sandra3'):
        lhs, rhs = grab(L).split('=', 1)
        out[L] = (conv(lhs), conv(rhs))
    M4bar = []
    for L in ('bb1', 'bb2', 'bb3', 'bb4'):
        e = grab(L)
        e = e.split('=', 1)[1]
        M4bar.append(conv(e))
    m3 = t[t.index('M_3=\\left('):t.index('and $M_4$ given')]
    m3 = m3[m3.index('{cccc}') + 6:m3.index('\\end{array}')]
    rows = [r for r in m3.split('\\\\') if r.strip()]
    M3 = sp.Matrix([[conv(c) for c in r.split('&')] for r in rows])
    M4 = sp.Matrix([m / (8 * F0 * eb**4 * k**8) for m in M4bar])
    return out, M3, M4


if __name__ == '__main__':
    out, M3, M4 = load()
    print('M3 =', M3)
    for L, (l, r) in out.items():
        print(L, 'LHS =', l, '; RHS terms =', len(sp.Add.make_args(sp.expand(r))))
    print('M4bar term counts:', [len(sp.Add.make_args(sp.expand(m * 8 * F0 * eb**4 * k**8))) for m in M4])
