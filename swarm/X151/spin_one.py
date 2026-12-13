from spin_ind import *
def main(num=3):
    rng,F=load(num)
    names=('Q','C','M','C43','C42','Q4') if num>2 else ('Q','C','M','C43')
    lin,inh=base((rng,F),names,True)
    c30,c21,c03,c12,j2,I2,b20=sy.symbols('c30 c21 c03 c12 j2 I2 b20')
    env=spin_env(rng)
    m0=simplify(coeff(rng,group(rng,F["M"],**weight())[2],env))
    mfix=fac(c30-m0/m0.diff(c30))
    div=dict(Q=n,C=n**2,M=n,C43=n**2,C42=n**4,Q4=n**5)
    for i,(rr,gg) in enumerate(special):
        print("case",i,"c30",top_piv(i,mfix),flush=True)
        eq={}
        for name in names:
            vv=(lin[name].subs({R:1,X:2*t/n/(r+2),P:P*t/n,Z:Z*t/n})+inh[name])/(t*div[name])
            vv=top_piv(i,vv.subs(c30,mfix))
            eq[name]=vv
            if i!=0:eq[name]=fac(vv.subs(B,0))
            print(name,eq[name],flush=True)
        a=sy.linear_eq_to_matrix([eq[j] for j in ('Q','C')],(P,Z))
        det=fac(a[0].det())
        print('det',det,flush=True)
        su={s:fac(v) for s,v in zip([P,Z],a[0].inv()*a[1])}
        print('solution',su,flush=True)
        for j in names[2:]:
            print(j,fac(eq[j].subs(su)),flush=True)
        if i==0:
            A=sy.linear_eq_to_matrix([lin[h].subs({X:0,n:1,t:1,r:-1}) for h in ('Q','C','M','C43')],[P,Z])[0]
            ds=[fac(A[[0,j],:].det()/(R-3)) for j in [1,2,3]]
            for var in (R,g):
                print("res gcd",var,fac(sy.gcd(sy.resultant(ds[0],ds[1],var),sy.resultant(ds[0],ds[2],var))),flush=True)
            print("R3",fac(A.subs(R,3)[[1,2],:].det()),fac(A.subs(R,3)[[1,3],:].det()),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
