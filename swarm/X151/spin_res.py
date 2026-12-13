from spin_ind import *
def residual(lin):
    mat=sy.linear_eq_to_matrix([lin[h].subs({X:0,n:1,t:1,r:-1}) for h in ('Q','C','M','C43')],[P,Z])[0]
    ds=[fac(mat[[0,j],:].det()/(R-3)) for j in [1,2,3]]
    for var in (R,g):
        print("res gcd",var,fac(sy.gcd(sy.resultant(ds[0],ds[1],var),sy.resultant(ds[0],ds[2],var))),flush=True)
    for h in [1,sy.Rational(3,2),sy.Rational(3,5),2,3,4]:
        e=mat.subs(R,h)
        minors=[fac(e[[a,b],:].det()) for a,b in combinations(range(4),2)]
        print('R',h,'Q minors gcd',fac(sy.gcd_list(minors[:3])),'all gcd',fac(sy.gcd_list(minors)),flush=True)
        for m in sy.solve(sy.gcd_list(minors[:3]),g):
            print(' g',m,fac(minors[3].subs(g,m)),fac(minors[4].subs(g,m)),flush=True)
def main(src=None):
    names=('Q','C','M','C43')
    rng,F=load(2) if src is None else src
    lin,inh=base((rng,F),names,True)
    residual(lin)
    c30,c21,c03,c12,j2,I2,b20=sy.symbols('c30 c21 c03 c12 j2 I2 b20')
    H,U,W=sy.symbols("H U W")
    env=spin_env(rng)
    m0=simplify(coeff(rng,group(rng,F["M"],**weight())[2],env))
    mfix=fac(c30-m0/m0.diff(c30))
    print('mfix',top_piv(0,mfix),flush=True)
    div=dict(Q=n,C=t*n**2/n,M=n,C43=n**2)
    eq={}
    for name in names:
        vv=(lin[name].subs({R:1,X:2*t/n,P:P*t/n,Z:P*t/n})+inh[name])/(div[name]*(1 if name=='C' else t))
        if name=='C':vv*=t
        vv=top_piv(0,vv.subs({c30:mfix,j2:n*H,I2:U/n}).subs(t**2,g))
        vv=fac(sy.cancel(vv).subs(t**2,g))
        eq[name]=vv
        print(name,vv,flush=True)
    d0=fac(d-eq['Q']/eq['Q'].diff(d))
    print("d",d0,flush=True)
    su={d:d0}
    for label in ['C','M','C43']:
        a=fac(eq[label].subs(su))
        print(label,a,flush=True)
        if label=='C':su[H]=fac(H-a/a.diff(H))
        if label=='M':su[b20]=fac(b20-a/a.diff(b20))
        if label=='C43':
            den=fac(a.diff(P))
            print('pivot',den,'rest',fac(a.subs(P,0)),flush=True)
            su[P]=fac(P-a/den)
    for j in [d,H,b20,P]:print(j,fac(su[j].subs(P,su[P])),flush=True)
    return lin,su
if __name__=='__main__':main()
