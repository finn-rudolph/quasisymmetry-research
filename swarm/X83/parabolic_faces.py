"""Evaluate all thirteen leading forms on the zero-residue parabolic ansatz.

This tests only the nominal face. D is allowed to vanish on the measured
residues. No formal or algebraic solution at positive transverse order is asserted.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
import sympy as sp
sys.path.insert(0,str(Path("swarm/X78").resolve()))
import logarithmic_faces as jets

ring,g,row=jets.build()
names=list(g)
h=names.index('hF')
X0=names.index('x0')
Z0=names.index('z0')
A=sp.Symbol('A')
params={k:sp.Symbol(k) for k in jets.PARAMS if k!='hF'}
for w in (F(0),F(1,2),F(1),F(3,2)):
    print('w =',w, 'x and ell have zero residue, all normalized positive jets zero')
    polys=[]
    for key in ("C3","L4_W11","W30","W31",*[f"H{n}{v}" for n in (3,4) for v in range(n+1)]):
        terms=[(int(i),tuple(map(int,e)),c) for i,p in row(key).items() for e,c in p.terms() if not e[h]]
        low=min(i-w*sum(e[16:24]) for i,e,c in terms)
        f=sp.S.Zero
        for i,e,c in terms:
            if i-w*sum(e[16:24])!=low: continue
            if any(e[:Z0]) or any(e[Z0+1:24]): continue
            f+=sp.Rational(int(c.p),int(c.q))*A**e[Z0]*sp.prod(v**e[names.index(k)] for k,v in params.items())
        f=sp.factor(f)
        if f!=0: print(key,low,f)
        polys.append(f)
    sol=dict.fromkeys(params.values(),0)
    ans=[sp.factor(f.subs(sol)) for f in polys]
    print('at all-zero profile, surviving obstructions',[(i,v) for i,v in enumerate(ans) if v])
print('complete')
