from principal import run,sg,fmpq_mpoly_ctx,Path
from project_four import high,group,derive,weights
import hashlib,json,sys
def compute(N=2):
    r,F=high(N)
    ctx=fmpq_mpoly_ctx.get(["x","p","t","a","b","s"])
    x,p,t,a,b,s=ctx.gens()
    env=dict(T=t,G=t*t+p*p,b1=s,x=x,p=p,a=a,b=b)
    out={}
    for nm,(d,f) in F.items():
        assert f.degrees()[r.idx["gi"]]<=0
        q,z=divmod(f,r.g["G"])
        print(nm,'G remainder',len(z),flush=True)
        if not z:f=q
        assert all(v<=0 or j in env or j in ("k","ki","nu","ni") for j,v in zip(r.names,f.degrees()))
        assert len(group(r,f,ki=1,k=-1))==len(group(r,f,nu=1,ni=-1))==1
        h=f.compose(*[env.get(j,ctx.constant(1)) for j in r.names])
        out[nm]=h
        print(nm,len(h),"t=p=0",h.subs(dict(p=0,t=0)),"x=a=0",(h.subs(dict(x=0,a=0))).compose(x,p,t,a,b,-2*p*b),flush=True)
    data={nm:str(f) for nm,f in out.items()}
    text=json.dumps(data,sort_keys=True)+"\n"
    print("sha256",hashlib.sha256(text.encode()).hexdigest(),flush=True)
    Path(__file__).with_name("principal_rows.txt").write_text(text)
    return out
class Tangent:
    def __init__(self,ctx):
        x,p,t,a,b,s=ctx.gens()
        A=x*p/2+x*a/2+2*p*a-2*a*a
        B=-(5*t*x*x+13*t*x*a-4*t*b*b+5*x*x*b+9*x*p*b+12*x*a*b+5*x*s+20*p*a*b+4*p*s+8*a*s)/2
        self.values=[x*x,a*p-b*t,a*t+b*p,A,s,B]
        self.ctx=ctx
    def D(self,f):
        return sum((f.derivative(i)*u for i,u in enumerate(self.values)),self.ctx.constant(0))
def load():
    names="x p t a b s".split()
    ctx=fmpq_mpoly_ctx.get(names)
    fs=json.loads(Path(__file__).with_name('principal_rows.txt').read_text())
    from flint import fmpq_mpoly
    return ctx,names,{n:fmpq_mpoly(f,ctx) for n,f in fs.items()}
def probe(chart=1,N=3,char=65521,show=1,alg="std",tim=45):
    ctx,names,F=load()
    x,p,t,a,b,s=ctx.gens()
    D=Tangent(ctx).D
    fixes=[{"x":1},{"p":1},{"p":1,"t":1},{"x":0,"p":1},{"x":1,"p":0,"t":0},{"x":1,"t":1},{"x":0,"p":0,"t":1},{"x":1,"p":1},{"p":1,"t":2},{"p":1,"t":0},{"x":1,"p":0},{"p":1,"x":0,"t":0},{"b":1,"p":0,"t":0},{"a":1,"p":0,"t":0}][chart]
    vars=[v for v in names if v not in fixes]
    pols=[]
    for nm,f in F.items():
        for i in range(N+1):
            h=f.subs(fixes)
            if h:pols.append(str(h))
            f=D(f)
    print("chart",chart,"variables",vars,"jet sizes",list(map(len,pols)),flush=True)
    order="wp("+",".join("2" if z=="s" else "1" for z in vars)+")"
    script=sg.ring(char,vars,order)+"\n"+"ideal I="+",\n".join(pols)+";\n"
    script+="option(redSB);ideal G="+alg+"(I);\n"
    script+=sg.emit("dim","dim(G)")+sg.emit("size","size(G)")+sg.emit("vdim","vdim(G)")
    if show==1:script+=sg.emit("basis","G")
    if show==2:
        script+='LIB "primdec.lib"; ideal R=std(radical(G));\n' +sg.emit("radical","R")
    if show==3:
        script+='LIB "primdec.lib"; list R=minAssGTZ(G);\n' +sg.emit("components","R")
    out=run(script,tim)
    for k,v in out.values.items():print(k,v[:1400],flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:compute()
    else:probe(*[v if i==4 else int(v) for i,v in enumerate(sys.argv[1:])])
