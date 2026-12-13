from double import *
def test(case=0,source=None):
    a,F=load(0) if source is None else source
    w=oncurve(a,F,YS[case])
    i,t,n,h=sy.symbols("i t n h")
    b02,b20,c30,I4,c12,j2=sy.symbols("b02 b20 c30 I4 c12 j2")
    env=dict(nu=n,ni=1/n,I2=n*i,T10=n*t)
    p={(x,z):coeff(a,g,env) for (x,y,z),g in w.items() if not y}
    def num(y):
        y=sy.factor(y)
        f=sy.factor(y.as_numer_denom()[0])
        while f and f.subs(n,0)==0:f=sy.cancel(f/n)
        return sy.factor(f)
    def solve(tag,j):
        u=sy.factor(p[tag])
        r=sy.factor(j-u/u.diff(j))
        assert j not in r.free_symbols
        base=sy.factor(u.diff(j))
        assert base!=0 and base.free_symbols<={n} and len(sy.Add.make_args(sy.expand(base)))==1
        print("solve",tag,j,"pivot",u.diff(j),flush=True)
        for k in p:
            p[k]=sy.expand(p[k].subs(j,r))
    solve(("Q",2),b02)
    solve(("Q",0),b20)
    solve(("M",4),c30)
    solve(("C",4),c12)
    solve(("C",0),I4)
    print("next",[(tag,sy.factor(val.diff(j2))) for tag,val in p.items() if val.has(j2)],flush=True)
    if p["M",2].diff(j2)!=0:solve(("M",2),j2)
    u=num(p["Q",-2])
    v=sy.solve(u.subs(n*n,h),h)[0]
    p0=sy.Poly(u.subs(n*n,h),h)
    assert p0.degree()==1 and p0.TC().is_number and p0.TC()!=0
    print("n2",v,flush=True)
    pols=[]
    for key,u in sorted(p.items()):
        if not u:continue
        q=sy.factor(num(u).subs(n*n,v))
        y=q.as_numer_denom()[0]
        if not y:continue
        print(key,len(str(y)),y if len(str(y))<490 else str(y)[:230]+"...",flush=True)
        if y.free_symbols<={i,t}:pols.append(y)
    assert len(pols)==3
    if len(pols)>1:
        G=[sy.factor(sy.resultant(pols[0],b,i)) for b in pols[1:]]
        print("gcd t",sy.factor(sy.gcd_list(G)),flush=True)
        assert sy.gcd_list(G).is_number and sy.gcd_list(G)!=0
if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
