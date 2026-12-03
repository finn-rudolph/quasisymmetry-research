"""Impose one affine velocity equation on the complete SL21/SL37 input."""
import argparse
from hashlib import sha256
from pathlib import Path
from random import Random
import sys

from flint import nmod_mpoly_ctx

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from qslib import msolve

SOURCE={65521:'8608edea057915bcb3b14d573269541e73eebc1c0eca6df6e5262d40655709eb',
        65537:'f036b2c013d3a38887d53232eb88e9fae8ae05c72095f3a5e5d621dde56b6aec'}
NAMES=('a','u','v','e','y')
SETS={'G':4,'GP':5,'full':7}


def build(p,mode,seed=78392,weight=1):
    root=HERE/'scratch'
    file=root/f'line_pencil_{p}_79231_p78361_Psi_Nu_Nv_g4.in'
    raw=file.read_bytes()
    digest=sha256(raw).hexdigest()
    assert digest==SOURCE[p],digest
    src=msolve.parse_input(raw.decode())
    assert src.report.ok and src.variables==('zg0',*NAMES) and src.char==p and len(src.polys)==8
    A=nmod_mpoly_ctx.get(NAMES,modulus=p)
    base=[]
    for terms in src.polys[:-1]:
        assert all(m[0]==0 for m in terms)
        base.append(A.from_dict({m[1:]:c for m,c in terms.items()}))
    guard_terms=src.polys[-1]
    assert guard_terms[(0,0,0,0,0,0)]%p==p-1
    assert all(m[0]==4 or not any(m) for m in guard_terms)
    prior_guard=A.from_dict({m[1:]:c for m,c in guard_terms.items() if m[0]})
    fixed='e' if mode=='mixed_e' else 'a'
    variables=tuple(x for x in NAMES if x!=fixed)
    R=nmod_mpoly_ctx.get(variables,modulus=p)
    vp=dict(zip(variables,R.gens()))
    rnd=Random(seed)
    z=[rnd.randrange(2,1024) for _ in range(5)]
    if mode=='mixed_e': vp[fixed]=sum((n*vp[x] for n,x in zip(z[1:],variables)),R.constant(z[0]))
    elif mode=='slope_a':vp[fixed]=z[0]+z[-1]*vp['y']
    elif mode=='fixed_a':vp[fixed]=R.constant(z[0])
    else: raise ValueError(mode)
    repl=[vp[n] for n in NAMES]
    def pullback(f):return f.compose(*repl,ctx=R)
    gens=[pullback(f) for f in base]
    guard=pullback(prior_guard)
    print('prime',p,'source_sha256',digest,'section seed',seed,'equation',fixed,'=',vp[fixed],flush=True)
    print('guard degree',guard.total_degree(),'degrees',guard.degrees(),'weight',weight,flush=True)
    # Check the pullback at two independently generated finite-field points.
    for _ in range(2):
        values=[rnd.randrange(1,p) for _ in variables]
        projected=[int(f(*values)) for f in repl]
        assert all(int(f(*projected))==int(g(*values)) for f,g in zip([*base,prior_guard],[*gens,guard]))
    for name,g in zip(('X','U','V','L','Psi','Nu','Nv'),gens):
        print(name,'nterms',len(g),'deg',g.total_degree(),'degrees',g.degrees(),flush=True)
    for group,k in SETS.items():
        dest=root/f'line4_{p}_{mode}_{group}_w{weight}.in'
        msolve.write_input(dest,gens[:k],p,variables=variables,guards=[guard],guard_weight=weight)
        print(dest.name,sha256(dest.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int,choices=tuple(SOURCE))
    ap.add_argument('--mode',choices=['mixed_e','slope_a','fixed_a'],default='mixed_e')
    ap.add_argument('--weight',type=int,default=1)
    ns=ap.parse_args();build(ns.prime,ns.mode,weight=ns.weight)
