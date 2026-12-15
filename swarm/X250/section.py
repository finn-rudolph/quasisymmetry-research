from flint import fmpq_mpoly, fmpq_mpoly_ctx
from qslib import singular as sg
import sys,json
ctx=fmpq_mpoly_ctx.get(['x','p','t','a','b','s'])
x,p,t,a,b,s=ctx.gens()
Q=2*fmpq_mpoly(json.load(open('swarm/X151/principal_rows.txt'))["Q3"],ctx)
rates=[2*x*x,2*(a*p-b*t),2*(a*t+b*p),x*(p+a)+4*p*a-4*a*a,2*s,-5*x*x*(t+b)-13*x*t*a+4*t*b*b-9*x*p*b-12*x*a*b-5*x*s-20*p*a*b-4*p*s-8*a*s]
def jets():
    h=Q
    for _ in range(10):
        yield h
        h=sum(q*h.derivative(i) for i,q in enumerate(rates))
def test(B,v,n=10):
    j=list(jets())[:n]
    forms=[h.compose(x,p,t,a,B,s) for h in j]
    code=sg.ring(65521,v,'wp(1,1,1,1,2)')+'\nideal I='+','.join(map(str,forms))+';\nideal G=std(I);\n'
    for k,z in [('dim','dim(G)'),('degree','mult(G)'),('num','size(G)'),('hilb','hilb(G,2,intvec(1,1,1,1,2))')]: code+=sg.emit(k,z)
    out=sg.run(code,timeout=20,max_rss_gb=0.5)
    if not out.ok: print(out.errors[:500],out.output[-500:]); raise SystemExit(3)
    print(B,n,out.values)
if __name__=='__main__':
    for cut in [x+t]:
        test(cut,['x','p','t','a','s'])
