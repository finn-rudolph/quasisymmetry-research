"""Bound the generic face by exact reduced fibres and a projective degree bound."""
from position_infinity import Model,K
from flint import fmpq_mpoly_ctx
from qslib import singular
import sys,time
A=fmpq_mpoly_ctx.get(('r','u','v','z'))
R,U,V,Z=A.gens()
den=1-R**2
keys=('H30','W30','W31','H40','H41','H42','H43','H44')
def clear(f):
    n=int(f.degrees()[1])
    g=A.constant(0)
    for (a,i,b,c,d),co in f.terms():g+=co*R**a*den**(n-i)*U**b*V**c*Z**d
    while not g%den:g=g//den
    return g
def inputs():
    m=Model()
    pp={k:clear(m.row(k)) for k in keys}
    conic=V**2-4*R*V+2*(R**2+1)
    for k,p in pp.items():
        assert not p.compose(R,R*V,V,(4*R**2+2)*V-2*R*(R**2+1))%conic,k
    return pp
def count(ps):
    # On every component containing a dominant curve, at most three cuts
    # are needed either to reach that curve or to reach an invariant component
    # of the undifferentiated algebraic equations.
    deg=sorted((int(p.total_degree()) for p in ps.values()),reverse=True)
    # A linear slice through a higher-dimensional component produces a
    # representative dominant curve of degree at most that of the component.
    return deg[0]*deg[1]*deg[2]

def run(pols,lo,hi,timeout=180):
    body='ring R=0,(r,u,v,z),dp; short=0; ideal I='+','.join(map(str,pols.values()))+';\n'
    body+='ring C=0,(u,v,z),dp; short=0; option(redSB); int j; ideal G; map e; int n=0;\n'
    body+=f'for(j={lo};j<{hi};j++)'+'{e=R,j,u,v,z; G=std(e(I)); if(vdim(G)==2){n++;}else{print("SURVIVES "+string(j)+" vdim "+string(vdim(G)));};};\n'
    body+=singular.emit('n','n')+'\n'
    out=singular.run(body,timeout=timeout,max_rss_gb=2)
    if not out.ok:print(out.summary(),out.error_lines[:4],flush=True);raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('SURVIVES'):print(line,flush=True)
    print('range',lo,hi,'reduced two-point rational-parameter fibres',out.values['n'],flush=True)
    return int(out.values['n'])

def main():
    pp=inputs()
    print('primitive degrees',[(k,int(p.total_degree()),p.degrees()) for k,p in pp.items()],flush=True)
    B=count(pp);print('component degree <=',B,flush=True)
    n=int(sys.argv[1]) if len(sys.argv)>1 else B+1
    step=40
    start=time.monotonic()
    for lo in range(2,2+n,step):
        hi=min(lo+step,2+n)
        assert run(pp,lo,hi)==hi-lo
        print('elapsed seconds',round(time.monotonic()-start,1),flush=True)
    print('complete',flush=True)
if __name__=='__main__':main()
