"""Projective top of the polar flow."""
from polar import derive,group,weights
from qslib import singular as sg
from flint import fmpq_mpoly_ctx, fmpq
from pathlib import Path
import tempfile
tempfile.tempdir=str(Path(__file__).parent.resolve()/"scratch")
def top_system():
    r,F=derive()
    names=['x','p','t','a','b','s']
    ctx=fmpq_mpoly_ctx.get(names)
    x,p,t,a,b,s=ctx.gens()
    env=dict(T=t,G=t*t+p*p,b1=s,x=x,p=p,a=a,b=b)
    def front(f,degree):
        z=group(r,f,**weights)
        assert max(z)==degree
        h=z[degree]
        for i,d in enumerate(h.degrees()):
            assert d<=0 or r.names[i] in env
        return h.compose(*[env.get(j,ctx.constant(1)) for j in r.names])
    A=front(F["A"],2)
    B=front(F["B"],3)
    top=group(r,F["R"],**weights)[6]
    q,z=divmod(top,r.g["G"]*r.ki**2)
    assert not z
    R=front(q,4)
    field=[x*x,a*p-b*t,a*t+b*p,A,s,B]
    def D(f):return sum((f.derivative(i)*fld for i,fld in enumerate(field)),ctx.constant(0))
    return ctx,names,R,D,field
def run(script,timeout=35):
    res=sg.run(script,timeout=timeout,max_rss_gb=1.5)
    print("Singular",res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:
        print(res.output[-300:],res.errors[-300:],flush=True)
        raise SystemExit(3)
    return res
def quot(chart=0,N=6,char=65521,show=0):
    ctx,nm,R,D,field=top_system()
    x,p,t,a,b,s=ctx.gens()
    u=ctx.constant(1)
    print("R",R,flush=True)
    fixes=[{"x":1},{"p":1},{"p":1,"t":1},{"x":0,"p":1},{"x":1,"p":0,"t":0},{"x":1,"t":1},{"x":0,"p":0,"t":1},{"x":1,"p":1},{"p":1,"t":2},{"p":1,"t":0}][chart]
    vars=[v for v in nm if v not in fixes]
    pols=[]
    for i in range(N+1):
        f=R.subs(fixes)
        assert f
        pols.append(str(f))
        R=D(R)
    print("chart",chart,"variables",vars,"jet sizes",list(map(len,pols)),flush=True)
    order="wp("+",".join("2" if z=="s" else "1" for z in vars)+")"
    script=sg.ring(char,vars,order)+"\n"+"ideal I="+",\n".join(pols)+";\n"
    script+="option(redSB);ideal G=std(I);\n"
    script+=sg.emit("dim","dim(G)")+sg.emit("size","size(G)")+sg.emit("vdim","vdim(G)")
    if show:script+=sg.emit("basis","G")
    out=run(script,40)
    for k,v in out.values.items():
        print(k,v[:1000],flush=True)
if __name__=='__main__':
    import sys
    quot(*map(int,sys.argv[1:]))
