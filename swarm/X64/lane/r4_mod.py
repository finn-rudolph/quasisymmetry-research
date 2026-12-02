"""Exact finite-field model and symbolic Lie derivatives, with Laurent monomials cleared."""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import random
import resource
import time
from math import comb
from flint import nmod_mpoly_ctx

ROOT = Path(__file__).resolve().parent
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
PARAM = ('hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
QUOT = ('t', 'a', 'c', 'd', 'u', 'v', 'j')
KILLING_PAR = ('-4/5', '-616/125', '3/10', '-1/5', '-11241/700', '2/5', '1/2')


def residue(q, p):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, p) % p


def settings(p, seed, killing):
    from sympy import isprime, sqrt_mod
    assert isprime(p) and p % 4 == 1
    i = int(sqrt_mod(-1, p))
    rng = random.Random(seed)
    vals = [residue(s, p) for s in KILLING_PAR] if killing else [rng.randrange(1, p) for _ in PARAM]
    delta = -2*i*residue('7/5', p) % p if killing else rng.randrange(1, p)
    return i, dict(zip(PARAM, vals)), delta


class Laurent:
    """Small input polynomials. Once the vector field is assembled, all large operations use FLINT."""
    def __init__(self, names, p):
        self.names, self.p = names, p
        self.zero = (0,) * len(names)

    def mono(self, value=1, **powers):
        return {tuple(powers.get(s, 0) for s in self.names): value % self.p}

    def add(self, *fs):
        out = defaultdict(int)
        for f in fs:
            for e, v in f.items():
                out[e] += v
        return {e: v % self.p for e, v in out.items() if v % self.p}

    def mul(self, f, g):
        out = defaultdict(int)
        for a, v in f.items():
            for b, w in g.items():
                out[tuple(i+j for i, j in zip(a,b))] += v*w
        return {e: v % self.p for e, v in out.items() if v % self.p}

    def shift(self, f, scale=1, **powers):
        return self.mul(f, self.mono(scale, **powers))


def read_reduced(r, params, i):
    data = json.loads((ROOT / 'r4_exact.json').read_text())
    out = {}
    for key, terms in data.items():
        a = defaultdict(int)
        for n, d, factors in terms:
            coeff = n * pow(d, -1, r.p)
            exp = defaultdict(int)
            for v, e in factors:
                if v == 'I':
                    coeff *= pow(i, e, r.p)
                elif v in params:
                    coeff *= pow(params[v], e, r.p)
                elif v in INV:
                    exp[INV[v]] -= e
                else:
                    assert v in r.names
                    exp[v] += e
            a[tuple(exp[s] for s in r.names)] += coeff
        out[key] = r.add(a)
    return out


def raw_rhs(r, pol, h, i):
    m, sh, add = r.mono, r.shift, r.add
    mi = pow(2*i, -1, r.p)
    return [add(m(g0=1), m(-2, Kb0=1, Q0=1)),
            add(m(gb0=1), m(-2, K0=1, Qb0=1)),
            add(m(h, K0=1), m(-2, gb0=1, Q0=1)),
            add(m(h, Kb0=1), m(-2, g0=1, Qb0=1)),
            m(Q1=1), m(Qb1=1), pol['Q2'], pol['Qb2'],
            add(sh(pol['Q2'], mi, Qb1=1), sh(pol['Qb2'], -mi, Q1=1), pol['ImQQ3'])]


def quotient(r, f, delta, weight=0):
    """Substitute on the section K=1, Kb=1/t, and check rotation weight."""
    out = defaultdict(int)
    for (k, l, g, b, q, d, u, v, j), val in f.items():
        assert k-l+g-b+2*(q-d+u-v) == weight
        # g=a, gb=(a+delta*t)/t, Q=c*t, Qb=d/t, Q1=Q*u, Qb1=Qb*v, J=c*d*j.
        for n in range(b+1):
            exponent = (-l-b+q+u-d-v+n, g+b-n, q+u+j, d+v+j, u, v, j)
            out[exponent] += val*comb(b,n)*pow(delta,n,r.p)
    return r.add(out)


def quotient_model(p, pol, raw, h, i, delta):
    r = Laurent(QUOT, p)
    m, sh, add, mul = r.mono, r.shift, r.add, r.mul
    # Logarithmic derivatives of K and Kb are A and B.
    A = add(m(a=1), m(-2, c=1))
    B = add(m(a=1), m(delta, t=1), m(-2, d=1))
    b = add(m(a=1), m(delta, t=1))
    diff = add(B, sh(A, -1))
    qdd = sh(quotient(r, pol['Q2'], delta, 2), c=-1, t=-1)
    qbdd = sh(quotient(r, pol['Qb2'], delta, -2), d=-1, t=1)
    dj = sh(quotient(r, raw[-1], delta), c=-1, d=-1)
    rhs = [sh(add(A,B), -1, t=1), add(m(h), sh(b,-2,c=1), sh(A,-1,a=1)),
           sh(add(m(u=1),diff), c=1), sh(add(m(v=1),sh(diff,-1)), d=1),
           add(qdd,m(-1,u=2)), add(qbdd,m(-1,v=2)),
           add(dj,m(-1,j=1,u=1),m(-1,j=1,v=1))]
    return r, rhs, quotient(r, pol['Xi'], delta)


class Model:
    def __init__(self, p=65537, seed=64, killing=False, mode='quotient', delta=None):
        self.p = p
        self.i, self.params, self.delta = settings(p,seed,killing)
        if delta is not None:
            assert delta % p
            self.delta = delta % p
        r = Laurent(STATE,p)
        pol = read_reduced(r,self.params,self.i)
        rhs = raw_rhs(r,pol,self.params['hF'],self.i)
        xi = pol['Xi']
        if mode == 'quotient':
            r,rhs,xi = quotient_model(p,pol,rhs,self.params['hF'],self.i,self.delta)
        self.names = r.names
        self.ctx = ctx = nmod_mpoly_ctx.get(r.names,modulus=p)
        self.rhs, self.xi = rhs, xi
        # Denominators are coordinate monomials. M X(x_i)/x_i must be polynomial
        # for coordinates that can occur in any denominator.
        inverted = {j for f in [*rhs,xi] for e in f for j,k in enumerate(e) if k<0}
        self.M = tuple(max([0] + [int(j == n and j in inverted)-e[j]
                       for n,f in enumerate(rhs) for e in f]) for j in range(len(r.names)))
        self.den0 = tuple(max(0,-min(e[j] for e in xi)) for j in range(len(r.names)))
        def clear(f,den):
            return ctx.from_dict({tuple(a+b for a,b in zip(e,den)): v for e,v in f.items()})
        self.field = [clear(f,self.M) for f in rhs]
        self.logfield = {j: f//ctx.gen(j) for j,f in enumerate(self.field) if j in inverted}
        self.num0 = clear(xi,self.den0)
        self.denpoly = ctx.term(exp_vec=self.M)

    def prolong(self, num, den):
        dx = self.ctx.constant(0)
        for i, f in enumerate(self.field):
            dx.iadd(num.derivative(i)*f)
        corr = sum((den[j]*f for j,f in self.logfield.items() if den[j]),self.ctx.constant(0))
        dx.isub(num*corr)
        return dx,tuple(a+b for a,b in zip(den,self.M))

    def killing_point(self):
        p,i = self.p,self.i
        q,qb = (1+2*i)*pow(10,-1,p)%p,(1-2*i)*pow(10,-1,p)%p
        g,gb = (i+2*q)%p,(-i+2*qb)%p
        if self.names == QUOT:
            return [1,g,q,qb,2*i%p,-2*i%p,0]
        return [1,1,g,gb,q,qb,2*i*q%p,-2*i*qb%p,0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode',choices=('raw','quotient'),default='quotient')
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--k',type=int,default=5)
    ap.add_argument('--killing',action='store_true')
    arg = ap.parse_args()
    model = Model(arg.prime,arg.seed,arg.killing,arg.mode)
    print('p,i,params,delta:',model.p,model.i,model.params,model.delta,flush=True)
    print('coordinates',model.names,'M',model.M,'Y term counts',[len(v) for v in model.field],flush=True)
    num,den = model.num0,model.den0
    for k in range(arg.k+1):
        if k:
            start = time.monotonic()
            num,den = model.prolong(num,den)
            sec = time.monotonic()-start
        else:
            sec = 0
        print('k',k,'terms',len(num),'degree',num.total_degree(),'multideg',num.degrees(),
              'den',den,'wall',round(sec,3),'maxrss_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if arg.killing:
            pt = model.killing_point()
            v = int(num(*pt))*pow(prod_mod(pt,den,model.p),-1,model.p)%model.p
            assert v == (residue('1424911/21875',model.p) if k == 0 else 0)
            print('Killing value',v,flush=True)


def prod_mod(pt,exps,p):
    v = 1
    for x,e in zip(pt,exps):
        v = v*pow(x,e,p)%p
    return v


if __name__ == '__main__':
    main()
