"""Arb augmented-minor exclusion of stage 11 over M18's low sixth jet.

Only levels <=6 are boxed; every coefficient of levels 7..11 is free.
The universal high-block rank bound (11 tails) is proved in theorem.md.
All assembly uses exact rational coefficients, never rounded Jacobians.
"""
import sys, json, time, argparse
from pathlib import Path
import numpy as np
from scipy.linalg import qr
from flint import arb, arb_mat, ctx
sys.path.insert(0, 'swarm/X12')
from rational import assemble

def masks(S):
    free=S.R.harmonic_basis()[2]
    odd=lambda m:(m[1]+m[2])%2
    cm=np.array([odd(free[c[2]])==1 if c[0]=='chi' else
                 odd(S.R.mons[c[3]])==(1 if c[2]==0 else 0) for c in S.cols])
    rm=np.array([odd(S.R.mons[r[3]])==(1 if r[0]=='div' or
                 (r[0]=='br' and r[2]!=0) else 0) for r in S.rows])
    return cm,rm

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--radii',default='1e-40,1e-25,1e-15,1e-12')
    ap.add_argument('--dps',type=int,default=100);args=ap.parse_args()
    ctx.dps=args.dps;t0=time.time()
    source='swarm/M18/runs/inv_s1_L10_mp60.json'
    xs=json.loads(Path(source).read_text())['X']
    S,terms,linear=assemble(11);cm,rm=masks(S)
    lows=np.flatnonzero(cm & (S.collev<=6));his=np.flatnonzero(cm & (S.collev>=7))
    rows=np.flatnonzero(rm & (S.rowlev>=7));ri={int(j):i for i,j in enumerate(rows)}
    hi={int(j):i for i,j in enumerate(his)}
    yf=np.zeros(S.nunk);yf[lows]=[float(xs[j]) for j in lows]
    # Numerical pivot selection has no role in the truth of the final certificate.
    A=S.jacobian(yf)[np.ix_(rows,his)];b=S.residual(yf)[rows]
    bound=len(his)-11
    ss=np.linalg.svd(A,compute_uv=False)
    _,_,cp=qr(A,pivoting=True,mode='economic');cp=cp[:bound]
    aug=np.column_stack([A[:,cp],b])
    _,_,rp=qr(aug.T,pivoting=True,mode='economic');rp=rp[:bound+1]
    sv=np.linalg.svd(aug[rp],compute_uv=False)
    print(json.dumps(dict(high_columns=len(his),rows=len(rows),rank_bound=bound,
        observed_rank=int(sum(ss>1e-11*ss[0])),augmented_minor_size=bound+1,
        minimum_scaled_singular_value=float(sv[-1]/sv[0]))),flush=True)
    actual_rows=[int(rows[i]) for i in rp];actual_cols=[int(his[i]) for i in cp]
    rr={r:i for i,r in enumerate(actual_rows)};cc={c:i for i,c in enumerate(actual_cols)}
    d=bound+1;selected_terms=[];selected_linear=[]
    for (r,c,u),v in terms.items():
        if r not in rr or not cm[c] or not cm[u] or not v:continue
        assert not (c in hi and u in hi), 'high-high monomial violates affine cutoff'
        if c in hi:
            if c in cc:selected_terms.append((rr[r],cc[c],u,None,v))
        elif u in hi:
            if u in cc:selected_terms.append((rr[r],cc[u],c,None,v))
        else:selected_terms.append((rr[r],bound,c,u,v))
    for r,c,v in linear:
        if r not in rr or not cm[c]:continue
        if c in hi:
            if c in cc:selected_linear.append((rr[r],cc[c],None,v))
        else:selected_linear.append((rr[r],bound,c,v))
    results=[]
    for radius in args.radii.split(','):
        x={int(j):arb(xs[j],radius) for j in lows}
        free=S.R.harmonic_basis()[2]
        b0=[arb(0),arb(0),arb(0)];u0=[arb(0),arb(0),arb(0)]
        for j in lows:
            c=S.cols[j]
            if c[1]!=1:continue
            if c[0]=='u':u0[c[2]]=x[int(j)]
            else:
                m=free[c[2]]
                for axis in range(3):b0[axis]+=m[axis]*x[int(j)]
        flux_cross=b0[1]*u0[2]-b0[2]*u0[1]
        assert not flux_cross.contains(0), 'a!=0 guard not certified on whole box'
        vals=[[arb(0) for _ in range(d)] for _ in range(d)]
        for r,c,j,k,v in selected_terms:
            z=(arb(v.numerator)/v.denominator)*x[j]
            if k is not None:z*=x[k]
            vals[r][c]+=z
        for r,c,j,v in selected_linear:vals[r][c]+=v if j is None else v*x[j]
        det=arb_mat(vals).det()
        rec=dict(radius=radius,determinant=str(det),flux_cross=str(flux_cross),
                 excludes_extension=not det.contains(0))
        print(json.dumps(rec),flush=True);results.append(rec)
    assert results[0]['excludes_extension']
    out=dict(source=source,precision_digits=args.dps,low_level=6,stage=11,
             scope='invariant low sixth jets in raw coefficient infinity boxes; arbitrary levels7..11',
             high_columns=len(his),rank_bound=bound,minor_rows=actual_rows,
             minor_columns=actual_cols+['residual'],results=results,seconds=time.time()-t0)
    Path('swarm/X27/runs/lowjet_certificate.json').write_text(json.dumps(out,indent=2))
    print('LOW-JET CERTIFICATE PASSED',flush=True)

if __name__=='__main__':main()
