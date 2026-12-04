"""Profile tangent and second-order compatibility at X19's k^2=1/11 sphere.
Use a higher first-order jet than the order tested at second order.
All coordinates in this script are the physical ones used in brief/ed_tangent.
"""
import argparse
import sys
from pathlib import Path
from itertools import combinations_with_replacement

import numpy as np
import sympy as sp
from flint import nmod_mat

sys.path.insert(0, str(Path(__file__).parent / 'brief'))
import ed_tangent as E
from ser2 import S2


def array(matrix, cols=None):
    if cols is None:
        cols = matrix.ncols()
    return np.array([[int(matrix[i, j]) for j in range(cols)]
                     for i in range(matrix.nrows())], dtype=np.int64)


def null(M, p):
    mat, nul = nmod_mat(M.tolist(), p).nullspace()
    return array(mat, nul)


def mod_mat(M, p):
    return nmod_mat(M.tolist(), p)


def rref(M, p):
    red, rk = mod_mat(M, p).rref()
    return array(red)[:rk]


def seed(S):
    b = E.background(S, 'sphere:1/11')
    k = -int(b['s0'][0, 0]) * pow(5, -1, S.p) % S.p
    rho = S.scal(-pow(k, -1, S.p), b['s0'])
    R = b['R']
    z = S.add(S.const(4), S.mono(0, 1))
    R2 = S.mul(R, R)
    # Five times X19's (2) in physical cylindrical components.
    frac = S.mul(R2, S.inv(rho))
    a = S.scal(-1, S.mul(frac, S.mul(R, z)))
    c = S.mul(frac, S.add(S.scal(4, S.mul(z, z)), S.scal(5, R2)))
    tor = S.scal(k, S.mul(R, S.add(S.scal(4, S.mul(rho, rho)), S.scal(-11, R2))))
    b['v0'] = (a, tor, c)
    return b


def unpack(S, kinds, vec):
    fields = {name: S.zero() for name in ('a','b','c','sigma')}
    profiles = {name: [] for name in ('mu','nu')}
    prev = None
    for (name, d), val in zip(kinds, vec):
        if name in fields:
            i = i-1 if prev == (name,d) else d
            fields[name][i, d-i] = val
        elif name in profiles:
            profiles[name].append(int(val))
        else:
            assert name == 'lam1' and val == 0
        prev = (name,d)
    return fields, profiles


def qvalue(S, bg, kinds, vec, D):
    fields, pr = unpack(S, kinds, vec)
    sig = fields['sigma']
    sR, sz = S.dx(sig), S.dy(sig)
    Z = S.zero()
    eq = E.rows(S, fields['a'], fields['b'], fields['c'], sR, sz, 0, 0, bg['Rinv'], with_div=False)
    powers = S.compose_powers(bg['ds'], D)
    def comp(name, derivative):
        c = pr[name]
        return S.add(*(S.scal((i+1)*c[i+1] if derivative else c[i], powers[i])
                       for i in range(min(len(c)-derivative, D+1))))
    grad = S.add(S.const(1), S.mul(bg['sR'], bg['sR']), S.mul(bg['sz'], bg['sz']))
    delta_grad = S.scal(2, S.add(S.mul(bg['sR'], sR), S.mul(bg['sz'], sz)))
    gs = S.add(S.mul(S.mul(comp('mu',1), sig), grad), S.mul(comp('mu',0), delta_grad),
               S.mul(S.mul(bg['R'], bg['R']), S.mul(comp('nu',1), sig)))
    return np.concatenate([S.coeffs(e, D) for e in eq + [gs]])


def analyze(p, K, extra):
    S = S2(K+extra+3, p)
    bg = seed(S)
    assert E.check_seed(S, bg, K+extra) == [0]*5
    big, kinds = E.build(S, bg, K+extra, 'ed')
    ker = null(big, p)
    assert not np.any(ker[[kinds.index(('lam1',0))]])
    idx = [kinds.index((name, d)) for name in ('mu','nu') for d in range(2)]
    print('p, K, higher K, kernel dimension',p,K,K+extra,ker.shape[1], flush=True)
    # Remove gauges by choosing representatives with four normalized profile entries,
    # then check that variations of the lift spanning the fibre are harmless.
    rr = rref(ker[idx], p)
    piv = [np.flatnonzero(row)[0] for row in rr]
    assert len(piv)==4
    H = ker[:,piv] @ array(mod_mat(ker[idx][:,piv], p).inv()) % p
    assert np.array_equal(H[idx], np.eye(4))
    # Dilation of the profiles: U(s) -> t U(ts), V(s) -> t^3 V(ts).
    # All entries have lambda=0. Simplicity of the resulting eigenvalues is not assumed.
    s0 = int(bg['s0'][0,0])
    dil = []
    for name, weight in [('mu',1),('nu',3)]:
        for d in range(2):
            dil.append((weight+d)*H[kinds.index((name,d))]+s0*(d+1)*H[kinds.index((name,d+1))])
    dil = np.array(dil) % p
    print('dilation polynomial',mod_mat(dil,p).charpoly().factor(), flush=True)
    # Use an explicit basis adapted to dilation where possible.
    roots = mod_mat(dil,p).charpoly().roots()
    eig = []
    for root, mult in roots:
        val = int(root)
        space = null((dil-val*np.eye(4,dtype=np.int64))%p,p)
        print('eigenvalue, dimension', val, space.shape[1],flush=True)
        eig.extend(space.T)
    if len(eig)==4:
        H = H @ np.array(eig).T % p
    M, _ = E.build(S, bg, K, 'ed')
    left = null(M.T, p).T
    vals = [qvalue(S,bg,kinds,h,K-1) for h in H.T]
    mons = list(combinations_with_replacement(range(4),2))
    obs = []
    for i,j in mons:
        col = vals[i] if i==j else qvalue(S,bg,kinds,(H[:,i]+H[:,j])%p,K-1)-vals[i]-vals[j]
        obs.append(left @ col % p)
    Q = rref(np.array(obs).T % p,p)
    print('quadrics mons, rank, rref',mons,len(Q),Q.tolist(),flush=True)
    t = sp.symbols('a:d')
    polys = [sum(int(co)*t[i]*t[j] for co,(i,j) in zip(row,mons)) for row in Q]
    for chart in range(4):
        sub = {t[i]:0 for i in range(chart)} | {t[chart]:1}
        G = sp.groebner([f.subs(sub) for f in polys], *t, modulus=p)
        print('projective chart',chart,list(G),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('p',type=int)
    ap.add_argument('K',type=int)
    ap.add_argument('--extra',type=int,default=4)
    args=ap.parse_args()
    analyze(args.p,args.K,args.extra)
