"""Check all polarized level-six leading equations at the fast tangential scale tD.

Collect powers and polarization *before* selecting the highest total weight.
Regenerate the large raw rows with brief/export_L6.py.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import comb
from pathlib import Path
import json
from critical_speed import face
from alt1_faces import polar

@lru_cache(None)
def six(layers=1):
    source=Path(__file__).resolve().parent/'scratch/res_L6.json'
    data=source.read_bytes()
    assert sha256(data).hexdigest()=='c691f0f38bc46a244079fc8483cea46d8eb4d46d28d18ae3a6bc8f06d8993cdc'
    raw=json.loads(data)
    result={}
    for typ,n,indices in (('H',5,range(6)),('W',4,range(1,4))):
        stored=[]
        for j in indices:
            table=defaultdict(Fraction)
            for num,den,mono in raw[f'L6_{typ}{j}{n-j}']:
                factors=dict(mono)
                a,b=factors.pop('g0',0),factors.pop('gb0',0)
                base=sum(factors.pop(key,0)*s for key,s in (('K0',1),('Kb0',1),('u0',-1),('ub0',-1)))+a+b
                jets=2*sum(int(k.lstrip('Qb'))*e for k,e in factors.items() if k.startswith('Q'))
                rest=tuple(sorted(factors.items()))
                for i in range(a+b+1):
                    cc=sum(comb(a,l)*comb(b,i-l)*(-1)**(i-l) for l in range(max(0,i-b),min(i,a)+1))
                    if cc:
                        wt=base-2*i+jets
                        table[(wt,base-2*i,a+b-i,i,rest)]+=Fraction(num*cc,den)
            stored.append((j,{k:v for k,v in table.items() if v}))
        for p in (range(6) if typ=='H' else range(3)):
            co={j:polar(n,j,p) for j in indices}
            # Work down by weight until the first nonzero layer after polarization.
            degrees=sorted({key[0] for j,t in stored for key in t},reverse=True)
            for wt in degrees:
                layer=defaultdict(Fraction)
                for j,t in stored:
                    if co[j]:
                        for key,v in t.items():
                            if key[0]==wt:layer[key[1:]]+=co[j]*v
                layer=[(k,v) for k,v in layer.items() if v]
                if layer:break
            if layers>1:
                expanded=dict(layer)
                for j,t in stored:
                    for key,v in t.items():
                        if wt>key[0]>=wt-2*(layers-1):
                            kk=key[1:]
                            expanded[kk]=expanded.get(kk,0)+co[j]*v
                layer=[(k,v) for k,v in expanded.items() if v]
            result[typ+str(n)+str(p)]=(wt,layer)
            print(typ+str(n)+str(p),'weight',wt,'terms',len(layer),flush=True)
    return result

if __name__=='__main__':
    for name,(wt,terms) in six(2).items():
        print(name,'parameters',sorted({n for (_,x,b,mon),c in terms for n,e in mon if n!='I' and not n.startswith('Q')}),flush=True)
