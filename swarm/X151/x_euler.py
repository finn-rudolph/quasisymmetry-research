from x_odes import X,envx,coeff,sy,group
def euler(N=4):
    v=X()
    v.solve(N)
    g=v.g
    e,l,b,s,k,ki,n,I=[g[j] for j in "e l b s k ki nu I2".split()]
    h0=(-10*I/3+6*n*ki**2)*e*l
    f=v.defect
    z=v.D0(f,N)+9*f/2
    y=v.map(v.field["b"]-v.D0(h0,N),b=b+h0)
    assert v.pieces(y)[2]==-2*b
    for name,y in {"f":f,"g":z}.items():
        h=v.map(y,b=b+h0)
        for i,u in sorted(v.pieces(h).items()):
            print(name,i,len(u),flush=True)
            for j,t in sorted(group(v,u,b=4,s=7,l=2,k=2,ki=-2).items()):
                if i>=5 and t.subs({"s":0})==0:continue
                print("m/2",j,sy.factor(coeff(v,t,envx())),flush=True)
    return v
if __name__=='__main__':
    import sys
    euler(*map(int,sys.argv[1:]))
