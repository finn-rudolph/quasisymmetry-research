# Last updated 2026-11-22 16:28 by X41 (Codex), moving-family assistant
"""Tiny rational interpolation of a candidate low-normal formula; not a proof."""
import hashlib,json,subprocess
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mat
HERE=Path(__file__).resolve().parent
path=HERE/'runs'/'moving_family.json';data=json.loads(path.read_text())
mon=[(i,d-i) for d in (0,2,4) for i in range(d+1)]
rows=[]
for s in data['results']:
    h,g=Fraction(s['h']),Fraction(s['g']);c=Fraction(s['vr3_constant'])
    rows.append([h**i*g**j for i,j in mon]+[12*g*c])
A=fmpq_mat([[fmpq(str(x)) for x in r] for r in rows[:12]])
R,rank=A.rref();piv=[]
for i in range(rank):piv.append(next(j for j in range(len(mon)+1) if R[i,j]))
assert piv==list(range(len(mon))),(rank,piv)
co=[Fraction(str(R[i,len(mon)])) for i in range(len(mon))]
for r in rows:assert sum(x*y for x,y in zip(r[:-1],co))==r[-1]
print('monomials',mon,'coefficients',[str(x) for x in co])
print('fit12 + independent holdout4: exact match')
terms=[f'({c})*h^{i}*g^{j}' for (i,j),c in zip(mon,co) if c]
print('C_nr3 = ('+' + '.join(terms)+')/(12*g)')
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
     'monomials':mon,'coefficients':[str(c) for c in co],'fit_rows':12,'holdout_rows':4,
     'formula':'v_nr3=2*(g-4*h)*a2/g + N(h,g)/(12*g)',
     'evidence':'Candidate inferred from16 rational slice GBs, not generic proof.'}
(HERE/'runs'/'moving_fit.json').write_text(json.dumps(out,indent=2)+'\n')
