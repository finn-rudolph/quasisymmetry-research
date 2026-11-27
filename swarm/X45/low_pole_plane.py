# Last updated 2026-11-27 02:09 by X45
"""Project the single-low-pole equations to EC9 over the two unit parameters."""
import argparse
from functools import lru_cache
import pickle
from flint import nmod_mpoly_ctx, Ordering
from audit import LANE, P, load, parts
from qslib import msolve

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--sample', nargs=2, type=int)
parser.add_argument('--test', action='store_true')
args=parser.parse_args()
scratch=LANE/'scratch'
with (LANE.parent/'M79/scratch/tmp/evencore_q.pkl').open('rb') as f:
    ec9=pickle.load(f)
with (scratch/'low_pole_slopes.pkl').open('rb') as f:
    source, slopes=pickle.load(f)
qnames,Q,rows,om=load()
assert qnames==source
_,_,kappa,_,p5,*_=parts(qnames,Q,rows,om)
core=ec9['core_vars']
parameters=('ph','ps')
variables=tuple(core)+parameters
if args.sample:
    variables=tuple(core)
ctx=nmod_mpoly_ctx.get(variables,P,Ordering.degrevlex)
base=dict(zip(variables,ctx.gens()))
if args.sample:
    base.update({n:ctx.constant(t) for n,t in zip(parameters,args.sample)})
elim={n:(num,pivot) for n,num,pivot in ec9['elim']}
one=ctx.constant(1)

def coefficient(c):
    return int(c.numerator)*pow(int(c.denominator),-1,P)%P

def evaluate(data,names):
    """Return cleared numerator and a denominator that is a monomial in h,s."""
    terms=[(m,c) for m,c in data.items() if not m[names.index('pg')]]
    if not terms:
        return ctx.constant(0),one
    deps=[(j,value(n),max(m[j] for m,c in terms))
          for j,n in enumerate(names) if any(m[j] for m,c in terms)]
    denom=one
    for _,(_,d),n in deps:
        denom*=d**n
    out=ctx.constant(0)
    for m,c in terms:
        val=ctx.constant(coefficient(c))
        for j,(a,d),n in deps:
            val*=a**m[j]*d**(n-m[j])
        out+=val
    return out,denom

@lru_cache
def value(n):
    if n in base:
        return base[n],one
    num,pivot=elim[n]
    a,b=evaluate(num,ec9['names'])
    c,d=evaluate(pivot,ec9['names'])
    assert len(c)==1 and all(not c.degrees()[variables.index(j)] for j in core)
    return a*d,b*c

def projected(data,names):
    a,denom=evaluate(data,names)
    if a and not args.sample:
        exp=[min(m[j] for m in a.monoms()) if n in parameters else 0
             for j,n in enumerate(variables)]
        a/=ctx.from_dict({tuple(exp):1})
    return a

base_rows=[projected(f,ec9['names']) for f in ec9['core']]
extra=[projected(f,source) for f in slopes+[p5.to_dict()]]
if not args.sample:
    p5_projected=extra[-1]
    for label,f in zip(("stage 9 (0,4,1)", "F3", "F4"),extra[:-1]):
        quotient,remainder=divmod(f,p5_projected)
        print(label,"P5 quotient",quotient,"remainder terms",len(remainder),flush=True)
    b=variables.index("e3_1")
    pivot=p5_projected.derivative(b)
    kappa_projected=projected(kappa.to_dict(),source)
    quotient,remainder=divmod(pivot,kappa_projected)
    assert not remainder and len(quotient)==1
    assert all(not quotient.degrees()[variables.index(n)] for n in core)
    print("P5 pivot equals transported kappa times",quotient,flush=True)
    n51=projected(elim["e5_1"][0],ec9["names"])
    q,r=divmod(n51,p5_projected)
    print("native e5_1 numerator at g=0",len(n51),"terms. Remainder modulo P5:",len(r),flush=True)
hs=base['ph']*base['ps']
guard=hs*projected(kappa.to_dict(),source)
fs=base_rows+extra
print('EC9 then slopes and P5',[(len(f),f.total_degree()) for f in fs],flush=True)
print('projections',[(f.degrees(),[(len(fac),k) for fac,k in f.factor()[1]])
                     for f in extra if f],flush=True)
out=msolve.write_input(scratch/('low_pole_plane.ms' if not args.sample else 'low_pole_sample_check.ms'),
                       fs,P,variables,guards=[guard])
print('input',out.sha256,out.nbytes,flush=True)
if args.test:
    r=msolve.run_msolve(out.path,mode='g2',linalg=2,threads=4,timeout=45,max_rss_gb=2.6)
    print(r.summary(),r.answer.vdim() if r.answer.status!=msolve.NO_ANSWER else r.answer.reason,flush=True)
