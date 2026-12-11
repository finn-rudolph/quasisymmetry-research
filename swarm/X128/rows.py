"""Exact identities and ordinary Euler-jet rows for the germ pole fan."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / 'swarm/M146/attach/rows'
sys.path.insert(0, str(ROOT / 'swarm/X116'))
import field_faces as ff

PARAM = ff.CONST
SOURCE = ff.SOURCE + [p+str(j) for p in 'rs' for j in range(2,7)]
CTX, v = ff.variables(SOURCE)
HALF = fmpq(1,2)
N = 5
NAMES = ['t','x','x1'] + [p+str(j) for p in 'lp' for j in range(N+1)] + PARAM
J, y = ff.variables(NAMES)
CNAMES = ['m','b','q','X','L','P'] + PARAM
C = fmpq_mpoly_ctx.get(tuple(CNAMES))

def read(file, name, ctx):
    body = re.search(r'^poly '+name+r' = (.*);$', (DATA/file).read_text(), re.M)[1]
    return fmpq_mpoly(body, ctx)

def normalize(f):
    terms = defaultdict(fmpq)
    for e, cf in f.terms():
        e = list(map(int,e))
        for i in range(3):
            ex = e[i]-e[7+i]
            e[i], e[7+i] = max(0,ex), max(0,-ex)
        terms[tuple(e)] += cf
    return CTX.from_dict(dict(terms))

@lru_cache(None)
def source_rows():
    fd = ff.field()   # Includes exact comparison against the seven Lean field tables.
    t,c,d,u,w,dl = [v[n] for n in 't c d u v dl'.split()]
    A,E = [p.compose(*CTX.gens()[:len(ff.SOURCE)],ctx=CTX) for p in (fd['A'],fd['D_e'])]
    r,s = v['r2'],v['s2']
    args = list(CTX.gens())
    args[SOURCE.index('e')] = (r-s)*HALF
    F = (r+s)*HALF-A.compose(*args,ctx=CTX)
    G = (v['r3']-u*r-v['s3']+w*s)*HALF-E.compose(*args,ctx=CTX)
    beta = -2*((c-d)*v['ti']-64*c*d*(c-d)+20*dl*c*d*t)
    W = normalize(32*c*d*G + beta*F)
    r1,r2 = [read('rows_jet.txt',n,CTX) for n in ('R1_W12','R2_W21')]
    return {'F':normalize(t*c*d*F), 'W':W, 'A':normalize(r1+t*r2), 'B':normalize(r1-t*r2)}

def chart_rows(chart):
    t,x,ell,p,dl,h = [y[n] for n in 't x l0 p0 dl hF'.split()]
    total = x-ell*HALF
    if chart=='Z':
        c = total*HALF + p/4 - dl*t/8
    elif chart=='C':
        c = p
    elif chart=='D':
        c = total-p
    else:
        raise ValueError(chart)
    d = total-c
    z = 2*(c-d)+dl*t*HALF
    sigma = dl*t + 2*(c-d)
    slope = h-x*x-dl*t*z*HALF
    rates = {'t':-ell*t, 'x':slope}
    for k in 'lp':
        for j in range(N):
            rates[k+str(j)] = -HALF*ell*y[k+str(j+1)]
    def deriv(f):
        for n in ['x1', 'l'+str(N),'p'+str(N)]:
            assert not f.derivative(NAMES.index(n))
        return sum((vel*f.derivative(NAMES.index(n)) for n,vel in rates.items()), J.constant(0))
    # c*r_j and d*s_j by the covariant recurrence, including u and v at j=1.
    sub = {n:y[n] for n in PARAM}
    sub.update(t=t,c=c,d=d,a=x-HALF*dl*t)
    for base,sign,rn,un in ((c,-1,'r','u'),(d,1,'s','v')):
        f = base
        for j in range(1,N+1):
            f = deriv(f)+sign*sigma*f
            sub[un if j==1 else rn+str(j)] = f
    result = {'S':-ell*y['x1']*HALF-slope} if chart=='Z' else {}
    clearing = {}
    for name,src in source_rows().items():
        if chart!='Z' and name=='A':
            continue
        # Move every denominator from a jet onto its underlying base. This
        # cancellation takes place before c,d are replaced by chart expressions.
        terms = []
        for e,cf in src.terms():
            ds = dict(zip(SOURCE,map(int,e)))
            for n,i in zip('tcd',ff.INVERSE):
                ds[n] -= ds.pop(i)
            ds['c'] -= ds['u'] + sum(ds['r'+str(j)] for j in range(2,7))
            ds['d'] -= ds['v'] + sum(ds['s'+str(j)] for j in range(2,7))
            assert all(not power or n in sub for n,power in ds.items())
            terms.append((ds,cf))
        den = {k:max(0,-min(e[k] for e,cf in terms)) for k in 'tcd'}
        clearing[name] = den
        names = list(sub)
        context = fmpq_mpoly_ctx.get(tuple(names))
        P = context.from_dict({tuple(e[k]+den.get(k,0) for k in names):cf for e,cf in terms})
        assert len(P)==len(terms)
        result[name] = P.compose(*sub.values(),ctx=J)
    return result, clearing

@lru_cache(None)
def groups(chart):
    """Affine pole bound (x degree, ell degree, p degree, -2*t degree).
    Preserve every nonempty group including groups with zero boundary."""
    rows,_ = chart_rows(chart)
    ans = {}
    for name,row in rows.items():
        tab = defaultdict(lambda:defaultdict(fmpq))
        for e,cf in row.terms():
            deg = dict(zip(NAMES,map(int,e)))
            d = [sum(deg[k+str(j)] for j in range(N+1)) for k in 'lp']
            idx = [sum(j*deg[k+str(j)] for j in range(N+1)) for k in 'lp']
            m = deg['x1']
            key = (deg['x']+m, *d, -2*deg['t'])
            ex = (m,*idx,*key[:3],*(deg[k] for k in PARAM))
            tab[key][ex] += cf * (-1)**(m+sum(idx))
        ans[name] = {k:C.from_dict(dict(terms)) for k,terms in tab.items()}
    return ans

if __name__=='__main__':
    for chart in sys.argv[1:] or 'ZCD':
        rs, den = chart_rows(chart)
        print(chart,'clearing',den)
        print(chart,'monomials / groups',[(n,len(p),len(groups(chart)[n])) for n,p in rs.items()])
