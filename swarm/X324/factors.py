"""Rebuild M279's factors, slots, products and weights from the orthonormal lower shapes.
There is no reference call to X312's solver, X313's stencil or M279's generator.

swarm/sw run X324 -u swarm/X324/factors.py
"""
from collections import defaultdict
from itertools import product
from math import lcm, prod
import re
import sys
import traceback

import adjoint as ad
from brief import lean_rows as r
from brief.lean_rows import A, b, k, ki, om, g, ZERO, ONE, IX, normal, slot, u, v, P
from chain_check import lower, pivot, subst, EARLY, LATE, M279DIR, m279, quotient
from emit_values import decode, read_terms, ORDER, HERE, pack

MC = dict(L=('FullEval','Lreg',1,264), B=('HalfEval','Breg',2,348))
UPPER = r.strength_names[5] + 'I6 j4 pp4 a2 b2 a4 b4'.split()


def replace(z,sol):
    return P({m:subst(c,sol) for m,c in z.p.items()})


def replace_shape(Y,sol):
    return tuple(replace(f,sol) for f in Y)


def replace_input(p,sol):
    for name in ('density','speed','longitudinal','angular','radial'):
        setattr(p,name,replace(getattr(p,name),sol))


def strip(Y,m):
    """Y is a cumulative orthonormal shape. Only delete the indicated pole."""
    N,L,t = Y
    Z = normal(ki*(L.p[m]-b*N.p[m]))
    R = slot(Z,-1,1)
    c = R//u**m
    assert c and c*u**m==R
    assert all(j>=0 for j,e in r.K_form(Z-b*ki**2*R))
    return (N,L-P.of(ki*b*R),t),c


def lower_regular(a):
    p,sh,rows,sol,F = lower(a)
    cut = {key:ZERO for key in UPPER}
    if a==1:
        # Re-solve only order 4 after the old r3 deletion, in 19's chart.
        early = {}
        pivot(rows,EARLY[1],early,False)
        replace_input(p,cut|early)
        X,f = strip(replace_shape(sh[3],early),3)
        assert f==F and 6*f==m279('FullConvert','rawF')
        X = p.advance(4,X)
        term = p.terminal(X,4)
        assert not term.coeff(2,1)
        tmp = {'Q4':normal(3*om*term.coeff(3,0)), 'C42':term.coeff(1,2), 'C43':term.coeff(0,3)}
        late = {}
        pivot(tmp,LATE,late,False)
        for key,z in late.items():
            quotient(normal(z-sol[key]),F)
        assert normal(30*subst(slot(tmp['C42'],0),late))==m279('FullConvert','rawD')
        replace_input(p,late)
        X,J = strip(replace_shape(X,late),4)
        assert normal(12*J)==m279('FullConvert','rawJ')
        return p,X,early|late
    replace_input(p,cut|sol)
    return p,replace_shape(sh[4],sol),sol


def frame(Y,m,kind):
    """At degree m extract the orthonormal, metric or metric-dual components."""
    N,L,t = [f.p.get(m,ZERO) for f in Y]
    if kind=='orth':
        return N,L,t
    if kind=='metric':
        return normal(k*N),normal(ki*(L-b*N)),t
    assert kind=='dual'
    return normal(ki*(N+b*L)),normal(k*L),t


def factors(p,X,metric,pruned):
    """Yield signed products for positive T,X,d,f of X313. The arguments of
    each factor are its name, homogeneous degree and actual scalar polynomial.
    """
    mk = 'metric' if metric else 'orth'
    dk = 'dual' if metric else 'orth'
    V = {m:frame(X,m,mk) for m in range(1,5)}
    vel = p.W(X)
    W = {m:frame(vel,m,dk) for m in range(1,6)}
    F = {m:frame(p.Xl(X),m,mk) for m in range(5)}
    sb = p.density*p.radial
    sj = p.density*p.angular
    sg = p.density*p.longitudinal
    def src(n,m,z):
        return [(n,m,z.p.get(m,ZERO))]
    comp = 'xyt' if metric else 'NLt'
    def f(t,j,i,der=''):
        z = {'V':V,'W':W,'F':F}[t][j][i%3]
        if der: z=z.derivative(IX[der])
        return (('d'+der+'.' if der else '') + t + str(j) + '.' + comp[i%3],j-int(bool(der)),z)
    yield 'T',1,src('qSB3',5,r.q*sb.part(3))
    if not pruned:
        yield 'X',-1,src('SG5',5,sg)
    if not pruned or p.a==1:
        yield 'd',1,src('S4',4,p.density)
        yield 'f',1,src('RSB4',4,sb.R())
        yield 'f',-6,src('SJ4',4,sj)
    for i in range(1,5):
        for l in range(3):
            yield 'T',i-5,[f('W',i,l),f('V',5-i,l)]
            yield 'X',1,[f('W',i,l),f('F',5-i,l)]
        for j in range(1,min(5,7-i)):
            for l in range(3):
                yield 'd',-1,[f('V',i,l-2,'u'),f('V',j,l-1,'v'),f('F',6-i-j,l)]
                yield 'd',1,[f('V',i,l-1,'u'),f('V',j,l-2,'v'),f('F',6-i-j,l)]
    yield 'X',1,[f('W',5,2)]
    for i in range(2,6):
        for l in range(3):
            yield 'f',1,[f('W',i,l,'u'),f('V',6-i,l,'v')]
            yield 'f',-1,[f('W',i,l,'v'),f('V',6-i,l,'u')]


def key_string(n,i,j,e):
    return f'{n}[{i},{j},{e}]'


def split_one(n,m,f,metric=True):
    """Metric slots in K, orthonormal slots in k, both ordered like the generator."""
    powers = defaultdict(dict)
    for mon,c in f.to_dict().items():
        i = int(mon[IX['v']])
        assert i+mon[IX['u']]==m
        p,e = int(mon[IX['k']]-mon[IX['ki']]),int(mon[IX['b']])
        if metric:
            assert p%2==0
            p //= 2
        t = list(mon)
        for key in ('b','k','ki','u','v'):
            t[IX[key]] = 0
        assert tuple(t) not in powers[i,p,e]
        powers[i,p,e][tuple(t)] = c
    return [(i,j,e,key_string(n,i,j,e),r.ctx.from_dict(t)) for (i,j,e),t in powers.items()]


def collect(p,X,weights,metric=True,pruned=True):
    """Select all products by support, before multiplying profile polynomials.
    weights=None requests all slots. Inputs ordered deterministically by first use.
    """
    lookup,entries = {},{}
    out = defaultdict(list)
    counts = defaultdict(int)
    for h,c,fs in factors(p,X,metric,pruned):
        args = []
        for n,m,f in fs:
            if n not in lookup:
                lookup[n] = (m,f)
                entries[n] = split_one(n,m,f,metric)
            else:
                assert lookup[n]==(m,f)
            args.append(entries[n])
        for factors0 in product(*args):
            counts['visited'] += 1
            i,j,e = (sum(x[t] for x in factors0) for t in range(3))
            if not metric:
                assert j%2==0
                j //= 2
            assert e<=3
            dests = [(j,ONE)] if e<2 else [(j,-ONE),(j+1,2*A),(j+2,-ONE)]
            hit = False
            for index,mul in dests:
                key = (h,i,index,e%2)
                if weights is None or key in weights:
                    hit = True
                    out[key].append((c*mul,tuple((x[3],x[4]) for x in factors0)))
                    counts['summands'] += 1
            counts['kept'] += int(hit)
    return dict(out),dict(counts)


def read_products(text, idx):
    pat = rf'^def prods{idx} : List \(List CPoly\) := \[\n  (.*?)\]$'
    m = re.search(pat,text,re.M|re.S)
    assert m, idx
    out = []
    for t in m[1].split(',\n  '):
        assert t[0]=='[' and t[-1]==']'
        fac = t[1:-1].split(', fac')
        out.append((read_terms(fac[0],ORDER[:6]),tuple(map(int,fac[1:]))))
    return out


class Data:
    def __init__(self):
        self.fids = {}
        self.factors = []
        self.provenance = defaultdict(set)
        self.used = defaultdict(int)

    def number(self,n,z):
        key = str(z)
        if key not in self.fids:
            self.fids[key] = len(self.fids)
            self.factors.append((pack(z)[0],z))
        fid = self.fids[key]
        self.provenance[fid].add(n)
        self.used[fid] += 1
        return fid

    def rows(self,items):
        rows = []
        acc = ZERO
        for c,xs in items:
            ids = tuple(self.number(n,x) for n,x in xs)
            den = prod(self.factors[i][0] for i in ids)
            acc += c*prod([x for n,x in xs],start=ONE)
            rows.append((den,c,ids))
        value = normal(acc)
        scale = lcm(pack(value)[0],*(den for den,_,_ in rows))
        return scale,value,[(c*(scale//den),ids) for den,c,ids in rows]


def audit(name):
    module,target,a,nfac = MC[name]
    src = (M279DIR/f'Projected{module}.lean').read_text()
    D = int(re.search(r'^def D : ℕ := nat_lit (\d+)$',src,re.M)[1])
    p,X,sol = lower_regular(a)
    w = ad.as_metric(ad.weights(name))
    items,stats = collect(p,X,w)
    data = Data()
    print(name,module,'scale',D,'slots',len(items),stats)
    out = ['# slot index, h, v exponent, K exponent, b exponent, scale, summands, terms']
    labels = re.findall(r'(\d+):([TXdf])(\d)([+-]\d+)([01])',src.split('. -/')[0])
    assert len(labels)==len(items)
    acc = ZERO
    matches = {}
    for idx,key in enumerate(sorted(items)):
        assert labels[idx]==(str(idx),key[0],str(key[1]),f'{key[2]:+d}',str(key[3]))
        ds,val,rows = data.rows(items[key])
        matches[key] = val
        expected = read_products(src,idx)
        if rows != expected:
            for n,(s,t) in enumerate(zip(rows,expected)):
                if s!=t:
                    print('first different product at',idx,key,n,s,t)
                    break
            raise ValueError(f'Product list {idx}, lengths {len(rows)}, {len(expected)}')
        assert ds*val == decode(src,f'slot{idx}',ORDER[:6]), idx
        assert D*w[key] == ds*decode(src,f'wt{idx}',ORDER[:6]), idx
        acc += val*w[key]
        out.append(f'{idx}\t{key[0]}\t{key[1]}\t{key[2]}\t{key[3]}\t{ds}\t{len(rows)}\t{len(val)}')
    assert len(data.factors)==nfac and len(re.findall(r'^def fac\d+ :',src,re.M))==nfac
    assert (len(re.findall(r'^def slot\d+ :',src,re.M)) ==
            len(re.findall(r'^def wt\d+ :',src,re.M)) ==
            len(re.findall(r'^def prods\d+ :',src,re.M)) == len(items))
    assert normal(D*acc)==decode(src,target,ORDER[:6])
    # Each retained scalar through degree 4 comes directly from Pressure with the
    # erased profiles and poles described above. Compare to all weighted residuals.
    raw = ad.split_forcing(ad.forcing(p,X))
    for (h,i,j,e),wt in ad.weights(name).items():
        metric,scale = ad.CONVERSION[h]
        want = normal(scale*raw.get((h,i,j,e),ZERO))
        assert want==matches.get((metric,i,j,e),ZERO), (h,i,j,e)
    print('  lower residuals, weights, scaled slots, products in order, total match;',
          sum(bool(z) for z in matches.values()),'nonzero slots')
    out.extend(['', '# fac index, scale, occurrences, then ALL source slots [v exponent,K exponent,b exponent]',
                '# At pt1, eval(fac i) = scale times each listed coefficient. See NL1b.md.'])
    for idx,(den,z) in enumerate(data.factors):
        assert den*z == decode(src,f'fac{idx}',ORDER[:6]), idx
        out.append(f'{idx}\t{den}\t{data.used[idx]}\t'+' '.join(sorted(data.provenance[idx])))
    print(' ',nfac,'factors',sum(len(t) for t in data.provenance.values()),'distinct named slots,',
          sum(data.used.values()),'uses,',sum(len(t)>1 for t in data.provenance.values()),'with aliases')
    (HERE/f'factors_{name}.txt').write_text('\n'.join(out)+'\n')


if __name__ == '__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        for nm in MC:
            audit(nm)
        print('PASS. M279 factors traced to 19 through degree four, exact arithmetic throughout.')
    except Exception:
        traceback.print_exc()
        sys.exit(3)
