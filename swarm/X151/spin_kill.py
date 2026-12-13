from spin_quad import *
from itertools import combinations
def guard(j,z):
    div=[m,v,v-1]
    if j==0:div+=[4*v-1,2*v-1]
    z=s.Poly(z,m,v,W,d,domain=s.QQ)
    if not z:return s.S.Zero
    for e in div:
        while s.rem(z,s.Poly(e,m,v,W,d,domain=s.QQ))==0:z=s.quo(z,s.Poly(e,m,v,W,d,domain=s.QQ))
    return z.primitive()[1].as_expr()
def kg(j,rs=None):
    if rs is None:rs=test(j,False)
    fs=[guard(j,z) for z in rs]
    z,h=(m,W) if j<2 else (d,m)
    out=[]
    print('kill',z,flush=True)
    for u in fs[1:]:
        p=guard(j,s.resultant(fs[0],u,z))
        if p:
            out.append(p)
            print("degree",s.degree(p,h),s.degree(p,v),"size",len(str(p)),flush=True)
    print("common",s.factor(s.gcd_list(out)),flush=True)
    print("kill",h,flush=True)
    r=S=None
    for i,k in combinations(range(len(out)),2):
        q=guard(j,s.resultant(out[i],out[k],h))
        if not q:continue
        r=q if r is None else s.gcd(r,q)
        print("gcd",i,k,s.degree(r,v),s.factor(r) if s.degree(r,v)<15 else "",flush=True)
        if not r.free_symbols:break
    return r
if __name__=='__main__':
    import sys
    for j in sys.argv[1:] or [0,1,2,3]:kg(int(j))
