"""Test the simultaneous cubic-recovery boundary on the fixed product section."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from time import monotonic
from flint import nmod_mpoly_ctx
from qslib import msolve
from line_ideal import make

HERE=Path(__file__).resolve().parent
P=65537
LOWER=(21788,6888,19272,13681,21986,33157,57281)
ANCHOR=(7633,44486,52806)
NAMES=('a','u','v','e')


def solve(tag,polys):
    path=HERE/'scratch'/f'torus_corner_{tag}_{P}.in'
    msolve.write_input(path,[f for f in polys if f],P,variables=NAMES)
    print(tag,'input SHA-256',sha256(path.read_bytes()).hexdigest(),flush=True)
    r=msolve.run_msolve(path,path.with_suffix('.out'),timeout=25,threads=1,mode='g1',
                        linalg=2,verbose=2,max_rss_gb=2,log_path=path.with_suffix('.log'))
    print(r.summary(),flush=True)
    if not r.answer.ok:raise SystemExit(3)
    if r.answer.is_unit: print(tag,'dimension -1',flush=True);return True
    mons=r.answer.leading_monomials()
    supports=[{i for i,v in enumerate(next(iter(msolve.parse_polynomial(mon,NAMES)))) if v} for mon in mons]
    height=next(k for k in range(5) if any(all(set(x)&s for s in supports) for x in combinations(range(4),k)))
    print(tag,'dimension',4-height,'initial generators',len(mons),flush=True)
    return False


def main():
    start=monotonic(); t,c0,d0=ANCHOR; h=LOWER[0]; S=c0*d0%P
    src=HERE/'scratch'/'torus_product_65537_six0_guard0.in'
    assert sha256(src.read_bytes()).hexdigest()=='9fd23330ad5f791ba0305c8ee5de5edcf809465b7b947f8368663c953c9fc399'
    text=src.read_text().splitlines()
    names=text[0].split(',')
    assert names==['a','c','d','u','v','e'] and int(text[1])==P
    R=nmod_mpoly_ctx.get(NAMES,P); a,u,v,e=R.gens()
    C=(h-a*a)*pow(2*t,-1,P)
    D=((a+t)**2-h)*pow(2*t,-1,P)
    rel=C*D-S
    rel*=pow(int(rel.leading_coefficient()),-1,P)
    assert not (h-a*a-2*t*C) and not (h-(a+t)**2+2*t*D)
    assert len(C.gcd(rel))==len(D.gcd(rel))==1
    print('t,cd,p',t,S,P,'c(a)',C,'d(a)',D,'product relation',rel,flush=True)
    big=nmod_mpoly_ctx.get(tuple(names),P); rows=[]
    for k,line in zip(('cd','X','U','V','L','Psi','Nu','Nv'),text[2:],strict=True):
        f=big.from_dict(msolve.parse_polynomial(line.rstrip(','),names))
        g=f.compose(a,C,D,u,v,e,ctx=R)%rel
        print('restricted',k,'terms',len(g),'degree',g.total_degree() if g else None,flush=True)
        if k=='cd':assert not g
        else:rows.append(g)
    if solve('seven',[rel,*rows]):
        print('The eight-row double boundary is empty by inclusion.',flush=True)
        return
    _,out,_,_=make(P,'product',79231,True,True,LOWER,ANCHOR,need_h5=True)
    ff=out['Dh5'].compose(a,u,v,e,C,ctx=R)%rel
    print('restricted Dh5 terms',len(ff),'degree',ff.total_degree() if ff else None,flush=True)
    solve('eight',[rel,*rows,ff])
    print('seconds',round(monotonic()-start,2),flush=True)


if __name__=='__main__':main()
