"""Change of variables from the complex invariants (lambda, gamma_3) to real line functions (k, h, a, g):
     lambda = k + i h            (k = b'/b, h = turning rate of B0;  b = |B0|)
     u_c on l = 1 - i a          (frame with B0 = 1:  u0 = (e_par + a e_perp)/b up to orientation)
     W = 2 k g                   (Om00 = i W)
     24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i (2g - 6kh + h').
Polynomials over Q[i] are kept in a ring with an extra generator I, reduced modulo I^2 + 1."""
from flint import fmpq_mpoly_ctx, fmpq, Ordering


class RealRing:
    def __init__(self, R, nk, extra_names=()):
        """R: linesys.Ring (source).  nk: max derivative order of k and h (a, g get the same)."""
        self.R = R
        self.nk = nk
        names = []
        for b in 'khag':
            names += ['%s%d' % (b, j) for j in range(nk + 1)]
        names += list(extra_names) + ['I']
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        self.gens = self.ctx.gens()
        self.idx = {n: i for i, n in enumerate(names)}
        self.I = self.gens[self.idx['I']]
        self.iI = self.idx['I']
        self.next = {}
        for b in 'khag':
            for j in range(nk):
                self.next[self.idx['%s%d' % (b, j)]] = self.idx['%s%d' % (b, j + 1)]
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({tuple([0] * len(names)): 1})

    def v(self, n):
        return self.gens[self.idx[n]]

    def red(self, f):
        """reduce modulo I^2 + 1"""
        d = {}
        iI = self.iI
        for m, c in f.to_dict().items():
            e = m[iI]
            if e >= 2:
                sgn = -1 if (e // 2) % 2 else 1
                m = m[:iI] + (e % 2,) + m[iI + 1:]
                c = c * sgn
            d[m] = d.get(m, 0) + c
        return self.ctx.from_dict({m: c for m, c in d.items() if c != 0})

    def D(self, f):
        out = self.zero
        if f.is_zero():
            return out
        for i, dg in enumerate(f.degrees()):
            if dg > 0 and i != self.iI:
                if i not in self.next:
                    raise ValueError('jet order exhausted: ' + self.names[i])
                out = out + f.derivative(i) * self.gens[self.next[i]]
        return out

    def conj(self, f):
        imgs = list(self.gens)
        imgs[self.iI] = -self.I
        return f.compose(*imgs)

    def reim(self, f):
        """f = re + I*im with re, im free of I (after reduction)"""
        f = self.red(f)
        im = f.derivative(self.iI)
        re = f - im * self.I
        return re, im

    def images(self):
        """images of the generators of R (lambda and gamma_3 jets only; higher gammas need extra_names)"""
        R = self.R
        img = {}
        k = lambda j: self.v('k%d' % j)
        h = lambda j: self.v('h%d' % j)
        for j in range(R.nlam + 1):
            img['L%d' % j] = k(j) + self.I * h(j)
            img['M%d' % j] = k(j) - self.I * h(j)
        if 3 in R.ngam:
            a0, g0 = self.v('a0'), self.v('g0')
            Gam = ((-5) * k(0) ** 2 - 3 * h(0) ** 2 + 3 * k(1) - 2 * g0 * a0 + self.I * (2 * g0 - 6 * k(0) * h(0) + h(1))) * fmpq(1, 24)
            f = Gam
            for j in range(R.ngam[3] + 1):
                img['G3_%d' % j] = f
                img['K3_%d' % j] = self.conj(f)
                if j < R.ngam[3]:
                    f = self.D(f)
        for m in R.ngam:
            if m == 3:
                continue
            for j in range(R.ngam[m] + 1):
                for pre in 'GK':
                    n = '%s%d_%d' % (pre, m, j)
                    if n in self.idx:
                        img[n] = self.v(n)
        return img

    def convert(self, f, img=None):
        """image of a polynomial of R; all its variables must have images"""
        if img is None:
            img = self.images()
        R = self.R
        args = []
        dg = f.degrees() if not f.is_zero() else [0] * len(R.names)
        for i, n in enumerate(R.names):
            if n in img:
                args.append(img[n])
            else:
                assert dg[i] == 0, 'no image for ' + n
                args.append(self.zero)
        return self.red(f.compose(*args, ctx=self.ctx))
