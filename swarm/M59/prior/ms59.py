"""msolve input: subset of the (i) export at a point (h0, s0) mod P (or h, s symbolic), with guard gM (and h, s)
usage: ms59.py EXPORT P h0 s0 SEL OUT   (h0/s0 = 'sym' keeps the parameter as a variable, guarded)"""
import sys, json
sys.path.insert(0, '/home/d92/Code/mhd')
from fractions import Fraction
from qslib.msolve import write_input
E = json.load(open(sys.argv[1])); P = int(sys.argv[2]); hv, sv = sys.argv[3], sys.argv[4]; sel = sys.argv[5]; out = sys.argv[6]
names = E['names']; act = E['active']
unk = [n for n in act if n not in ('h', 's')]
ih, is_ = names.index('h'), names.index('s')
pars = [n for n, v in (('h', hv), ('s', sv)) if v == 'sym']
vars_ = unk + pars
def conv(d):
    t = {}
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        q = Fraction(c)
        if hv != 'sym': q *= Fraction(hv) ** e[ih]
        if sv != 'sym': q *= Fraction(sv) ** e[is_]
        key = tuple(e[names.index(n)] for n in vars_)
        t[key] = t.get(key, 0) + q
    return {k: v for k, v in t.items() if v}
idx = list(range(len(E['equations']))) if sel == 'all' else [int(x) for x in sel.split(',')]
polys = [conv(E['equations'][i]) for i in idx]
guards = [conv(E['gM'])] + [{tuple(1 if n == p else 0 for n in vars_): 1} for p in pars]
w = write_input(out, polys, P, vars_, guards=guards)
print(out, w)
