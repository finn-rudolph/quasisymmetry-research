"""Projective dimension of the six free invariant-shear inputs at a generic Hessian.

Weighted degrees are taken from universal rational support before specialization.
The finite-field homogeneous dimension at h=0 bounds the generic fibre via
properness when the affine specialized equations have unit ideal.
"""

import argparse
import itertools
import json
from pathlib import Path

from flint import nmod_mat,nmod_poly
from qslib import msolve,singular


WEIGHTS=(1,1,2,2,3,3)
AXIS='swarm/X79/axis/'


def wt(e):return sum(a*b for a,b in zip(WEIGHTS,e))


def boundary(desc,prime,check_affine,universal_desc):
    src=msolve.parse_input(Path(desc).read_text())
    assert src.char==0 and src.report.ok
    names=src.variables
    meta=json.loads(Path(AXIS+'generic_support.json').read_text())
    assert meta['prime']==0 and tuple(meta['variables'])==names
    assert len(src.polys)==len(meta['rows'])==9
    full=msolve.parse_input(Path(universal_desc).read_text())
    assert full.char==0 and full.report.ok and full.variables==tuple(names)+('ell','g')
    half=pow(2,-1,prime)
    scales=(half,half,half,1,1,2,half,4)
    for f,F,row in zip(src.polys,full.polys,meta['rows']):
        d=max(wt(e) for e in row['exponents'])
        assert {(e[5],e[7]) for e in F if wt(e)==d}=={(0,1),(1,0)}
        assert min(e[5]+e[7] for e in F)==1
        proj={}
        for e,c in F.items():
            v=int(c)%prime
            for i,t in enumerate(scales):v=v*pow(t,e[i],prime)%prime
            a=e[:6];proj[a]=(proj.get(a,0)+v)%prime
        reduced={e:int(c)%prime for e,c in f.items() if int(c)%prime}
        witness=next(iter(reduced))
        scale=proj[witness]*pow(reduced[witness],-1,prime)%prime
        assert scale and {e:c for e,c in proj.items() if c}=={e:c*scale%prime for e,c in reduced.items()}
    print('nine normalized universal rows agree modulo p with the physical (1,2) rows;',
          'all normalized boundary forms independent of g after s2=g*c',flush=True)
    if check_affine:
        inp=Path('swarm/X79/scratch/projective_fibre_'+str(prime)+'.in')
        msolve.write_input(inp,src.polys,prime,variables=names)
        output=inp.with_suffix('.out')
        run=msolve.run_msolve(inp,output,timeout=12,threads=2,max_rss_gb=2,linalg=44,
                             mode='g1',verbose=2,log_path=inp.with_suffix('.log'))
        print('affine unguarded',run.summary(),flush=True)
        assert run.answer.ok and run.answer.is_unit
    forms=[]
    north=[]
    south=[]
    deg=[]
    for f,row in zip(src.polys,meta['rows']):
        universal=set(map(tuple,row['exponents']))
        assert set(f).issubset(universal)
        d=max(map(wt,universal));deg.append(d)
        H={e:int(c)%prime for e,c in f.items() if wt(e)==d and int(c)%prime}
        forms.append(H)
        assert all(any(e[2:]) for e in universal if wt(e)==d)
        # On the line f3=1, v0=t take the coefficients of the four high
        # variables and of h in the universally homogenized rows.
        homogeneous=[{} for _ in range(5)]
        for e,c in f.items():
            high=list(e[2:])+[d-wt(e)]
            if sum(high)!=1:continue
            j=high.index(1)
            homogeneous[j][e[:2]]=int(c)%prime
        north.append([nmod_poly([e.get((d-WEIGHTS[j+2]-k,k),0) if j<4 else e.get((d-1-k,k),0)
                                for k in range(d+1)],prime) for j,e in enumerate(homogeneous)])
        south.append([sum(v for (i,k),v in e.items() if i==0)%prime for e in homogeneous])
    print('universal weighted degrees',deg,flush=True)
    ring=singular.ring(prime,names)
    eqs=singular.ideal(forms,names,prime)
    script=ring+'\n'+eqs+'\nideal G=std(I);\n'+singular.emit('dimension','dim(G)')
    answer=singular.run(script,timeout=8,max_rss_gb=2)
    assert answer.ok,answer.reason
    print('boundary cone dimension',answer.values['dimension'],flush=True)
    assert answer.values['dimension']=='2'
    # Compute all 5-row minors by interpolation. The maximal row degree is ten.
    cap=5*max(deg)
    points=range(cap+1)
    Vand=nmod_mat([[pow(i,k,prime) for k in points] for i in points],prime).inv()
    matrices=[[[int(q(t)) for q in row] for row in north] for t in points]
    g=None
    for rows in itertools.combinations(range(len(north)),5):
        sample=[int(nmod_mat([M[i] for i in rows],prime).det()) for M in matrices]
        if not any(sample):continue
        f=nmod_poly([int(q) for q in (Vand*nmod_mat([[s] for s in sample],prime)).entries()],prime)
        g=f if g is None else g.gcd(f)
        if g.is_one():break
    print('boundary-line transverse gcd',g,'sample ranks', [nmod_mat(M,prime).rank() for M in matrices[:5]],
          'rank at [0:1]',nmod_mat(south,prime).rank(),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--q-input',default='swarm/X79/scratch/shear_fixed_q.in')
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--affine',action='store_true')
    ap.add_argument('--universal-input',default='swarm/X79/scratch/shear_universal_q.in')
    args=ap.parse_args()
    boundary(args.q_input,args.prime,args.affine,args.universal_input)


if __name__=='__main__':main()
