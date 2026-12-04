"""M141: the reduced level-<=4 pressure field (brief/reduce_p.py) mod p, and a vectorized online Hurwitz evaluator.

Hurwitz series: arrays of derivatives f^(n)(s0), n = 0..N (no factorials; valid mod any p >= 3, since the field's
denominators are powers of 2). Products by Leibniz with binomials mod p.

State: k0 = kappa, P0 = P, T0 = T (base functions); k1 = k0', P1 = P0', P2 = P0'', T1 = T0'; L = 1/k0, Ti = 1/T0.
Flow: k0'' = KPP, T0'' = T2expr, P0''' = P3 = -Cb/S, S = Ti P0^2 + T0.
Constants (stellarator-symmetric, b11 = c21 = c03 = 0): nu, b20, b02, I2, pp, c30, c12, j2, I4.

Monomials of the field polynomials are built in a trie over the atoms; each trie node is parent * atom, and node
coefficients are computed online (order n needs atoms to order n), vectorized over the batch and over all nodes of
one depth.
"""
import io
import contextlib
import sys
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'brief'))

ATOMS = ['L', 'Ti', 'k0', 'k1', 'P0', 'P1', 'P2', 'T0', 'T1']
CONST = ['nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
_R = None


def reduced():
    global _R
    if _R is None:
        argv = sys.argv
        sys.argv = sys.argv[:1]
        with contextlib.redirect_stdout(io.StringIO()):
            import reduce_p as R
        sys.argv = argv
        _R = R
    return _R


def poly_terms(name):
    """terms of a reduced polynomial with b11 = c21 = c03 = 0: list of (atom exps, const exps incl. nui as -nu, (num, den))"""
    R = reduced()
    p = {'KPP': R.KPP, 'T2': R.T2expr, 'Cb': R.Cb, 'Xh': R.Xh, 'S': R.S}[name]
    out = []
    for m, c in p.to_dict().items():
        d = dict(zip(R.names, m))
        if d.get('b11', 0) or d.get('c21', 0) or d.get('c03', 0):
            continue
        for k, e in d.items():
            if e and k not in ATOMS and k not in CONST and k != 'nui':
                raise ValueError(k)
        ae = tuple(d.get(a, 0) for a in ATOMS)
        ce = [d.get(c_, 0) for c_ in CONST]
        ce[0] -= d.get('nui', 0)
        out.append((ae, tuple(ce), (int(c.p), int(c.q))))
    return out


class Field:
    POLYS = ['KPP', 'T2', 'Cb', 'Xh']

    def __init__(self, p):
        self.p = p
        self.terms = {nm: poly_terms(nm) for nm in self.POLYS}
        # trie over atom sequences (atoms in ATOMS order, with multiplicity)
        self.nodes = [(-1, -1)]            # node 0 = monomial 1: (parent, atom)
        self.child = {}
        self.depth = [0]
        self.mono_node = {}
        for nm, ts in self.terms.items():
            for ae, ce, c in ts:
                if ae in self.mono_node:
                    continue
                cur = 0
                for a, e in enumerate(ae):
                    for _ in range(e):
                        key = (cur, a)
                        if key not in self.child:
                            self.child[key] = len(self.nodes)
                            self.nodes.append(key)
                            self.depth.append(self.depth[cur] + 1)
                        cur = self.child[key]
                self.mono_node[ae] = cur
        self.maxdepth = max(self.depth)
        self.by_depth = []
        for d in range(1, self.maxdepth + 1):
            ids = np.array([i for i in range(len(self.nodes)) if self.depth[i] == d], dtype=np.int64)
            par = np.array([self.nodes[i][0] for i in ids], dtype=np.int64)
            atm = np.array([self.nodes[i][1] for i in ids], dtype=np.int64)
            self.by_depth.append((ids, par, atm))
        # per polynomial: list of monomial nodes, and coefficient terms (node position, const exps, coef mod p)
        self.pol = {}
        for nm, ts in self.terms.items():
            nodes = sorted({self.mono_node[ae] for ae, _, _ in ts})
            pos = {n: i for i, n in enumerate(nodes)}
            cterms = []
            for ae, ce, (a, b) in ts:
                cterms.append((pos[self.mono_node[ae]], ce, a * pow(b, -1, p) % p))
            self.pol[nm] = (np.array(nodes, dtype=np.int64), cterms)

    def coeffs(self, nm, C):
        """C: dict const -> int array (batch). Returns (nmono, batch) array of coefficients mod p."""
        p = self.p
        nodes, cterms = self.pol[nm]
        B = len(C['nu'])
        out = np.zeros((len(nodes), B), dtype=np.int64)
        inv = np.array([0] + [pow(v, -1, p) if np.gcd(v, p) == 1 else 0 for v in range(1, p)], dtype=np.int64)
        cache = {}

        def pw(c, e):
            key = (c, e)
            if key not in cache:
                base = C[CONST[c]] % p if e > 0 else inv[C[CONST[c]] % p]
                v = np.ones(B, dtype=np.int64)
                for _ in range(abs(e)):
                    v = v * base % p
                cache[key] = v
            return cache[key]
        for i, ce, c in cterms:
            v = np.full(B, c, dtype=np.int64)
            for j, e in enumerate(ce):
                if e:
                    v = v * pw(j, e) % p
            out[i] = (out[i] + v) % p
        return out

    def run(self, k0, P1, T0, C, N, fix_P3=None, stop_on_fail=False):
        """Hurwitz series along the orbit through the symmetric state (k0, 0, 0, P1, 0, T0, 0) with constants C.
        Returns xi: (N+1, B) array of Xi-hat^(n)(s0) mod p, n = 0..N, and the jets of k0, P0, T0.
        All arrays are int64 values mod p; the batch must have k0, T0 invertible mod p (nu too)."""
        p = self.p
        B = len(k0)
        binom = [[comb(n, k) % p for k in range(n + 1)] for n in range(N + 3)]
        inv = np.array([0] + [pow(v, -1, p) if np.gcd(v, p) == 1 else 0 for v in range(1, p)], dtype=np.int64)
        cf = {nm: self.coeffs(nm, C) for nm in self.POLYS}
        nn = len(self.nodes)
        J = np.zeros((nn, N + 1, B), dtype=np.int64)   # node jets
        J[0, 0] = 1
        # base jets (length N + 3)
        K = np.zeros((N + 4, B), dtype=np.int64)
        PP = np.zeros((N + 4, B), dtype=np.int64)
        TT = np.zeros((N + 4, B), dtype=np.int64)
        K[0] = k0 % p
        PP[1] = P1 % p
        TT[0] = T0 % p
        Lj = np.zeros((N + 1, B), dtype=np.int64)
        Tij = np.zeros((N + 1, B), dtype=np.int64)
        Lj[0] = inv[K[0]]
        Tij[0] = inv[TT[0]]
        Sj = np.zeros((N + 1, B), dtype=np.int64)
        P3 = np.zeros((N + 1, B), dtype=np.int64)
        xi = np.zeros((N + 1, B), dtype=np.int64)
        # k1[n] = K[n+1], P1[n] = PP[n+1], P2[n] = PP[n+2], T1[n] = TT[n+1]
        # initially known: K[0], K[1] = 0, PP[0..2] = (0, P1, 0), TT[0], TT[1] = 0
        atom_jet = None
        for n in range(N + 1):
            # atom jets at order n
            if n > 0:
                # L[n], Ti[n] from k0, T0 up to n
                sL = np.zeros(B, dtype=np.int64)
                sT = np.zeros(B, dtype=np.int64)
                for k in range(n):
                    if binom[n][k]:
                        sL += binom[n][k] * Lj[k] % p * K[n - k] % p
                        sT += binom[n][k] * Tij[k] % p * TT[n - k] % p
                Lj[n] = (-sL % p) * Lj[0] % p
                Tij[n] = (-sT % p) * Tij[0] % p
            atoms_n = np.stack([Lj[n], Tij[n], K[n], K[n + 1], PP[n], PP[n + 1], PP[n + 2], TT[n], TT[n + 1]])
            if atom_jet is None:
                atom_jet = np.zeros((len(ATOMS), N + 1, B), dtype=np.int64)
            atom_jet[:, n] = atoms_n
            # node jets at order n, by depth
            bn = np.array(binom[n], dtype=np.int64)
            for ids, par, atm in self.by_depth:
                # J[ids, n] = sum_k C(n,k) J[par, k] * atom[atm, n-k]
                a = J[par, :n + 1]                         # (m, n+1, B)
                b = atom_jet[atm, n::-1]                   # (m, n+1, B)  (index n-k for k = 0..n)
                J[ids, n] = np.einsum('k,mkb->mb', bn, a * b % p) % p
            vals = {}
            for nm in self.POLYS:
                nodes = self.pol[nm][0]
                vals[nm] = np.einsum('mb,mb->b', cf[nm], J[nodes, n]) % p
            # S = Ti P0^2 + T0
            P0sq = np.zeros(B, dtype=np.int64)
            for k in range(n + 1):
                if binom[n][k]:
                    P0sq += binom[n][k] * PP[k] % p * PP[n - k] % p
            P0sq %= p
            # S[n] = sum C(n,k) Ti[k] P0sq_jet[n-k] + T0[n]; needs P0sq jet history
            if n == 0:
                self._P0sq = np.zeros((N + 1, B), dtype=np.int64)
            self._P0sq[n] = P0sq
            s = TT[n].copy()
            for k in range(n + 1):
                if binom[n][k]:
                    s += binom[n][k] * Tij[k] % p * self._P0sq[n - k] % p
            Sj[n] = s % p
            # P3[n] from Cb[n] + sum_k C(n,k) S[k] P3[n-k] = 0
            acc = vals['Cb'].copy()
            for k in range(1, n + 1):
                if binom[n][k]:
                    acc += binom[n][k] * Sj[k] % p * P3[n - k] % p
            P3[n] = (-acc % p) * inv[Sj[0]] % p
            xi[n] = vals['Xh']
            # advance base jets
            K[n + 2] = vals['KPP']
            TT[n + 2] = vals['T2']
            PP[n + 3] = P3[n]
        return xi, K, PP, TT
