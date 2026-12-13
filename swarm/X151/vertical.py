from vel import *
from zero_norm import coeff,J
def initial(case=1,N=5,num=4):
    v=Vel()
    weights=dict(l=2,x=1,b=1,s=1)
    fs=v.expansion(case,N,num+1,wt=weights,verbose=False)
    z,p,x,t=sy.symbols("z p x t")
    # b=i z, l=p/(1+i t)
    env=dict(J=J,b=J*z,x=x,t=t,l=p/(1+J*t),e=0)
    parts=[]
    for i in range(len(fs)):
        if i==0:base=fs[0]
        if i==2:fs[0]-=8*v.g["x"]*base
        h=group(v,fs[0],**weights)
        if not h:break
        m=min(h)
        a=h[m]
        print(i,"degree",m,len(a),"e",a.degrees()[v.idx["e"]],flush=True)
        h0=sy.cancel(coeff(v,a,env))
        print(sy.factor(h0),flush=True)
        parts.append(h0)
        fs=[f-2*m*g for f,g in zip(fs[1:],fs)]
    for u,w in [(1,z),(0,1)]:
        test=[sy.cancel(f.subs({x:u,z:w})) for f in parts]
        print(u,sy.groebner(test,z,p,order='lex'),flush=True)
    return parts
if __name__=='__main__':
    import sys
    initial(*map(int,sys.argv[1:]))
