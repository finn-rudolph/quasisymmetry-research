"""Referee's own check of the leading classification (critical_faces.md lines 5-25): the residue (t=0) layers of the
eleven polarized rows through level five, with their first two residue derivatives, have exactly the four listed
minimal primes over Q(c,d).  Rows and the residue derivation come from own_rows.py (raw C3.txt / res_L45.json only).

Residue derivation: c'=U, d'=V, U'=Z, V'=(d2 solved from C3)|_{t=0}, Z'=(c3 solved from the trace)|_{t=0}, x'=0.
"""
import time
import sympy as sp
from qslib import singular
import own_sing
from own_common import engine, to_sym, c, d, x, U, V, Z, b, P

T0 = time.time()
E = engine()
names = ['H30', 'H31', 'H32', 'H33', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
p0 = {}
for nm in names:
    f, top, ip = E.free_row(nm)
    p0[nm] = sp.expand(to_sym(E, E.layers(f)[0]))
Vp = sp.expand(to_sym(E, E.layers(E.ffield['d1'])[0]))
Zp = sp.expand(to_sym(E, E.layers(E.ffield['c2'])[0]))
print('residue V\' =', sp.factor(Vp), flush=True)
print('residue Z\' =', sp.factor(Zp), flush=True)
allv = set().union(*[e.free_symbols for e in list(p0.values()) + [Vp, Zp]])
print('symbols in residue layers and field:', sorted(map(str, allv)), flush=True)


def D0(f):
    return sp.expand(sp.diff(f, c) * U + sp.diff(f, d) * V + sp.diff(f, U) * Z + sp.diff(f, V) * Vp + sp.diff(f, Z) * Zp)


gens = []
for nm in names:
    f = p0[nm]
    if f == 0:
        print(nm, 'zero residue layer', flush=True)
        continue
    f1 = D0(f); f2 = D0(f1)
    gens += [f, f1, f2]
extra = sorted(allv - {c, d, U, V, Z}, key=str)
vars_ = [U, V, Z] + extra
print('ring variables', vars_, 'generators', len(gens), flush=True)
cd = (c, d)
S = lambda e: own_sing.sing(sp.together(e), vars_, par=cd)
body = 'LIB "primdec.lib"; ring R=(0,c,d),(' + ','.join(map(str, vars_)) + '),dp; short=0;\n'
body += 'ideal I=' + ','.join(S(g) for g in gens) + ';\n'
prim = {'A1 V=0,8dZ=U': ['V', '8*d*Z-U'],
        'A2 U=Z=0': ['U', 'Z'],
        'A3 Z=0,16UV=U+V': ['Z', '16*U*V-U-V'],
        'A4 F=0,8dZ=U(1-8V)': ['8*(d*U+c*V)-c-d', '8*d*Z-U*(1-8*V)']}
for n, (k, g) in enumerate(prim.items()):
    body += f'ideal A{n}=std(ideal({",".join(g)})); ' + singular.emit(f'contains{n}', f'size(reduce(I,A{n}))') + '\n'
body += 'list L=minAssGTZ(I); int i,j; ' + singular.emit('nprimes', 'size(L)') + '\n'
body += 'for(i=1;i<=size(L);i++){ideal Q=std(L[i]); for(j=0;j<=3;j++){' \
        'if(j==0){ideal Aj=A0;} if(j==1){ideal Aj=A1;} if(j==2){ideal Aj=A2;} if(j==3){ideal Aj=A3;}' \
        'if(size(reduce(Q,Aj))==0 && size(reduce(Aj,Q))==0){print("PRIME "+string(i)+" equals A"+string(j));}' \
        'kill Aj;} print("PRIME "+string(i)+" dim "+string(dim(Q))+" : "+string(L[i])); kill Q;}\n'
out = singular.run(body, timeout=500, max_rss_gb=1.5)
print(out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:10], out.reason)
    raise SystemExit(3)
print(out.values, flush=True)
for ln in out.output.splitlines():
    if ln.startswith('PRIME'):
        print(ln[:400], flush=True)
print('time', round(time.time() - T0, 1), 's')
