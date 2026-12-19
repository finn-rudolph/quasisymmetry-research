"""Negative control for 28. Does adding both remaining P5 rows help at the first positive order?"""
from swarm.X165.modes import *
import traceback

def test():
    tab=reduced(raw(),width=6)
    for k in ('A','B'):
        L={}
        for m,c in terms(tab[k]):
            e,_,y=degree(m)
            active=''.join(a0 for a0 in osc if a0 in m)
            L[active]=max(L.get(active,-100),e+y)
        print(k,len(tab[k]),"maximum growth by active variables",L)
        assert L['']==6 and all(not key or val<=4 for key,val in L.items())
        cap[k]=6
        norm[k]=1
    ps=get(tab,3)
    for key in ('A','B'):
        for r,t in [(s.S.One,T),(q(1,2),s.S.Zero),(q(2,3),s.I),(q(7,16),s.sqrt(2)/8)]:
            assert not s.expand(ps[key,0].xreplace(vals(r,t)))
    print("both leading constants vanish at all four speeds")
    r=s.S.One
    K=columns(ps,r,T,1,0).jacobian((a,v))
    for p in (1,2):
        src=term(ps,r,T,p+1,p)+2*T/n*term(ps,r,T,p,p,1,True)
        M=K.row_join(src).applyfunc(s.expand)
        print("pair",p)
        for i,k in enumerate("MNAB",2):
            det=s.factor(M[[0,1,i],:].det())
            print("QC"+k,det,flush=True)
            if k in "AB":
                assert not det
        if p==1:
            for t in (s.I,s.sqrt(2)/2):
                U=M.subs(T,t)
                # The leading homogeneous QC columns have rank two at these points.
                assert U[:2,:2].det()!=0
                assert all(not s.expand(U[[0,1,i],:].det()) for i in range(2,6))
    print("PASS")
if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

