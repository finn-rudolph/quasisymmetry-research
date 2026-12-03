"""Initial raw equations at t=0, bounded center, fast tangential derivative tD."""
from pathlib import Path
import sys
from flint import fmpq as Q, fmpq_mpoly_ctx
from functools import lru_cache
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'X75'))
from alt1_faces import raw,PARAMS

ROWS=("C3","L4_W11","H30","H31","H32","H33","W30","W31","H40","H41","H42","H43","H44")
@lru_cache(None)
def face(name):
    terms=raw(name)
    wt=lambda m:m[0]+2*sum(int(v.lstrip('Qb'))*e for v,e in m[3] if v.startswith("Q"))
    degree=max(map(wt,terms));out=[]
    for key,val in terms.items():
        if wt(key)==degree:
            out.append((key,val))
    return degree,out

def main():
    names=("c","d","c1","d1","c2","d2","c3","d3","c4","d4","c5","d5","c6","d6","x","b",*sorted(PARAMS))
    C=fmpq_mpoly_ctx.get(names);g=dict(zip(names,C.gens()))
    env=dict(g)
    for j in range(7):
        for pre,var in (("Q","c"),("Qb","d")):
            env[pre+str(j)]=g[var+(str(j) if j else "")]
    for name in ROWS:
        deg,terms=face(name)
        total=C.constant(0)
        for (_,xp,bp,mon),v in terms:
            f=g['x']**xp*g['b']**bp*Q(v.numerator,v.denominator)
            for k,e in mon:
                if k=='I':f*=(-1)**(e//2)
                else:f*=env[k]**e
            total+=f
        print(name,deg,total,flush=True)
if __name__=='__main__':main()
