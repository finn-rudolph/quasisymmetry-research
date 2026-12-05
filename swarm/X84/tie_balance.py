"""Normal expansion at the balanced affine forced tie, with either raw Frenet generator.

q=sqrt(t), E=q^3 D, X=t*x, U=q^3 Dc, V=(o-4)*X^2/(16*U).
The actual q^3 Dd is V+n. The second normal is z=q^6 D^2 c.
All calculations are rational Laurent polynomials on the unit chart, with the
ideal (q,n,z) truncated. The two raw solving rows determine E n and E z.
"""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys
from flint import fmpq as Q, fmpq_mpoly_ctx

PROFILE = "b hF hFF hFFF hFFFF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


class Ring:
    def __init__(self, names, units, small, order):
        self.names = names
        self.units = units
        self.small = small
        self.order = order
        self.K = fmpq_mpoly_ctx.get(tuple(names))
        self.g = dict(zip(names, self.K.gens()))
        self.zero = self.K.constant(0)
        self.one = self.K.constant(1)
        self.pairs = [(names.index(n), names.index('i'+n)) for n in units]
        self.sidx = [names.index(n) for n in small]

    def red(self, f):
        data = defaultdict(lambda: Q(0))
        for ex, val in f.terms():
            if sum(ex[i] for i in self.sidx) > self.order:
                continue
            m = list(ex)
            for i, j in self.pairs:
                k = min(m[i], m[j])
                m[i] -= k
                m[j] -= k
            data[tuple(m)] += val
        return self.K.from_dict(data)

    def invert_monomial(self, f):
        (e, a), = self.red(f).terms()
        ee = list(e)
        for i,j in self.pairs:
            ee[i], ee[j] = ee[j], ee[i]
        assert all(ee[i] == 0 for i,n in enumerate(self.names) if n not in
                   self.units and n not in ['i'+u for u in self.units]), f
        return self.K.from_dict({tuple(ee): 1/a})

    def degree_coeff(self, f, d, var):
        i = self.names.index(var)
        out = {}
        for m,a in f.terms():
            if m[i] == d:
                e = list(m)
                e[i] = 0
                out[tuple(e)] = a
        return self.K.from_dict(out)

    def positive_sub(self, f, repl):
        # Substituting nilpotents one monomial at a time avoids large powers outside the truncation.
        idx = [(self.names.index(k), v) for k,v in repl.items()]
        out = self.zero
        groups = defaultdict(dict)
        for e,v in f.terms():
            key = tuple(e[i] for i,_ in idx)
            m = list(e)
            for i,_ in idx:
                m[i] = 0
            groups[key][tuple(m)] = v
        for key, coef in groups.items():
            mon = self.K.from_dict(coef)
            for power, (_,val) in zip(key,idx):
                for _ in range(power):
                    mon = self.red(mon*val)
            out += mon
        return self.red(out)


@lru_cache(None)
def native(engine):
    if engine == 'review':
        sys.path.insert(0, str(Path(__file__).resolve().parent/'review'))
        import eng
        return eng.NAMES,{k:p for k,(p,top) in eng.rows().items()}
    assert engine == 'lane'
    from super_faces import NAMES, polys
    out = polys().copy()
    out['W11'] = out.pop('L4_W11')
    return NAMES,out


def terms_at_tie(engine, name, order):
    names, rr = native(engine)
    data = []
    for m, co in rr[name].terms():
        factors = [(n, p) for n,p in zip(names,m) if p and n not in ('t','x')]
        j = sum(int(n[1:])*p for n,p in factors if n[0] in ('s','y','c','d') and n[1:].isdigit())
        a = m[names.index('x')]
        wt = 2*m[names.index('t')] - 2*a - 3*j
        data.append((wt,a,factors,co))
    w0 = min(r[0] for r in data)
    return [(w-w0,a,fac,co) for w,a,fac,co in data if w <= w0+order]


class Affine:
    def __init__(self, engine, order):
        units = ['c','d','U','V','X']
        names = [v for n in units for v in (n,'i'+n)] + ['q','n','z'] + PROFILE
        self.r = r = Ring(names,units,['q','n','z'],order)
        self.engine = engine
        self.profile = {s:r.g[s] for s in PROFILE}
        g = r.g
        c,d,U,V,X,q,n,z = (g[s] for s in ('c','d','U','V','X','q','n','z'))
        # omF=4+16UV/X^2 is an *arbitrary* non-4 profile in this chart.
        self.profile['omF'] = 4 + 16*U*V*g['iX']**2
        small = q**3*(c+d)-q*X
        self.log = r.red(3*small)
        k = g['hF']+2*g['b']*q**2*(c-d)-g['b']**2*q**4
        dX = r.red(-3*q*X**2+2*q**3*(c+d)*X+q**5*k)
        self.field = {}
        self.put('c',U)
        self.put('d',V+n)
        self.put('U',z+self.log*U)
        self.put('X',dX)
        self.put('V',V*(2*dX*g['iX']-self.field['U']*g['iU']))
        self.put('q',q*small)
        self.put('n',r.zero)
        self.put('z',r.zero)
        self.put('n',-self.row('C3')*g['ic']/8)
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        assert not self.E(self.profile['omF'])
        self.jets = self.make_jets()

    def put(self, key, val):
        r = self.r
        self.field[key] = r.red(val)
        if key in r.units:
            self.field['i'+key] = r.red(-self.field[key]*r.g['i'+key]**2)

    def E(self, f):
        r = self.r
        return r.red(sum((f.derivative(k)*v for k,v in self.field.items() if v),r.zero))

    def make_jets(self):
        r = self.r
        jets = dict(self.profile)
        for a in ('c','d'):
            p = r.g[a]
            for j in range(7):
                jets[a+str(j)] = p
                p = r.red(self.E(p)-j*self.log*p)
        for j in range(7):
            c,d = jets['c'+str(j)],jets['d'+str(j)]
            suffix = str(j) if j else ''
            jets['s'+suffix],jets['y'+suffix] = c+d,c-d
        return jets

    def row(self, name):
        r = self.r
        jets = getattr(self,'jets',None) or self.make_jets()
        out = r.zero
        for w,a,fac,co in terms_at_tie(self.engine,name,r.order):
            mon = co*r.g['q']**w*r.g['X']**a
            for n,i in fac:
                for _ in range(i):
                    mon = r.red(mon*jets[n])
            out += mon
        return r.red(out)


def solve(chart, keys):
    r = chart.r
    g = r.g
    rows = {k:chart.row(k) for k in dict.fromkeys(['W30','W31',*keys])}
    origin = dict.fromkeys(['q','n','z'],0)
    cols = [[row.derivative(k).subs(origin) for k in ('n','z')] for row in (rows['W30'],rows['W31'])]
    (a,b),(c,d) = cols
    determinant = r.red(a*d-b*c)
    print('normal determinant',determinant,flush=True)
    inv = r.invert_monomial(determinant)
    disp = {'n':r.zero,'z':r.zero}
    for i in range(1,r.order+1):
        f,h = [r.degree_coeff(r.positive_sub(rows[k],disp),i,'q') for k in ('W30','W31')]
        disp['n'] += r.red((b*h-d*f)*inv)*g['q']**i
        disp['z'] += r.red((c*f-a*h)*inv)*g['q']**i
    residual = {k:r.positive_sub(v,disp) for k,v in rows.items()}
    assert not residual['W30'] and not residual['W31']
    for k in ('n','z'):
        residual['tangent_'+k] = r.positive_sub(chart.E(g[k]-disp[k]),disp)
    return disp,residual


def main(engine, order):
    chart = Affine(engine,order);r=chart.r
    disp,rows = solve(chart,['H30','H40','H41','H42'])
    if order >= 3:
        g = r.g
        k = -Q(805,18)*g['U']*g['V']*g['X']**3*g['q']**3
        for row,sign in [('H41',-1),('H42',1)]:
            diff = r.red(rows[row]-k*(g['ic']*g['U']+sign*g['id']*g['V']))
            assert all(not r.degree_coeff(diff,i,'q') for i in range(4))
    for k,v in rows.items():
        for i in range(order+1):
            co = r.degree_coeff(v,i,'q')
            if co: print(k,i,co.factor(),flush=True)
    for k in disp:
        for i in (1,2):
            if i<=order:print(k,i,r.degree_coeff(disp[k],i,'q'),flush=True)
    print('complete',flush=True)


if __name__ == '__main__':
    main(sys.argv[1],int(sys.argv[2]))
