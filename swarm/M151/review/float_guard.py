"""Referee: rerun Result D's exact scripts with a guard that raises on any Python float entering the exact
arithmetic: the series class S (constructor and coercion) and every function built by the lane's exact printer xl
(its result must be an S, a Fraction or an int).  Usage: float_guard.py [vs_c3|derive|derive_printed|converse]"""
import sys, runpy
from fractions import Fraction
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M151/checks')
import jsl_vs_c3 as JV

COUNT = {'S': 0, 'xl': 0}
_init, _co, _xl = JV.S.__init__, JV.S._co, JV.xl


def init(self, c, n=None):
    if isinstance(c, list):
        for x in c:
            if not isinstance(x, (int, Fraction)) or isinstance(x, bool):
                raise TypeError('non-exact coefficient %r (%s)' % (x, type(x)))
    elif not isinstance(c, (int, Fraction)):
        raise TypeError('non-exact scalar %r' % (c,))
    COUNT['S'] += 1
    _init(self, c, n)


def co(self, o):
    if not isinstance(o, (JV.S, int, Fraction)):
        raise TypeError('non-exact operand %r (%s)' % (o, type(o)))
    return _co(self, o)


def xl(args, expr):
    f = _xl(args, expr)
    def g(*a):
        v = f(*a)
        if not isinstance(v, (JV.S, int, Fraction)):
            raise TypeError('xl result not exact: %r (%s)' % (v, type(v)))
        COUNT['xl'] += 1
        return v
    return g


JV.S.__init__, JV.S._co, JV.xl = init, co, xl
which = sys.argv[1]
if which == 'vs_c3':
    import jsl_derive_data
    for fix in (False, True):
        JV.FIX = fix
        for inst, data in enumerate(jsl_derive_data.DATA):
            for pert in (0, Fraction(1, 10)):
                import sympy as sp
                n, r, ra = JV.run(**data, perturb=sp.Rational(pert.numerator, pert.denominator))
                print('FIX=%s inst %d perturb %s: consistent %s' % (fix, inst, pert, r == ra))
elif which in ('derive', 'derive_printed'):
    sys.argv = ['jsl_derive.py'] + (['--printed'] if which == 'derive_printed' else [])
    runpy.run_path('/home/d92/Code/mhd/swarm/M151/checks/jsl_derive.py', run_name='__main__')
elif which == 'converse':
    runpy.run_path('/home/d92/Code/mhd/swarm/M151/checks/jsl_converse.py', run_name='__main__')
print('GUARD OK: no float entered; S objects built: %d, xl calls checked: %d' % (COUNT['S'], COUNT['xl']))
