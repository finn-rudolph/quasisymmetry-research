# Last updated 2026-11-26 22:41 by X45
"""Invariant conditions in M40 coordinates over Q. Assemble the Cartesian equations and their symbol directly."""
from collections import defaultdict
from pathlib import Path
import pickle
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, Ordering

LANE = Path(__file__).resolve().parent


def monomials(d):
    return [(a, b, d-a-b) for a in range(d, -1, -1) for b in range(d-a, -1, -1)]


def gradient_component(f, j):
    out = {}
    for m, c in f.items():
        if m[j]:
            n = list(m)
            n[j] -= 1
            out[tuple(n)] = c*m[j]
    return out


def accumulate(f, m, c):
    f[m] = f.get(m, 0) + c


def add_product(out, a, b, sign=1):
    for (i,j,k), u in a.items():
        for (l,m,n), v in b.items():
            accumulate(out, (i+l,j+m,k+n), sign*u*v)


def harmonic(m):
    a, b, k = m
    f = {m: fmpq(1)}
    while k + 2 <= sum(m):
        for n, c in list(f.items()):
            if n[2] != k:
                continue
            for j in (0,1):
                if n[j] >= 2:
                    e = list(n)
                    e[j] -= 2
                    e[2] += 2
                    accumulate(f, tuple(e), -c * fmpq(n[j]*(n[j]-1), (k+1)*(k+2)))
        k += 2
    return f


def symbol_rows(chi, u):
    # The linear terms at B(0)=u(0)=e_z.
    rows = defaultdict(dict)
    for j in range(3):
        for m,c in gradient_component(u[j], j).items():
            accumulate(rows[0], m, c)
        for m,c in gradient_component(gradient_component(chi,j), 2).items():
            accumulate(rows[1+j], m, c)
        for m,c in gradient_component(u[j], 2).items():
            accumulate(rows[1+j], m, -c)
    rows[4] = gradient_component(chi, 2)
    for m,c in u[2].items():
        accumulate(rows[4], m, c)
    return rows


def pivots(matrix):
    rr, rank = matrix.rref()
    return [next(j for j in range(rr.ncols()) if rr[i,j]) for i in range(rank)]


class Symbol:
    def __init__(self, level):
        self.columns = []
        for m in monomials(level):
            if m[2] <= 1 and (m[1]+m[2])%2:
                self.columns.append((harmonic(m), [{},{},{}]))
        for j in range(3):
            for m in monomials(level-1):
                if (m[1]+m[2])%2 == (j == 0):
                    u = [{},{},{}]
                    u[j] = {m: fmpq(1)}
                    self.columns.append(({},u))
        self.keys = [(r,m) for r in range(5) for m in monomials(level-(1 if r == 4 else 2))]
        cols = [symbol_rows(*v) for v in self.columns]
        M = fmpq_mat([[c[r].get(m,0) for c in cols] for r,m in self.keys])
        self.pc = pivots(M)
        self.fc = [j for j in range(M.ncols()) if j not in self.pc]
        self.pr = pivots(M.transpose())
        self.inv = fmpq_mat([[M[r,c] for c in self.pc] for r in self.pr]).inv()
        self.dep = self.inv * fmpq_mat([[M[r,c] for c in self.fc] for r in self.pr])

    def solve(self, rows, variables):
        rhs = [-rows[r].get(m,0) for r,m in (self.keys[k] for k in self.pr)]
        coef = dict(zip(self.fc, variables))
        for i, j in enumerate(self.pc):
            coef[j] = (sum(self.inv[i,k]*b for k,b in enumerate(rhs) if self.inv[i,k])
                       - sum(self.dep[i,k]*a for k,a in enumerate(variables) if self.dep[i,k]))
        ch, vel = {}, [{},{},{}]
        for j,(f, u) in enumerate(self.columns):
            for target, source in zip([ch]+vel, [f]+u):
                for m,c in source.items():
                    accumulate(target,m,c*coef[j])
        return ch, vel


def residual(level, B, u):
    rows = [{} for _ in range(5)]
    for i in range(2,level):
        j = level+1-i
        for a in range(3):
            add_product(rows[4], B[i][a], u[j][a])
            for b in range(3):
                add_product(rows[1+b], u[j][a], gradient_component(B[i][b],a))
                add_product(rows[1+b], B[i][a], gradient_component(u[j][b],a), -1)
    return rows


def calculate(low_field_only=False):
    levels = {i: Symbol(i) for i in range(3,10)}
    names = [f'e{i}_{j}' for i,t in levels.items() for j in range(len(t.fc))] + ['ph','pg','ps']
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    v = dict(zip(names, ctx.gens()))
    h,g,s = [v[n] for n in ('ph','pg','ps')]
    B = {2:[{(0,1,0):h,(0,0,1):1}, {(1,0,0):h}, {(1,0,0):1}]}
    vel = {2:[{(0,1,0):h-g/2,(0,0,1):1}, {(1,0,0):2*s-h+g/2}, {(1,0,0):-1}]}
    conditions = {}
    for i in range(3,11):
        rows = residual(i,B,vel)
        # Ccal = Laplacian of (d_z e_dot + e_br,z).
        tmp = gradient_component(rows[4],2)
        for m,c in rows[3].items():
            accumulate(tmp,m,c)
        R = {}
        for a in range(3):
            for m,c in gradient_component(gradient_component(tmp,a),a).items():
                accumulate(R,m,c)
        for m,c in R.items():
            if c:
                conditions[i,m] = c
        if i < 10:
            t = levels[i]
            ch, vel[i] = t.solve(rows, [v[f'e{i}_{j}'] for j in range(len(t.fc))])
            B[i] = [gradient_component(ch,a) for a in range(3)]
            if i == 5 and low_field_only:
                return names, B
            if i == 3:
                om = (-13440*h*vel[i][1][2,0,0] - 20160*h*vel[i][0][1,1,0] + 53760*s*ch[2,1,0]
                      + 2*vel[i][2][2,0,0]*(134400*h*h+134400*h*s-107520*s*s)
                      + 967680*h**3*s-436800*h*h*g*s+322560*h*h*s*s-430080*h*g*s*s
                      -967680*h*s**3-40320*h*s+3360*g*s)
        print('stage',i,'nonzero conditions',sum(1 for n,m in conditions if n==i),flush=True)
    return names, conditions, om


if __name__ == '__main__':
    names, rows, om = calculate()
    with (LANE/'scratch'/'rowsQ.pkl').open('wb') as f:
        pickle.dump((names,{k:r.to_dict() for k,r in rows.items()}, om.to_dict()),f)
