"""Independent-clock endpoint after reducing the two extra rows by two weights."""
import sys
import traceback
from weight import build,lower
from boundeval import *

def test():
    tab=lower(build())
    for key in "AB":
        cap[key]=4
        norm[key]=1
    ps=sparse(tab,3)
    print("scaled",flush=True)
    mq=(12*U*V[0]+15*V[0]-9*V[1])
    mc=-8*(U+1)
    mult={1:[2*n**5*mq/5,2*n**5*mc/5],2:[-12*n**5/5,s.S.Zero]}
    for k in "AB":
        for p in (1,2):
            a0=s.Symbol("osc_"+osc[2*p-2])
            b0=s.Symbol("osc_"+osc[2*p-1])
            leading=s.I*n**p*(ps[k,p].diff(a0)+s.I*ps[k,p].diff(b0))
            if k=="B":
                leading-=sum(co*ps[e,0] for co,e in zip(mult[p],"QC"))
            r=s.factor(leading.subs(X,1))
            print(k,p,"adjusted leading at X=1",str(r)[:500],flush=True)
            assert not r
        for r,t in [(s.S.One,T),(q(1,2),s.S.Zero),(q(2,3),s.I),(q(7,16),s.sqrt(2)/8)]:
            f=s.factor(ps[k,0].xreplace(vals(r,t)))
            print(k,r,"leading",str(f)[:400],flush=True)
            assert not f
    r=s.S.One
    K=direct_columns(ps,r,T,1).jacobian((x,a,v))
    kt=K[:,0]
    un=term(ps,r,T,1)+2*T/n*kt
    # In the oscillator correction this derivative holds U_i,V_i fixed.
    # Their changes occur already in the free-jet identity at X=1.
    partial=term(ps,r,T,1)+2*T/n*term(ps,r,T,0,0,1,True)
    K=K[:,1:]
    print("homogeneous QC minor",s.factor(K[:2,:].det()))
    for p in (0,1,2):
        src=term(ps,r,T,p+1,p)+2*T/n*term(ps,r,T,p,p,1,True) if p else un
        if p:
            b,c=[co.xreplace(vals(r,T)) for co in mult[p]]
            src[5]=s.expand(src[5]-b*partial[0]-c*partial[1])
        R=K.row_join(src).applyfunc(s.expand)
        print("pair",p,flush=True)
        for i,k in enumerate("MNAB",2):
            det=s.factor(R[[0,1,i],:].det())
            print("QC"+k,str(det),flush=True)
            if p==1:
                assert all(not s.expand(det.subs(T,t)) for t in (s.I,-s.I,s.sqrt(2)/2,-s.sqrt(2)/2))
            print("   real profiles, g=-1 and 1/2",*[s.factor(det.subs({B:0,F:0,T:t})) for t in (s.I,s.sqrt(2)/2)])
    print("END.")

if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Lower weight check unfinished.")
        raise SystemExit(3)
