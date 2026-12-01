"""Referee's independent check of X61's two rejected quarter-turn returns.

Nothing from the lane's code is imported.  Engine:
  * the reduced vector field is re-typed from my own derivation (E' = w a m, S = bR + wy/2,
    J constant from X59 (5)); its correctness is TESTED here, not assumed: along the orbit
    I' and Im(Phat) must vanish when Phat is evaluated with jets of the flow;
  * jets p', p'', p''', p'''' are symbolic Lie derivatives of the vector field (sympy),
    not Taylor recurrences as in the lane;
  * Phat is read from statements/degenerate_axis.md;
  * integration: mpmath odefun (Taylor, 30 digits) for the intrinsic state, scipy DOP853 for
    the Frenet frame (closure tests, float64).
Usage: swarm/sw run X61 swarm/X61/review/indep_returns.py
"""
import json, sys, time
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[3]
src = (ROOT / 'statements/degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
names = 'p0 p1 p2 p3 p4 q0 q1 q2 q3 q4 u m aF aG dFG dGG eta aFF aFFF'.split()
SY = {n: sp.Symbol(n) for n in names}
PHAT = sp.sympify(src, locals={**SY, 'I': sp.I})

w, m, x, y, S, A = sp.symbols('w m x y S A')
a, d, g, c = sp.symbols('a d g c')
st = [w, m, x, y, S, A]
u = 1 / w
R = x**2 + y**2
lam = w * a * m / (2 * R)
b = (S - w * y / 2) / R
dx = lam * x - (b - 2 * y) * y - w / 4
dy = lam * y + (b - 2 * y) * x
q = m**2 + u**2
F = [2 * x * w, 2 * u * y, dx, dy, A,
     w * (c - d * m - g * q / 2 + 3 * a * m * (dy + 2 * x * y) - a * u * (3 * dx + (x**2 - 11 * y**2) / 2))]

def lie(e):
    return sum(sp.diff(e, v) * f for v, f in zip(st, F))

t0 = time.time()
P = [x + sp.I * y]
for k in range(4):
    P.append(lie(P[-1]))
# I of the statement with a_G = 0: u(|p|^2)' + Re(p)/2 - a m ; and its derivative
Iexpr = u * lie(R) + x / 2 - a * m
Iprime = lie(Iexpr)
args = st + [a, d, g, c]
jetf = sp.lambdify(args, P, modules='mpmath', cse=True)
If = sp.lambdify(args, [Iexpr, Iprime], modules='mpmath', cse=True)
Ff = sp.lambdify(args, F, modules='mpmath', cse=True)
phatf = sp.lambdify([SY[n] for n in names], PHAT, modules='mpmath')
print(f'symbolic jets built in {time.time()-t0:.1f}s', flush=True)

def phat(z, par):
    jets = jetf(*z, *par)
    jets = [mp.mpc(v) for v in jets]
    val = dict(u=1 / z[0], m=z[1], aF=par[0], aG=0, dFG=par[1], dGG=par[2], eta=0, aFF=0, aFFF=0)
    for k in range(5):
        val['p%d' % k] = jets[k]; val['q%d' % k] = mp.conj(jets[k])
    return phatf(*[val[n] for n in names])

def flow_mp(z0, par, T, ts):
    f = mp.odefun(lambda s, z: Ff(*z, *par), 0, z0)
    return [f(t) for t in ts]

def frenet(z0, par, T):
    parf = [float(v) for v in par]
    def rhs(s, Z):
        zz = Z[:6]; v = [float(t) for t in Ff(*zz, *parf)]
        k = np.sqrt(Z[0]); tau = Z[3]
        Tt, N, B = Z[6:9], Z[9:12], Z[12:15]
        return np.r_[v, k * N, -k * Tt + tau * B, -tau * N, Tt]
    Z0 = np.r_[np.array([float(t) for t in z0]), 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]
    sol = solve_ivp(rhs, [0, T], Z0, method='DOP853', rtol=1e-13, atol=1e-15, dense_output=True)
    return sol

def report_A():
    mp.mp.dps = 30
    D = json.loads((ROOT / 'swarm/X61/lane/runs/precision.json').read_text())
    y0, h, S0, gg, cc, aa = [mp.mpf(v) for v in D['P']]
    par = [aa, mp.mpf(0), gg, cc]
    z0 = [mp.mpf(1), mp.mpf(0), mp.mpf(0), y0, S0, mp.mpf(0)]
    ts = [h * k / 16 for k in range(17)]
    t = time.time(); zs = flow_mp(z0, par, h, ts); print(f'A flow {time.time()-t:.1f}s', flush=True)
    end = zs[-1]
    out = dict(case='A', return_m_x_A=[mp.nstr(end[i], 5) for i in (1, 2, 5)])
    vals = [phat(z, par) for z in zs]
    Is = [If(*z, *par) for z in zs]
    out['max_abs_Im_Phat'] = mp.nstr(max(abs(v.imag) for v in vals), 5)
    out['max_abs_I'] = mp.nstr(max(abs(v[0]) for v in Is), 5)
    out['max_abs_Iprime'] = mp.nstr(max(abs(v[1]) for v in Is), 5)
    out['Re_Phat_over_4_at_0_h/2_h'] = [mp.nstr(vals[k].real / 4, 15) for k in (0, 8, 16)]
    out['Re_Phat_over_4_range_17_samples'] = mp.nstr(max(v.real for v in vals) / 4 - min(v.real for v in vals) / 4, 8)
    # spatial: half-turn axes are the normals at the two sections; angle between N(0) and N(h)
    sol = frenet(z0, par, float(h))
    Zh = sol.y[:, -1]; N0 = np.array([0, 1, 0.]); Nh = Zh[9:12]; gh = Zh[15:18]
    cr = np.cross(N0, Nh)
    out['N0.Nh'] = float(N0 @ Nh)
    out['normal_lines_offset'] = float(gh @ cr / np.linalg.norm(cr))
    # four full periods = 8 half-periods by composing the reflection-built motion is what the lane did;
    # here: direct check that the rotation angle of the full-period motion is 2*angle(N0,Nh)
    ang = np.degrees(np.arccos(np.clip(N0 @ Nh, -1, 1)))
    out['angle_between_normals_deg'] = float(ang)
    return out

def report_B():
    mp.mp.dps = 30
    D = json.loads((ROOT / 'swarm/X61/lane/runs/precision_b.json').read_text())
    x0, y0, S0, A0, gg, cc, T = [mp.mpf(v) for v in D['P']]
    par = [mp.mpf(0), mp.mpf(0), gg, cc]
    w0 = 4 * (1 - x0**2 - y0**2)
    z0 = [w0, mp.mpf(0), x0, y0, S0, A0]
    ts = [T * k / 32 for k in range(33)]
    t = time.time(); zs = flow_mp(z0, par, T, ts); print(f'B flow {time.time()-t:.1f}s', flush=True)
    end = zs[-1]
    out = dict(case='B', period_gap=mp.nstr(max(abs(end[i] - z0[i]) for i in range(6)), 5))
    vals = [phat(z, par) for z in zs]
    Es = [z[2]**2 + z[3]**2 + z[0] / 4 for z in zs]
    out['max_abs_E_minus_1'] = mp.nstr(max(abs(e - 1) for e in Es), 5)
    out['max_abs_Im_Phat'] = mp.nstr(max(abs(v.imag) for v in vals), 5)
    out['Re_Phat_min_max'] = [mp.nstr(min(v.real for v in vals), 8), mp.nstr(max(v.real for v in vals), 8)]
    out['Re_Phat_first_samples'] = [mp.nstr(v.real, 8) for v in vals[:5]]
    sol = frenet(z0, par, float(T))
    Zt = sol.y[:, -1]
    Q = np.column_stack([Zt[6:9], Zt[9:12], Zt[12:15]])  # columns T,N,B at s=T in frame of s=0
    v = Zt[15:18]
    ax = np.array([Q[2, 1] - Q[1, 2], Q[0, 2] - Q[2, 0], Q[1, 0] - Q[0, 1]]) / 2
    out['cos_rotation_angle'] = float((np.trace(Q) - 1) / 2)
    out['axial_drift'] = float(v @ ax / np.linalg.norm(ax))
    # four-period closure
    M = np.eye(4); M[:3, :3] = Q; M[:3, 3] = v
    M4 = np.linalg.matrix_power(M, 4)
    out['four_period_frame_err'] = float(np.linalg.norm(M4[:3, :3] - np.eye(3)))
    out['four_period_pos_gap'] = float(np.linalg.norm(M4[:3, 3]))
    # centered d: translate m so that int m w ds = 0  (trapezoid on 32 samples of a periodic function)
    ws = [z[0] for z in zs[:-1]]; ms = [z[1] for z in zs[:-1]]
    mbar = sum(wi * mi for wi, mi in zip(ws, ms)) / sum(ws)
    out['centered_d'] = mp.nstr(gg * mbar, 8)
    return out

if __name__ == '__main__':
    for rep in (report_A(), report_B()):
        print(json.dumps(rep, indent=1, default=str), flush=True)
