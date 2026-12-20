"""M292 check 11 (numerical, float64, CLAIM): orbit data (r0, c0, m, J) by a tail that is exact at the edge
|r0| -> 1, for every recorded meeting of Gamma_0, Gamma_1 (M185 scans) and Gamma_3 (M278 closure_scan2).

Log variables P = log p, Q = log q (p = cosh(rho/2)/omega, q = sinh(rho/2)/omega), s = log x = log 2 + (P+Q)/2:
    P_s = 1 - r,   Q_s = 1 + r,   r_s = e^{2P} - e^{2Q};      J_ss = -2 (e^{2P} + e^{2Q}) J.
Truncated system (structure.md, section 3, Lemma 3''). If q is negligible, u = 1 - r has u_s = -p^2, P_s = u, so
    kappa^2 = u^2 + p^2 is constant,   p = kappa sech(kappa (s - s_c)),   u = -kappa tanh(kappa (s - s_c)),
    J = u/kappa,   r0 = 1 - kappa (if kappa < 2),   c0 = 2 log(4 kappa) - 2 log(kappa + u) + 2 P - 2 kappa s.
Mirror (p negligible): v = 1 + r, kappa'^2 = v^2 + q^2, r0 = -1 + kappa', J = v/kappa', c0 -> -c0 with P -> Q, u -> v.

The backward integration stops when the smaller of p^2, q^2 is below 1e-30 and the invariant of the other is
below 2; from there the truncated formulas hold with error O(1e-30). No overflow, any |r0| < 1.

For each row: Theta from the frame (lib.cell, independent of all this), exponent r0, c0, regularised c0',
sheet index m = 1 + number of zeros of J before the meeting, number of bounces nb (zeros of 1-r and 1+r on the
orbit before the meeting), J at the meeting (should be 0), and sin(Theta) against sin(pi (1+r0)/2).
Flags in the first column. J is normalised by J -> 1 at s -> -infinity, and near the edge it is of size 1 - |r0|
on the whole visible orbit, so J(x) is judged against Jscale = max |J| over the last unit of s before the meeting.
  ' '  resolved: |J(x)| < 1e-2 Jscale.
  'e'  exponent only: sin Theta agrees with sin(pi (1+r0)/2) to 1e-3 relative, but J(x) is not small against
       Jscale, so the point cannot be placed on a sheet (m is not meaningful).
  '*'  below float64 resolution: neither (the frame itself gives sin Theta at rounding level).
Reads float data of other lanes; no certification.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln, jn_zeros

sys.path.insert(0, 'swarm/M292')
from lib import cell
from meetings import read185, read278, ab
from p3 import monodromy

TOL = np.log(1e-30)


def rhs3(s, y):
    P, Q, r = y
    return [1 - r, 1 + r, np.exp(2*P) - np.exp(2*Q)]


def rhs5(s, y):
    P, Q, r, J, K = y
    e1, e2 = np.exp(2*P), np.exp(2*Q)
    return [1 - r, 1 + r, e1 - e2, K, -2*(e1 + e2)*J]


def stop(s, y):
    P, Q, r = y
    gA = max(2*Q - TOL, (1 - r)**2 + np.exp(min(2*P, 50.0)) - 4)
    gB = max(2*P - TOL, (1 + r)**2 + np.exp(min(2*Q, 50.0)) - 4)
    return min(gA, gB)


stop.terminal = True
stop.direction = -1


def tail(s, P, Q, r):
    """exact data of the truncated system at a point where one of p, q is negligible.
    Returns r0, c0, dplus = 1 - r0, dminus = 1 + r0, J, J_s."""
    caseA = (2*Q <= TOL + 1e-6) and ((1 - r)**2 + np.exp(2*P) < 4)
    if caseA:
        w, L = 1 - r, P
    else:
        w, L = 1 + r, Q
    k = np.hypot(w, np.exp(L))
    lg = np.log(k + w) if w >= 0 else 2*L - np.log(k - w)
    c = 2*np.log(4*k) - 2*lg + 2*L - 2*k*s
    J, K = w/k, -np.exp(2*L)/k
    if caseA:
        return 1 - k, c, k, 2 - k, J, K
    return -1 + k, -c, 2 - k, k, J, K


def orbit(a, b, r, full=False):
    p, q = (a + b)/2, (a - b)/2
    P, Q = np.log(p), np.log(q)
    sm = np.log(2.0) + (P + Q)/2
    back = solve_ivp(rhs3, (sm, sm - 1e8), [P, Q, r], method='DOP853', rtol=1e-13, atol=1e-14, events=stop)
    if back.status != 1:
        raise RuntimeError('no stop event')
    s1 = back.t[-1]
    P1, Q1, r1 = back.y[:, -1]
    r0, c0, dp, dm, J1, K1 = tail(s1, P1, Q1, r1)
    fwd = solve_ivp(rhs5, (s1, sm), [P1, Q1, r1, J1, K1], method='DOP853', rtol=1e-12, atol=1e-14,
                    dense_output=True)
    back_err = max(abs(fwd.y[0, -1] - P), abs(fwd.y[1, -1] - Q), abs(fwd.y[2, -1] - r))
    Jm = fwd.y[3, -1]
    eps = 0.1/np.sqrt(2*(p*p + q*q) + 1)
    g = np.linspace(s1, sm - eps, 200001)
    Y = fwd.sol(g)
    nz = int(np.sum(Y[3, :-1]*Y[3, 1:] < 0)) + (1 if J1 < 0 else 0)
    nb = int(np.sum((1 - Y[2, :-1])*(1 - Y[2, 1:]) < 0) + np.sum((1 + Y[2, :-1])*(1 + Y[2, 1:]) < 0))
    Jscale = float(np.max(np.abs(Y[3, g > sm - 1.0])))
    out = dict(r0=r0, c0=c0, dp=dp, dm=dm, m=1 + nz, nb=nb, J=Jm, s1=s1, sm=sm, back_err=back_err, J1=J1, Jscale=Jscale)
    if full:
        out.update(fwd=fwd, grid=g, Y=Y)
    return out


def main():
    data = {}
    for path in ("swarm/M185/brief/scan.txt", "swarm/M185/brief/scan2.txt"):
        for k, v in read185(path).items():
            data.setdefault(k, []).extend(v)
    data.update(read278("swarm/M278/closure_scan2.txt"))
    tot = dict(n=0, J=0.0, sin=0.0, src=0.0, sturm=-1e9, r0=0.0, c0=0.0, ncmp=0, fail=0, unres=0, expo=0)
    for fam, pts in data.items():
        pts = sorted(pts)
        print(f"== {fam}: {len(pts)} recorded meetings")
        print("   A          omega      r          x        theta/pi(src)  1-|r0|        sign  c0           c0'        "
              "m   nb  J(x)      J(x)/Jscale sinTheta(frame) rel.diff  x-j0m")
        fJ = fs = fsrc = 0.0
        ms = []
        for A, w, r, th in pts:
            a, b = ab(A, w)
            x = np.sqrt(a*a - b*b)
            try:
                o = orbit(a, b, r)
            except Exception as ex:          # noqa
                print(f"   {A:<10.6f} {w:<10.6f} {r:<+10.5f} failed: {ex}")
                tot['fail'] += 1
                continue
            c, z, e, Yv, M = cell(a, b, r, rtol=1e-13)
            X = (M - c*np.eye(2))*1j
            sinT = float(np.linalg.norm([X[0, 1].real, -X[0, 1].imag, X[0, 0].real]))
            d = min(o['dp'], o['dm'])
            pred = np.sin(np.pi*d/2)
            rel = abs(sinT - pred)/pred
            r0 = o['r0']
            c0p = o['c0'] - 6*r0*np.log(2) + 2*(gammaln(o['dp']/2) - gammaln(o['dm']/2))
            half = o['dm']/2
            dsrc = min(abs(th - half), abs(1 - th - half))
            st = x - jn_zeros(0, o['m'])[-1]
            ok = abs(o['J']) < 1e-2*o['Jscale']
            flag = ' ' if ok else ('e' if rel < 1e-3 else '*')
            print(f" {flag} {A:<10.6f} {w:<10.6f} {r:<+10.5f} {x:<8.4f} {th:<14.9f} {d:<13.6e} {'+' if r0 > 0 else '-'}     "
                  f"{o['c0']:<+12.5f} {c0p:<+10.5f} {o['m']:<3d} {o['nb']:<3d} {o['J']:+.1e}  {abs(o['J'])/o['Jscale']:<11.1e} {sinT:<15.9e} {rel:.1e}   {st:+.3f}")
            sys.stdout.flush()
            if not ok:
                tot['unres' if flag == '*' else 'expo'] += 1
                ms.append(f"{o['m']}{flag}")
                if flag == 'e':
                    fs = max(fs, rel)
                continue
            fJ, fs, fsrc = max(fJ, abs(o['J'])), max(fs, rel), max(fsrc, dsrc)
            ms.append(str(o['m']))
            tot['sturm'] = max(tot['sturm'], st)
            if abs(r0) < 0.9:
                r0b, c0b = monodromy(a, b, r)
                tot['r0'] = max(tot['r0'], abs(r0b - r0)); tot['c0'] = max(tot['c0'], abs(c0b - o['c0']))
                tot['ncmp'] += 1
            tot['n'] += 1
            sys.stdout.flush()
        print(f"   {fam}, resolved rows: max |J(x)| = {fJ:.1e};  max rel.diff of sin Theta (rows ' ' and 'e') = {fs:.1e};  "
              f"max |(1+r0)/2 - theta/pi(src)| up to the mirror = {fsrc:.1e}")
        print(f"   sheet indices in order of A (e, * = not meaningful): {' '.join(ms)}")
        tot['J'], tot['sin'], tot['src'] = max(tot['J'], fJ), max(tot['sin'], fs), max(tot['src'], fsrc)
    print(f"== all: {tot['n']} rows resolved, {tot['expo']} exponent only, {tot['unres']} below float64 resolution, {tot['fail']} failed;  "
          f"over the resolved rows: max |J(x)| = {tot['J']:.1e};  "
          f"max rel.diff of sin Theta = {tot['sin']:.1e};  max |(1+r0)/2 - theta/pi(src)| = {tot['src']:.1e}")
    print(f"   Sturm bound: max (x - j_0m) = {tot['sturm']:+.4f} (holds iff negative)")
    print(f"   against p3.monodromy on the {tot['ncmp']} rows with |r0| < 0.9: max |r0 diff| = {tot['r0']:.1e}, "
          f"max |c0 diff| = {tot['c0']:.1e}")


if __name__ == '__main__':
    main()
