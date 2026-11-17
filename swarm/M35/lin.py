"""M35: linearisation of the line conditions about the Killing family, in closed form.

Killing family (Fact 1_p): m_v = c u_c affine (pi := m_v'/m_v, pi' = -pi^2), s^ := s_v/c = 0, a(x) and the profiles
arbitrary.  Ring S = Q[a_j, pr, pi, P_k, l_k, Q].  Perturbation: m_v -> m_v (1 + nu), s^ -> sg (same a, same profile
FUNCTIONS of psi, so b = c |1 - i a| / |m_v| changes: delta log b = -Re nu, delta P~_k = 2 P~_k Re nu).
With M := nu'' + 2 pi nu' (= N''/m_v for N = m_v nu; M = 0 iff the perturbed m_v is again affine):
    delta lambda = -nu',   2 delta q = sg + nu_i' + a delta K - (1 - a^2) P0 nu_r,   delta K = -nu_r' - 2 a P0 nu_r.
The linearisation of a condition E is a linear differential operator in (nu_r, nu_i, sg); because the Killing data are
free it must factor through M:  L_E = sum_r (al_r Mr^(r) + be_r Mi^(r) + ga_r sg^(r))  with coefficients in S.
Basis symbols: ('nr',0), ('nr',1), ('ni',0), ('ni',1), ('Mr',r), ('Mi',r), ('sg',r); the derivation uses
nu_r'' = Mr - 2 pr nu_r' + 2 pi nu_i',  nu_i'' = Mi - 2 pr nu_i' - 2 pi nu_r'."""
import time
from plib import *
from flint import fmpq_mpoly_ctx, Ordering


class SymFam:
    def __init__(self, B, NA=8, NP=7, nj=6):
        self.B = B
        names = ['a%d' % j for j in range(NA + 1)] + ['pr', 'pi'] + ['P%d' % j for j in range(NP + 1)] \
            + ['l%d' % j for j in range(NP + 1)] + ['Q']
        self.names = names
        self.ctx = ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        self.V = V = dict(zip(names, ctx.gens()))
        self.zero = ctx.from_dict({})
        self.one = ctx.from_dict({tuple([0] * len(names)): 1})
        a0, a1, Q, pr, pi = V['a0'], V['a1'], V['Q'], V['pr'], V['pi']
        self.rel = a0 ** 2 * Q + Q - 1
        self.k0 = k0 = self.red(-a0 * V['l0'] + a0 * a1 * Q - pr)
        self.h0 = h0 = self.red(-a1 * Q - pi)
        Dtab = {}
        for j in range(NA):
            Dtab[names.index('a%d' % j)] = V['a%d' % (j + 1)]
        Dtab[names.index('pr')] = -(pr * pr - pi * pi)
        Dtab[names.index('pi')] = -2 * pr * pi
        for j in range(NP):
            Dtab[names.index('P%d' % j)] = -a0 * V['P%d' % (j + 1)] - 2 * k0 * V['P%d' % j]
            Dtab[names.index('l%d' % j)] = -a0 * V['l%d' % (j + 1)]
        Dtab[names.index('Q')] = -2 * a0 * a1 * Q * Q
        self.Dtab = Dtab
        self.K0 = K0 = self.red(k0 - a0 * V['P0'])
        half = fmpq(1, 2)
        self.q0 = q0 = self.red(-(h0 + a1 * half - K0 * a0 + (1 - a0 ** 2) * (V['P0'] + V['l0']) * half) * half)
        jets = {'k': [k0], 'h': [h0], 'q': [q0]}
        for nm in 'khq':
            for j in range(nj):
                jets[nm].append(self.D(jets[nm][-1]))
        self.jets = jets
        img = []
        for n in B.names:
            if n == 'K0':
                img.append(K0)
            elif n[0] in 'khq' and n[1:].isdigit():
                j = int(n[1:])
                img.append(jets[n[0]][j] if j < len(jets[n[0]]) else self.zero)
            elif n in V:
                img.append(V[n])
            else:
                img.append(self.zero)
        self.img = img

    def red(self, f):
        return divmod(f, self.rel)[1] if not f.is_zero() else f

    def D(self, f):
        out = self.zero
        for i, dg in enumerate(f.degrees()):
            if dg > 0:
                out = out + f.derivative(i) * self.Dtab[i]
        return self.red(out)

    def rho(self, f):
        """image of a KI-free engine polynomial on the Killing family"""
        if f.is_zero():
            return self.zero
        assert f.degrees()[self.B.iKI] == 0
        return self.red(f.compose(*self.img, ctx=self.ctx))

    # ---- linear operators: dict symbol -> coefficient in S --------------------------------------------------
    def op_add(self, A, Bo, s=1):
        out = dict(A)
        for k, v in Bo.items():
            out[k] = out.get(k, self.zero) + v * s
        return {k: v for k, v in out.items() if not v.is_zero()}

    def op_scale(self, A, c):
        out = {}
        for k, v in A.items():
            w = self.red(v * c)
            if not w.is_zero():
                out[k] = w
        return out

    def op_D(self, A):
        V = self.V
        pr, pi = V['pr'], V['pi']
        out = {}

        def add(k, v):
            if not v.is_zero():
                out[k] = out.get(k, self.zero) + v
        for (u, r), c in A.items():
            add((u, r), self.D(c))
            if u in ('Mr', 'Mi', 'sg'):
                add((u, r + 1), c)
            elif r == 0:
                add((u, 1), c)
            elif u == 'nr':          # nu_r'' = Mr - 2 pr nu_r' + 2 pi nu_i'
                add(('Mr', 0), c)
                add(('nr', 1), -2 * pr * c)
                add(('ni', 1), 2 * pi * c)
            else:                    # nu_i'' = Mi - 2 pr nu_i' - 2 pi nu_r'
                add(('Mi', 0), c)
                add(('ni', 1), -2 * pr * c)
                add(('nr', 1), -2 * pi * c)
        return {k: self.red(v) for k, v in out.items() if not self.red(v).is_zero()}

    def deltas(self):
        """first-order perturbation of every engine variable, as operators"""
        B, V = self.B, self.V
        one, half = self.one, fmpq(1, 2)
        a0, P0 = V['a0'], V['P0']
        d = {}
        dk = {('nr', 1): -one}
        dh = {('ni', 1): -one}
        dK = self.op_add(dk, {('nr', 0): -2 * a0 * P0})
        # 2 dq = sg + nu_i' + a dK - (1 - a^2) P0 nu_r
        dq = self.op_add({('sg', 0): one * half, ('ni', 1): one * half}, self.op_scale(dK, a0 * half))
        dq = self.op_add(dq, {('nr', 0): -(1 - a0 ** 2) * P0 * half})
        d['K0'] = dK
        cur = dk
        for j in range(1, B.nk + 1):
            cur = self.op_D(cur)
            d['k%d' % j] = cur
        cur = dh
        d['h0'] = cur
        for j in range(1, B.nk + 1):
            cur = self.op_D(cur)
            d['h%d' % j] = cur
        cur = dq
        d['q0'] = cur
        for j in range(1, B.nq + 1):
            cur = self.op_D(cur)
            d['q%d' % j] = cur
        for j in range(B.nprof + 1):
            if 'P%d' % j in V:
                d['P%d' % j] = {('nr', 0): 2 * V['P%d' % j]}
        return d

    def linearise(self, E, verbose=False):
        """E: engine polynomial (KI allowed: cleared by a power of K0).  Returns (operator, exponent of K0)."""
        B = self.B
        E2, e = clearKI(B, E)
        if not hasattr(self, '_deltas'):
            self._deltas = self.deltas()
        d = self._deltas
        out = {}
        t0 = time.time()
        for i, dg in enumerate(E2.degrees()):
            if dg == 0:
                continue
            n = B.names[i]
            if n not in d:
                assert n[0] in 'al' or n == 'Q', n      # unperturbed variables
                continue
            c = self.rho(E2.derivative(i))
            if c.is_zero():
                continue
            out = self.op_add(out, self.op_scale(d[n], c))
            if verbose:
                print('   d/d%s: %d terms (%.0f s)' % (n, len(c), time.time() - t0), flush=True)
        return {k: self.red(v) for k, v in out.items() if not self.red(v).is_zero()}, e


if __name__ == '__main__':
    import sys, pickle
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    B, cond, extra = run_engine(nmax)
    S = SymFam(B)
    res = {}
    for nm, E in cond.items():
        t0 = time.time()
        op, e = S.linearise(E, verbose=('-v' in sys.argv))
        res[nm] = (op, e)
        print('%s: K^%d * L_E =' % (nm, e), {k: len(v) for k, v in sorted(op.items())}, '(%.0f s)' % (time.time() - t0), flush=True)
        bad = [k for k in op if k[0] in ('nr', 'ni')]
        print('   Killing invariance (no nu, nu\' terms):', 'OK' if not bad else 'FAILED %s' % bad)
    pickle.dump({'names': S.names, 'ops': {nm: ({k: v.to_dict() for k, v in op.items()}, e) for nm, (op, e) in res.items()}},
                open(os.path.join(HERE, 'runs', 'lin_L%d.pkl' % nmax), 'wb'))
    if nmax == 4:
        op, e = res['E4_re21']
        for k, v in sorted(op.items()):
            c, fs = v.factor()
            print(k, ':', c, ' * '.join('(%s)^%d' % (f, m) for f, m in fs))
