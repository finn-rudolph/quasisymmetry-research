"""Principal quartic, leading directions via homogeneous linear slice and stationarity."""
from compact import *
from testhor import run as basis
from qslib import singular as sg
import tempfile
def quartic():
    q=Chart(None)
    names="x p t a b s".split()
    ctx=fmpq_mpoly_ctx.get(names)
    x,p,t,a,b,s=ctx.gens()
    orig="x u v a b s".split()
    def project(f):
        f=f.subs(dict(c=0,z=0,m=0))
        assert all(j in orig or v<=0 for j,v in zip(q.names,f.degrees()))
        env=dict(zip(orig,ctx.gens()))
        return f.compose(*(env.get(j,ctx.constant(1)) for j in q.names))
    field=[project(q.field[j]) for j in orig]
    R=project(q.R)
    def D(h):return sum((h.derivative(i)*f for i,f in enumerate(field)),ctx.constant(0))
    return ctx,names,R,D,field

def degree(N=8,char=65521,alg='std',tim=55,iso=0):
    ctx,names,R,D,field=quartic()
    x,p,t,a,b,s=ctx.gens()
    equations=[]
    for i in range(N+1):
        h=R.compose(x,p,t,a,b,s*s)
        equations.append(str(h))
        R=D(R)
    script=sg.ring(char,names,'dp')+'\n'+'ideal II='+',\n'.join(equations)+';\n'
    script+='II=II,2*x+p+3*t+5*a+13*b+7*s;\n'
    if iso:script+='II=II,p^2+t^2;\n'
    script+='ideal GG='+alg+'(II);\n'
    for k,f in [('dim','dim(GG)'),('size','size(GG)'),('mult','mult(GG)'),('hilb','hilb(GG,2)')]:
        script+=sg.emit(k,f)
    res=sg.run(script,timeout=tim,max_rss_gb=1.45)
    print('N',N,'char',char,'Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:
        print(res.output[-300:],res.errors[-300:],flush=True)
        raise SystemExit(3)
    for k,v in res.values.items():print(k,v[:460],flush=True)
    return res.values
def stationary():
    ctx,names,R,D,field=quartic()
    x,p,t,a,b,s=ctx.gens()
    print('quartic',R,flush=True)
    for case in [dict(p=1),dict(t=1,p=0),dict(p=0,t=0,x=1)]:
        rate=field[1] if case.get('p') else field[2] if case.get('t') else ctx.constant(1)
        forms=[R]+[h-(2 if i==5 else 1)*z*rate for i,(z,h) in enumerate(zip(ctx.gens(),field))]
        vs=[nm for nm in names if nm not in case]
        print(case,flush=True)
        X=basis([h.subs(case) for h in forms],vs)
        print(X['basis'][:1600])
if __name__=='__main__':
    if sys.argv[1]=='stationary':stationary()
    else:degree(*[v if i==2 else int(v) for i,v in enumerate(sys.argv[1:])])
