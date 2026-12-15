"""X250. Modular pilot for the weighted section in companions 13, 20 and 27.

Run at the root with swarm/sw run X250 swarm/X250/section.py
"""
from flint import fmpq_mpoly, fmpq_mpoly_ctx
from qslib import singular as sg
from pathlib import Path
import json
import traceback

ctx = fmpq_mpoly_ctx.get(['x','p','t','a','b','s'])
x,p,t,a,b,s = ctx.gens()
Q = 2*fmpq_mpoly(json.loads(Path('swarm/X151/principal_rows.txt').read_text())['Q3'],ctx)
rates = [2*x*x, 2*(a*p-b*t), 2*(a*t+b*p), x*(p+a)+4*p*a-4*a*a, 2*s,
         -5*x*x*(t+b)-13*x*t*a+4*t*b*b-9*x*p*b-12*x*a*b-5*x*s-20*p*a*b-4*p*s-8*a*s]


def jets():
    h = Q
    for d in range(4,14):
        assert all(sum(m)+m[-1]==d and c.denominator==1 for m,c in h.to_dict().items())
        yield h
        if d<13:
            h = sum(q*h.derivative(i) for i,q in enumerate(rates))


def mons(n,k=4):
    if k==0:
        if n%2==0:
            yield (n//2,)
        return
    for i in range(n+1):
        for m in mons(n-i,k-1):
            yield (i,)+m


def leading_monomials(forms,prime):
    code = sg.ring(prime,['x','p','t','a','s'],'wp(1,1,1,1,2)')
    code += '\nideal I='+','.join(map(str,forms))+';\nideal G=std(I);\n'
    code += 'string leads=""; int ii; for(ii=1;ii<=size(G);ii++){leads=leads+string(leadexp(G[ii]))+"|";}\n'
    code += sg.emit('leads','leads')
    out = sg.run(code,timeout=20,max_rss_gb=0.5)
    if not out.ok:
        raise RuntimeError((out.reason,out.errors[:500],out.output[-500:]))
    return {tuple(map(int,v.split(','))) for v in out.values['leads'].split('|') if v.strip()}


def test(forms,prime):
    print('prime',prime)
    ls = leading_monomials(forms,prime)
    assert all(len(m)==5 for m in ls)
    print('degree  monomials  candidates  new_pivots  remainder')
    covered = [set() for _ in range(17)]
    for d in range(4,17):
        vs = set(mons(d))
        candidates = vs-covered[d]
        new = ls & candidates
        remainder = len(candidates-new)
        print(f'{d:6d} {len(vs):10d} {len(candidates):11d} {len(new):11d} {remainder:10d}')
        if d==15:
            assert len(vs)==2160 and sum(m[-1]<2 for m in vs)==1376
        if d in [14,15,16]:
            assert remainder=={14:136,15:8,16:8}[d]
        for n in range(d+1,17):
            covered[n].update(tuple(a+b for a,b in zip(m,q)) for m in new for q in mons(n-d))


if __name__=='__main__':
    try:
        forms = [h.compose(x,p,t,a,x+t,s) for h in jets()]
        assert forms[0].to_dict()[(0,0,0,0,0,2)]==8
        for prime in [65521,65519]:
            test(forms,prime)
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
