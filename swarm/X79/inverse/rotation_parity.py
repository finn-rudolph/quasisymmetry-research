"""Reflect the round rotational Jordan equations and saturate their even chart."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
from jordan import setup
from rotation_round import build
from qslib import msolve

def even_chart(n,p):
    names,raw=build(n,p);assert names==['h','g','j','v','k','s']
    nv=['J','v','K','s','t','g'];cast,gens=setup(nv,p);J,v,K,s,t,g=gens;ctx=t.context();out=[]
    for row in raw:
        terms=list(row.num.terms());parity={(i+a+b)%2 for (i,_,a,_,b,_),_ in terms};assert len(parity)==1
        coeffs={(a,v0,b,s0,(i+a+b)//2,g0):c for (i,g0,a,v0,b,s0),c in terms}
        assert len(coeffs)==len(terms)
        z=ctx.from_dict(coeffs)
        for unit in (t,g,t+4):
            while True:
                q,r=divmod(z,unit)
                if r:break
                z=q
        out.append(z)
    guard=t*g*v*(t+4)
    print('even chart variables',nv,'degrees and terms',[(int(x.total_degree()),len(x)) for x in out],flush=True)
    return nv,out,guard

def compact_chart(n,p):
    nv,old,_=even_chart(n,p);assert nv==['J','v','K','s','t','g']
    names=['K','s','a','mu','b'];cast,gens=setup(names,p);K,s,a,mu,b=gens
    J=mu*(1-a-b*cast(Q(1,2)));vn=-a-2*mu*(1-a)**2
    out=[];unused=0
    for f in old:
        vm=max(e[1] for e,_ in f.terms());tm=max(e[4] for e,_ in f.terms())
        z=cast(0)
        for (j,v,k,i,t,g),cf in f.terms():
            c=cast(int(cf) if p else Q(int(cf.p),int(cf.q)))
            z+=c*J**j*vn**v*(2*a)**(vm-v)*K**k*s**i*(4*b)**t*(1-b)**(tm-t)*(mu*b)**g
        if not z:
            unused+=1
            continue
        for u in (mu,a,b,1-b,vn):
            while True:
                q,r=divmod(z,u)
                if r:break
                z=q
        out.append(z)
    assert unused==1
    print('compact chart variables',names,'degrees and terms',[(int(x.total_degree()),len(x)) for x in out],flush=True)
    return names,out,mu*a*b*(1-b)*vn

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=9);ap.add_argument('--p',type=int,default=40009);ap.add_argument('--weight',type=int,default=4);ap.add_argument('--input');ap.add_argument('--compact',action='store_true')
    ap.add_argument('--solve',action='store_true');ap.add_argument('--exact',action='store_true');ap.add_argument('--seconds',type=int,default=10);ap.add_argument('--memory',type=float,default=1.6);ap.add_argument('--threads',type=int,default=2);a=ap.parse_args()
    nv,fs,g=(compact_chart if a.compact else even_chart)(a.n,a.p)
    scratch=Path(__file__).resolve().parents[1]/'scratch';scratch.mkdir(exist_ok=True)
    path=Path(a.input) if a.input else scratch/('rotation_%s_%d_w%d.in'%('compact' if a.compact else 'even',a.p,a.weight))
    desc=msolve.write_input(path,fs,a.p,variables=nv,guards=[g],guard_weight=a.weight)
    print('input',desc.sha256,desc.nbytes,'bytes',flush=True)
    if not a.solve:print('PASS: generated the h!=0 real chart',flush=True);return 0
    la=2 if a.exact else 44;out=path.with_suffix('.out')
    res=msolve.run_msolve(path,out,timeout=a.seconds,max_rss_gb=a.memory,threads=a.threads,linalg=la,mode='g1',verbose=2,log_path=path.with_suffix('.log'))
    print(res.summary(),flush=True)
    if not res.answer.ok:print('UNFINISHED: solver returned no complete answer.');return 3
    if res.answer.is_unit:print('UNIT in characteristic',a.p);return 0
    if not a.exact:print('UNFINISHED: an exact -l 2 rerun must precede reading a nonunit.');return 3
    print('NONUNIT. Weighted quotient dimension:',res.answer.vdim());return 0
if __name__=='__main__':raise SystemExit(main())
