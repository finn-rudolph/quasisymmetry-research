"""Exact AD reduced Lagrangian Hessian for M15's stage-11 value function.

Only SVD/rank truncation and arithmetic are numerical: no finite differences.
See reduced_hessian.md for the derivation. Imports read-only M15/M2/L5 sources.
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'M15'))
import numpy as np
import jax
import jax.numpy as jnp
from m15lib import (mk, load_vec, rescale, Stage, Blocks, structure,
                    correct_fresh, correct_c, base_step, fiber_opt, coef_by_deg)


def row_scaling_powers(S):
    A=S.A; s1=A.monos[:S.n1,2]; s2=A.monos[:S.n2,2]
    return np.concatenate([-2*s1,-2*s1,1-2*s2,-1-2*s2,-1-2*s2,[-4]])


class NormalizedStage(Stage):
    """The same constraints, objective measured after physical rescaling to |u0|=1.

Weights depend on low variables and are differentiated, not frozen.
"""
    normalized=True
    def __init__(self,S):
        super().__init__(S)
        keep=np.where(self.keep)[0]
        power=row_scaling_powers(S)[self.keep]
        power=np.where(self.lv==S.N,power,0)
        ui=S.off[2]+int(np.where(S.xfree[2]==S.ie)[0][0])
        def residual(y):
            un=jnp.abs(y[ui])/S.A.rho
            return S.residual(y)[keep]*un**power
        self.residual_ad=residual
        self._F=jax.jit(residual)
        self._J=jax.jit(lambda y,V:jax.vmap(lambda v:jax.jvp(residual,(y,),(v,))[1])(V))

    def F(self,y):
        return np.asarray(self._F(jnp.asarray(y)))

    def J(self,y):
        cols=[]
        for s in range(0,self.S.ny,self.S.chunk):
            n=min(self.S.chunk,self.S.ny-s)
            V=np.zeros((self.S.chunk,self.S.ny)); V[np.arange(n),s+np.arange(n)]=1
            cols.append(np.asarray(self._J(jnp.asarray(y),jnp.asarray(V)))[:n])
        return np.concatenate(cols).T


def feasible_optimal(Bk, y, nb=8, its=6, tol=3e-12):
    """Retract to stage 10, then exactly minimise the affine high fiber."""
    if hasattr(Bk,'ranks'):
        for it in range(its+1):
            D=structure(Bk,y,base_dim=nb,ranks=Bk.ranks)
            nc=np.hypot(np.linalg.norm(D['c_lo']),np.linalg.norm(D['c_hi']))
            if nc<tol or it==its:break
            y,_=correct_c(Bk,y,D,its=1,tol=tol)
    else:
        y, nc, D = correct_fresh(Bk, y, nb, its=its, tol=tol)
    yn = fiber_opt(Bk, y, D)
    displacement = np.linalg.norm(yn - y)
    D = structure(Bk, yn, base_dim=nb,**({'ranks':Bk.ranks} if hasattr(Bk,'ranks') else {}))
    nc = np.hypot(np.linalg.norm(D['c_lo']), np.linalg.norm(D['c_hi']))
    D['fiber_shift'] = displacement
    D['fiber_residual'] = np.linalg.norm(D['Uf'].T @ D['f'])
    return yn, nc, D


def lifts(Bk, D):
    """GN lift with J_f V=Abt, and whitened active fiber W with J_f W=Uf."""
    nb = D['B6'].shape[1]
    n10 = D['N10'].shape[1]
    W = np.zeros((Bk.S.ny, len(D['sf'])))
    W[Bk.cH] = (D['N10'] @ D['vf'][:, :n10].T) / D['sf']
    W[Bk.cZ] = D['vf'][:, n10:].T / D['sf']
    V = np.zeros((Bk.S.ny, nb))
    V[Bk.cL] = D['B6']
    V[Bk.cH] = D['dH6']
    V -= W @ (D['Uf'].T @ D['Ab'])
    return V, W


def multipliers(Bk, D):
    """J_f^T f - J_c^T lambda = (B6 grad, 0, 0)."""
    J, f = D['J'], D['bt']
    G = J[Bk.rnew].T @ f
    lh = D['U10'] @ ((D['V10'].T @ G[Bk.cH]) / D['S10v'])
    GL = G[Bk.cL] - D['JhL'].T @ lh
    Pc, Uc, Sc = D['pc']
    lh += D['U10p'] @ (Uc @ ((Pc.T @ GL) / Sc))
    GL = G[Bk.cL] - D['JhL'].T @ lh
    VL, UL, SL = D['plo']
    ll = UL @ ((VL.T @ GL) / SL)
    weights = np.zeros(len(D['F']))
    weights[Bk.rnew] = f
    weights[Bk.rhi] = -lh
    weights[Bk.rlo] = -ll
    reduced_g = D['Abt'].T @ f
    target = np.zeros(Bk.S.ny)
    target[Bk.cL] = D['B6'] @ reduced_g
    err = np.linalg.norm(J.T @ weights - target)
    return weights, reduced_g, err


class ExactHessian:
    def __init__(self, Bk):
        self.Bk = Bk
        keep = np.where(Bk.St.keep)[0]
        residual = getattr(Bk.St,'residual_ad',lambda y:Bk.S.residual(y)[keep])
        def weighted(y, weights):
            return jnp.dot(weights, residual(y))
        grad = jax.grad(weighted, argnums=0)
        self.hvp = jax.jit(lambda y, w, v: jax.jvp(lambda z: grad(z, w), (y,), (v,))[1])

    def __call__(self, y, D):
        t0 = time.time()
        V, W = lifts(self.Bk, D)
        weights, g, merr = multipliers(self.Bk, D)
        z, w = jnp.asarray(y), jnp.asarray(weights)
        HV = np.column_stack([np.asarray(self.hvp(z, w, jnp.asarray(v))) for v in V.T])
        cross = HV.T @ W
        GN = D['Abt'].T @ D['Abt']
        Hraw = GN + V.T @ HV - cross @ cross.T
        asym = np.linalg.norm(Hraw - Hraw.T)
        H = (Hraw + Hraw.T) / 2
        self.optimal_lift = V - W @ cross.T
        return g, H, dict(seconds=time.time()-t0, multiplier_error=merr, asymmetry=asym,
                          gn_eigen=np.linalg.eigvalsh(GN), correction_norm=np.linalg.norm(cross),
                          gradient_norm=np.linalg.norm(g), hv_norm=np.linalg.norm(HV))


def trust_step(g, H, radius):
    """Global trust-ball minimiser including the hard negative-curvature case."""
    w, V = np.linalg.eigh(H)
    a = V.T @ g
    lower = max(0., -w[0])
    eps = max(np.max(np.abs(w))*1e-13, 1e-30)
    denom = w + lower
    regular = denom > eps
    step0 = np.zeros_like(a)
    step0[regular] = -a[regular] / denom[regular]
    if np.linalg.norm(a[~regular]) < eps * radius and np.linalg.norm(step0) <= radius:
        if lower > 0:
            step0[np.where(~regular)[0][0]] = np.sqrt(max(0., radius**2 - step0 @ step0))
        return V @ step0
    lo, hi = lower, lower + max(np.max(np.abs(w)), np.linalg.norm(g)/radius, 1e-30)
    def step(lam):
        return -a/(w+lam)
    while np.linalg.norm(step(hi)) > radius:
        hi = 2*hi + eps
    for _ in range(80):
        mid = (lo+hi)/2
        if np.linalg.norm(step(mid)) > radius:
            lo = mid
        else:
            hi = mid
    return V @ step(hi)


def diagnostics(Bk, y, D):
    """Physical first-jet invariants and finite polynomial growth, not a convergence certificate."""
    S = Bk.S; A = S.A
    d = S.parts(jnp.asarray(y))
    X, beta, C, profD = S.unpack(jnp.asarray(y))
    X = np.asarray(X)
    Xq = np.array([[float(d['Xq'][i][k][0]) for i in range(3)] for k in range(3)])
    invX = np.linalg.inv(Xq)
    u = Xq[:,2]; un = np.linalg.norm(u)
    Uq = np.array([[float(A.d(A.d(jnp.asarray(X[k]), 2), i)[0]) for i in range(3)] for k in range(3)])
    Ux = Uq @ invX
    strain = (Ux+Ux.T)/2
    gp = invX[0]
    gauge = (np.outer(u,gp)+np.outer(gp,u))/2
    sg = strain - gauge*np.sum(strain*gauge)/np.sum(gauge*gauge)
    coefs = coef_by_deg(S, y)
    # X(q0 + Xq^-1 z/|u|) * |u| has identity first derivative and is similarity-invariant.
    T = np.zeros((A.n,A.n)); T[0,0]=1
    P = invX/(un*A.rho)
    for j in range(1,A.n):
        m = A.monos[j].copy(); ax = int(np.where(m>0)[0][0]); m[ax]-=1
        prior = T[:,A.index[tuple(m)]]
        for k in range(3):
            T[A.dsrc[k],j] += P[ax,k]*prior[A.dtgt[k]]
    normal = un*(X @ T.T)
    growth = [float(np.max(np.abs(normal[:,A.deg==k]))) for k in range(1,S.N+1)]
    rate = (growth[9]/growth[3])**(1/6)
    # Conventional chart coefficient proxy for comparison with M15.
    S1 = mk(10,1.,free=True)
    c1 = coef_by_deg(S1,rescale(S,y,S1))
    rawrate = (c1[9]/c1[3])**(1/6)
    # Residual in the physically rescaled problem x'=|u0| x, u0'=1.
    # s'=|u0|^2 s; R1,R2 scale k^-2l, R3pb k^(1-2l), R3ps/bs k^(-1-2l).
    powers=row_scaling_powers(S)
    scale=un**powers[Bk.St.keep][Bk.rnew]
    if getattr(Bk.St,'normalized',False):
        au,ass,avt=np.linalg.svd(D['Af']/scale[:,None],full_matrices=False)
        fw=D['f']/scale; uf=au[:,:233]
        raw_obj=float(np.linalg.norm(fw-uf@(uf.T@fw)))
        normal_obj=float(D['obj'])
    else:
        au,ass,avt=np.linalg.svd(scale[:,None]*D['Af'],full_matrices=False)
        fw=scale*D['f']; uf=au[:,:233]
        normal_obj=float(np.linalg.norm(fw-uf@(uf.T@fw)))
        raw_obj=float(D['obj'])
    return dict(beta0=float(beta[0]), C0=float(C[0]), D0=float(profD[0]), u0=float(un),
                C_over_u=float(C[0]/un), es_over_u4=float(S.fix_es/un**4), beta_over_u=float(beta[0]/un),
                Cprime_over_u=float(A.d(C,0)[0]/un), D_over_u=float(profD[0]/un),
                strain=float(np.linalg.norm(strain)), strain_normal=float(np.linalg.norm(strain)/un**2),
                strain_mod_flux=float(np.linalg.norm(sg)/un**2), Xq_condition=float(np.linalg.cond(Xq)),
                chart_growth=rawrate, normal_growth=rate, normal_coefficients=growth,
                normal_growth_low=(growth[5]/growth[2])**(1/3),
                normal_objective=normal_obj,raw_objective=raw_obj,gradp_margin=float(1-(C[0]/un)**2),
                max_coefficients=coefs, s46=float(D['gaps']['cond'][2]),
                gap_m10=float(D['gaps']['m10'][1]), gap_fiber=float(D['gaps']['f'][1]),
                multiplier_fiber_residual=float(D['fiber_residual']))
