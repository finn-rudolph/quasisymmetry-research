"""Use the h-leading equation in V1 to remove higher V jets successively."""
from slow import raw,weights,group,fmpq,coeff,env0,J,n,sp
from fractions import Fraction as Fr

def forms(r,F,max_j):
    g=r.g
    fd=r.red(g["V1"]-g["J"]*r.k**2*r.ni*F["Q2"]/4)
    out={}
    for j in range(1,max_j+1):
        p=group(r,fd,ki=1,k=-1)
        assert max(p)==0
        assert all(p[0].degrees()[r.idx[f"V{i}"]]<=0 for i in range(j,11))
        out[j]=fd
        if j<max_j:fd=r.D(fd)
    return out
def reduce(r,f,fs,cut,verbose=0):
    for j in range(f.degrees()[r.idx['ki']],cut-1,-2):
        for t in range(max(fs),0,-1):
            name=f"V{t}"
            parts=group(r,f,ki=1,k=-1)
            if j not in parts:continue
            at=parts[j]
            if at.degrees()[r.idx[name]]<=0:continue
            f-=at
            while at.degrees()[r.idx[name]]>0:
                power=at.degrees()[r.idx[name]]
                co,z=divmod(at,r.g[name])
                delta=group(r,r.red(co*fs[t]),ki=1,k=-1)
                assert max(delta,default=j)<=j
                at=delta.pop(j,r.zero)+z
                assert at.degrees()[r.idx[name]]<power
                f+=sum((v for i,v in delta.items()),r.zero)
            f+=at
        if verbose:print("degree",j,len(group(r,f,ki=1,k=-1).get(j,[])),len(f),flush=True)
    return f
def fronts(r,f,eta,gamma):
    t=group(r,f,**weights(eta,eta,gamma,eta))
    b=max(t)
    return b,t[b]
def val(r,f,mode,ex):
    c=2*ex if mode==1 else ex/3
    t=-3*c
    V=-t*(t+ex) if mode==1 else sp.Symbol("U")
    u=env0()
    u.update(s=t)
    L=1
    for j in range(11):
        u[f'L{j}']=L
        u[f'V{j}']=V
        L*=-(j+1)*ex
        V*=-(c+j*ex)
    return coeff(r,f,u)
def main(mmax=3,cut=0):
    r,F=raw(mmax)
    M=max(j for j in range(1,11) if any(f.degrees()[r.idx[f"V{j}"]]>0 for f in F.values()))
    fs=forms(r,F,M)
    print("formal derivatives",[(j,len(f)) for j,f in fs.items()],flush=True)
    print("V1",group(r,fs[1],ki=1,k=-1)[0])
    a=sp.Symbol('a')
    for name,f in F.items():
        if name=="Q2":continue
        print(name,len(f),flush=True)
        out=reduce(r,f,fs,cut,verbose=1)
        b=group(r,out,ki=1,k=-1)
        for z,h in b.items():
            if z>=cut:print(name,z,len(h),h if len(h)<52 else '...',flush=True)
        for mode,q in [(1,2),(2,Fr(1,3))]:
            for e in [Fr(1,3),Fr(1),Fr(5,3)]:
                top,v=fronts(r,out,e,q*e)
                print(mode,e,top,len(v),val(r,v,mode,a) if len(v)<76 else "...",flush=True)
if __name__=="__main__":
    import sys
    main(*map(int,sys.argv[1:]))
