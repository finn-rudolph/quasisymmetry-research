"""Small Laurent-polynomial layer over python-flint fmpq_mpoly (referee check C_thin, independent of the lane's code).

A Ring has variable names, pairs (a, b) with a*b = 1 (Laurent variables, e.g. K and u = 1/K), and optionally a variable
'I' with I^2 = -1. norm() puts a polynomial into the canonical form (no monomial contains both members of a pair,
I-degree <= 1).
"""
import re
import flint
from flint import fmpq


class Ring:
    def __init__(self, names, pairs=(), Ivar='I', conjperm=()):
        self.names = list(names)
        self.ctx = flint.fmpq_mpoly_ctx.get(tuple(self.names), 'lex')
        self.idx = {n: i for i, n in enumerate(self.names)}
        self.pairs = [(self.idx[a], self.idx[b]) for a, b in pairs]
        self.iI = self.idx.get(Ivar)
        gens = self.ctx.gens()
        self.v = {n: gens[i] for i, n in enumerate(self.names)}
        perm = list(range(len(self.names)))
        for a, b in conjperm:
            ia, ib = self.idx[a], self.idx[b]
            perm[ia], perm[ib] = ib, ia
        self.perm = perm
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({(0,) * len(self.names): 1})

    def __getitem__(self, n):
        return self.v[n]

    def const(self, c):
        return self.ctx.from_dict({(0,) * len(self.names): fmpq(c)}) if c != 0 else self.zero

    def norm(self, p):
        d = p.to_dict()
        out = {}
        changed = False
        for ex, c in d.items():
            ex2 = ex
            mod = False
            if self.pairs:
                lst = None
                for ia, ib in self.pairs:
                    m = min(ex2[ia], ex2[ib])
                    if m:
                        if lst is None:
                            lst = list(ex2)
                        lst[ia] -= m
                        lst[ib] -= m
                if lst is not None:
                    ex2 = tuple(lst)
                    mod = True
            if self.iI is not None and ex2[self.iI] >= 2:
                k = ex2[self.iI]
                if (k // 2) % 2:
                    c = -c
                lst = list(ex2)
                lst[self.iI] = k % 2
                ex2 = tuple(lst)
                mod = True
            if mod:
                changed = True
            if ex2 in out:
                out[ex2] += c
            else:
                out[ex2] = c
        if not changed:
            return p
        out = {k: c for k, c in out.items() if c != 0}
        return self.ctx.from_dict(out)

    def mul(self, *ps):
        r = ps[0]
        for p in ps[1:]:
            r = self.norm(r * p)
        return r

    def conj(self, p):
        """formal conjugate: permute variables by conjperm, I -> -I"""
        d = p.to_dict()
        out = {}
        perm = self.perm
        iI = self.iI
        for ex, c in d.items():
            ex2 = [0] * len(ex)
            for i, k in enumerate(ex):
                ex2[perm[i]] = k
            if iI is not None and ex[iI] % 2:
                c = -c
            out[tuple(ex2)] = c
        return self.ctx.from_dict(out)

    def re_im(self, p):
        """split p = re + I*im (p normalised, real symbols); returns (re, im)"""
        iI = self.iI
        d = p.to_dict()
        re_, im_ = {}, {}
        for ex, c in d.items():
            if ex[iI] == 0:
                re_[ex] = c
            else:
                lst = list(ex)
                lst[iI] = 0
                im_[tuple(lst)] = c
        return self.ctx.from_dict(re_), self.ctx.from_dict(im_)

    def vdeg(self, p, a, b=None):
        """list of (exponent of a) - (exponent of b) over monomials"""
        ia = self.idx[a]
        ib = self.idx[b] if b else None
        return [ex[ia] - (ex[ib] if ib is not None else 0) for ex in p.monoms()]

    def coeff(self, p, a, k, b=None):
        """coefficient of a^k (a^-k = b^k if b given and k < 0) as polynomial without a, b"""
        ia = self.idx[a]
        ib = self.idx[b] if b else None
        out = {}
        for ex, c in p.to_dict().items():
            kk = ex[ia] - (ex[ib] if ib is not None else 0)
            if kk == k:
                lst = list(ex)
                lst[ia] = 0
                if ib is not None:
                    lst[ib] = 0
                out[tuple(lst)] = c
        return self.ctx.from_dict(out)

    def has(self, p, name):
        i = self.idx[name]
        return any(ex[i] for ex in p.monoms())

    def free_of(self, p, names):
        return [n for n in names if self.has(p, n)]

    def subs_map(self, p, images):
        """substitute generators by polynomials (dict name -> poly) then normalise"""
        imgs = [images.get(n, self.v[n]) for n in self.names]
        return self.norm(p.compose(*imgs))

    def to_ring(self, p, other, images):
        """map p into ring `other`: images maps names of self to polys of other (missing: same name in other)"""
        imgs = [images[n] if n in images else other.v[n] for n in self.names]
        return other.norm(p.compose(*imgs, ctx=other.ctx))

    def parse(self, s, rename=None):
        """parse 'coef*var^e*... + ...' (lane export format)"""
        rename = rename or {}
        s = s.strip().replace(' ', '')
        terms = re.findall(r'[+-]?[^+-]+', s)
        out = {}
        n = len(self.names)
        for t in terms:
            sign = 1
            if t[0] in '+-':
                if t[0] == '-':
                    sign = -1
                t = t[1:]
            coef = fmpq(sign)
            ex = [0] * n
            for f in t.split('*'):
                if re.fullmatch(r'\d+(/\d+)?', f):
                    if '/' in f:
                        a, b = f.split('/')
                        coef *= fmpq(int(a), int(b))
                    else:
                        coef *= int(f)
                    continue
                if '^' in f:
                    nm, k = f.split('^')
                    k = int(k)
                else:
                    nm, k = f, 1
                nm = rename.get(nm, nm)
                ex[self.idx[nm]] += k
            ex = tuple(ex)
            out[ex] = out.get(ex, 0) + coef
        out = {k: c for k, c in out.items() if c != 0}
        return self.norm(self.ctx.from_dict(out))

    def dump(self, p):
        return str(p)
