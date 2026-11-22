# Last updated 2026-11-22 17:34 by X41 (Codex)
"""Exact identification of turn1 a6 shape with the conditional a2 nonic fibre."""
import hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly
from shape_check import Evaluator
H=Path(__file__).resolve().parent
start=time.time();paths=[H/'runs'/n for n in ['shape_1_6.json','quadratic_elimination.json','candidate_presentation.json']]
shape,q,cp=[json.loads(p.read_text()) for p in paths]
convert=lambda v:fmpq_poly([fmpq(c) for c in v])
P=convert(shape['polynomial']);values={n:convert(v) for n,v in shape['variables'].items()}
values['a7v']=values['a8v']=fmpq_poly([])
E=Evaluator(P,values);checks={}
for label in ['F','G','P']:
    value=E.expression(q[label]);assert not value;checks[label]='zero in Q[a6]/P6'
U=E.expression(q['U']);V=E.expression(q['V'])
assert U.gcd(P).degree()==0
assert not (E.mul(U,values['a3v'])+V)
checks['graph']='U unit and U*a3+V=0'
lowden=E.expression(cp['low_denominator']);assert lowden.degree()==0 and lowden
for n,text in cp['low_numerators'].items():
    val=E.expression(text)/lowden[0]
    expected=convert(shape['normal'][n])
    assert val==expected,(n,str(val-expected));checks['low_'+n]='matches turn1'
for pv in cp['pivots']:
    if int(pv['variable'][1:-1])>6:continue
    num=E.expression(pv['numerator']);den=E.expression(pv['denominator'])
    assert den.degree()==0 and den
    assert num/den[0]==values[pv['variable']],pv['variable']
    checks[pv['variable']]='matches turn1'
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)',
     'sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
     'checks':checks,'scope':'Exact equality of the two nine-point constructions at(1,6); no full Sigma10 completeness asserted.'}
(H/'runs'/'nonic_shape_link.json').write_text(json.dumps(out,indent=2)+'\n')
print('ALL LINK IDENTITIES PASSED',checks,'seconds',round(time.time()-start,3))
