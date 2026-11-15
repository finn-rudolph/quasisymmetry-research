"""Exact stage-nine certificates for new compact GS equilibria.

Run only with swarm/sw run X26. Every output is in swarm/X26/runs.
The imported X18 seed/Jacobian and X25 independent assembler are read-only.
"""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json
import sys
import time

import numpy as np
from flint import nmod_mat

sys.path.insert(0, 'swarm/X18')
from seeds import Cart, scalar, diagnostics
from linearize import jacobian, directional

CASES = {
    'current_positive': dict(c='2', d='1', e='0', Rc='1', zc='1/2'),
    'current_negative': dict(c='1', d='-1/2', e='0', Rc='1', zc='1/2'),
    'shaped_current': dict(c='2', d='1', e='1/24', Rc='1', zc='1/2'),
}
OUT = Path('swarm/X26/runs')


def binomial_series(alpha, scale, count):
    """Coefficients of (1+scale*t)^alpha over Q."""
    coeff = Fraction(1)
    out = []
    for n in range(count):
        if n:
            coeff *= (alpha - n + 1) * scale / n
        out.append(coeff)
    return out


def seed(L, prime, *, c='2', d='1', e='0', Rc='1', zc='1/2'):
    """I(center)=1; I^2=1+4d psi(center)-4d psi, P'=-(8+2c)."""
    S = Cart(L, p=prime)
    T = S.R
    red, mul = T.red, T.mul
    one = T.zero(); one[0] = 1
    x = scalar(Rc, prime) * one; x[T.idx[(1,0,0)]] = 1
    y = T.zero(); y[T.idx[(0,1,0)]] = 1
    z = scalar(zc, prime) * one; z[T.idx[(0,0,1)]] = 1
    cf, df, ef = map(Fraction, (c, d, e))
    pp = -8 - 2*cf
    cm, dm, em, pm = [scalar(v, prime) for v in (cf, df, ef, pp)]
    q = red(mul(x, x) + mul(y, y)); qi = T.inverse(q)
    q2 = mul(q,q); z2 = mul(z,z); z4 = mul(z2,z2)
    h = red(mul(q2,q) - 12*mul(q2,z2) + 8*mul(q,z4) - 3*q + 2*one)
    psi = red(mul(red(q-one),red(q-one)) + mul(red(cm*q+dm*one),z2) + em*h)
    psiz = red(2*mul(red(cm*q+dm*one),z) + em*red(-24*mul(q2,z)+32*mul(q,mul(z2,z))))
    psiq = red(2*red(q-one)+cm*z2+em*red(3*q2-24*mul(q,z2)+8*z4-3*one))
    delta = psi.copy(); delta[0] = 0
    toroidal = T.zero(); power = one.copy()
    for n, coef in enumerate(binomial_series(Fraction(1,2),-4*df,L+1)):
        if n:
            power = mul(power,delta)
        toroidal = red(toroidal + scalar(coef,prime)*power)
    radial = mul(psiz,qi); azimuthal = mul(toroidal,qi)
    B = [red(mul(radial,x)-mul(azimuthal,y)),
         red(mul(radial,y)+mul(azimuthal,x)), red(-2*psiq)]
    pressure = red(pm*delta)
    cv = np.array([scalar(pp*v,prime) for v in binomial_series(Fraction(1,2),-4*df/pp,L+1)],dtype=S.dt)
    dv = np.array([scalar(-2*df*v,prime) for v in binomial_series(Fraction(-1,2),-4*df/pp,L+1)],dtype=S.dt)
    return S,S.pack(pressure,B,cv,dv)


def pivots(M):
    A,r=M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]


def primary_certificate(S,X,prime):
    dg=diagnostics(S,X)
    assert dg['residual_max']==0 and dg['G'] and any(dg['invariant_cross']) and dg['C0'] and any(dg['gradp0']),dg
    A=jacobian(S,X)
    rng=np.random.default_rng(26009)
    for _ in range(3):
        v=rng.integers(0,prime,S.nunk,dtype=np.int64)
        assert np.array_equal(A@v%prime,directional(S,X,v))
    cols=pivots(nmod_mat(A.tolist(),prime))
    rows=pivots(nmod_mat(A[:,cols].T.tolist(),prime))
    det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),prime).det())
    assert det and len(cols)==S.nunk-(5*S.L+13)
    return dict(rank=len(cols),nullity=S.nunk-len(cols),rows_count=S.neq,columns_count=S.nunk,
                determinant_residue=det,rows=rows,columns=cols,
                matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                seed_checks=dg,dual_derivative_checks=3)


def independent_certificate(S,X,prime):
    # Importing these pure classes executes no CLI and writes no foreign file.
    sys.path.insert(0,'swarm/X25')
    from independent_assembly import MHS,certificate
    new=MHS(S.L,prime); xx=new.pack_seed(S,X)
    residual,A=new.evaluate(xx)
    assert not np.any(residual)
    B=jacobian(S,X,cleared=True)
    ci={(name,k,S.R.mons[m] if name in ('p','B') else m):j for j,(name,lev,k,m) in enumerate(S.cols)}
    ri={(name,k,S.R.mons[m]):j for j,(name,lev,k,m) in enumerate(S.rows)}
    cols=[ci[key] for key in new.columns]
    rows=[]
    for name,k,d in [('E1',0,S.L-2),('E1',1,S.L-2),('E1',2,S.L-2),('E2',0,S.L-2),('Q',0,S.L-2),('E3',0,S.L-1)]:
        rows.extend(ri[name,k,m] for m in new.R.mons if sum(m)<=d)
    assert np.array_equal(A,B[np.ix_(rows,cols)])
    rec=certificate(A,prime)
    assert rec['rank']==S.nunk-(5*S.L+13)
    rec.update(all_matrix_entries_agree=True,entries_checked=int(A.size),all_seed_rows_zero=True)
    return rec


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--primes',default='40009,40031')
    ap.add_argument('--cases',default=','.join(CASES))
    ap.add_argument('--L',type=int,default=9)
    ap.add_argument('--replay',action='store_true')
    ap.add_argument('--independent',action='store_true')
    args=ap.parse_args();OUT.mkdir(exist_ok=True)
    path=OUT/('gs_examples_independent.json' if args.independent else 'gs_examples_rank.json')
    if args.replay:
        assert not args.independent
        for rec in json.loads(path.read_text()):
            S,X=seed(rec['L'],rec['prime'],**rec['parameters'])
            A=jacobian(S,X)
            assert hashlib.sha256(A.astype('<i8').tobytes()).hexdigest()==rec['matrix_sha256']
            assert int(nmod_mat(A[np.ix_(rec['rows'],rec['columns'])].tolist(),rec['prime']).det())==rec['determinant_residue']
            print('REPLAY PASSED',rec['case'],rec['prime'],flush=True)
        return
    records=[]
    for name in args.cases.split(','):
        for prime in map(int,args.primes.split(',')):
            t=time.time();S,X=seed(args.L,prime,**CASES[name])
            rec=(independent_certificate if args.independent else primary_certificate)(S,X,prime)
            rec.update(case=name,L=args.L,prime=prime,parameters=CASES[name],seconds=round(time.time()-t,3))
            records.append(rec);path.write_text(json.dumps(records,indent=2)+'\n')
            print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns')}),flush=True)
    print('ALL EXACT CERTIFICATES PASSED',flush=True)


if __name__=='__main__':main()
