"""Direct test of the specified basis. Run with swarm/sw run X251 swarm/X251/pilot.py"""
import json
import sys
import traceback
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_mpoly, nmod_mat

sys.path.insert(0, 'swarm/X153')
from compact import Chart

REST = [(0,0,0,15,0), (0,0,0,13,1), (0,15,0,0,0), (0,14,1,0,0),
        (15,0,0,0,0), (14,1,0,0,0), (14,0,0,1,0), (13,2,0,0,0)]


def forms():
    # Source calculation as in X153/directions.py, avoiding imports of unrelated tests.
    ch = Chart(None)
    names = 'x u v a b s'.split()
    ctx = fmpq_mpoly_ctx.get('x p t a b s'.split())
    x,u,v,a,b,s = ctx.gens()
    def principal(f):
        f = f.subs({'c':0,'m':0,'z':0})
        assert all(n in names or d<=0 for n,d in zip(ch.names, f.degrees()))
        env = dict(zip(names, ctx.gens()))
        return f.compose(*(env.get(n, ctx.constant(1)) for n in ch.names))
    D = [2*principal(ch.field[n]) for n in names]
    h = 2*principal(ch.R)
    assert h == 2*fmpq_mpoly(json.loads(Path('swarm/X151/principal_rows.txt').read_text())['Q3'],ctx)
    assert D == [2*x**2, 2*(a*u-b*v), 2*(a*v+b*u), -4*a*a+x*(u+a)+4*u*a, 2*s,
                 -8*a*s-5*x*x*v-5*x*x*b-9*x*u*b-13*x*v*a-12*x*a*b-5*x*s-20*u*a*b-4*u*s+4*v*b*b]
    print("X153 field and doubled quartic match")
    def cut(f):
        return f.compose(x,u,v,a,x+v,s)
    for d in range(4,14):
        row = cut(h)
        if d == 4:
            # Chain rule correction for b=x+v.
            deriv = sum(row.derivative(j)*cut(q) for j,q in enumerate(D))
            correction = cut(h.derivative(4)*(D[4]-D[0]-D[2]))
            assert correction
        if d == 5:
            assert row == deriv + correction
            print('first jet chain rule, nontrivial correction',len(correction),'terms')
        assert all(c.denominator==1 and m[4]==0 and sum(m)+m[5]==d for m,c in row.to_dict().items())
        yield {tuple(map(int,m[:4]+m[5:])): int(c) for m,c in row.to_dict().items()}
        if d<13:
            h = sum(q*h.derivative(j) for j,q in enumerate(D))


def mons(n,k=4):
    if k:
        for t in range(n+1):
            for m in mons(n-t,k-1):
                yield (t,*m)
    elif n%2==0:
        yield (n//2,)


def times(f,m):
    return {tuple(a+b for a,b in zip(m,e)):v for e,v in f.items()}


def test():
    rows = list(forms())
    cols6 = sorted((e for e in mons(6) if e[-1]>=2), key=lambda e:-e[-1])
    block = [times(rows[0], e[:4]+(e[-1]-2,)) for e in cols6]
    assert len(block)==11
    for j,e in enumerate(cols6):
        assert block[j][e]==8 and all(c not in block[j] for c in cols6[:j])
    print('weight 6 block upper triangular, 11 diagonal entries 8')
    allcols = list(mons(15))
    cols = [e for e in allcols if e not in REST]
    idx = {e:j for j,e in enumerate(cols)}
    assert len(allcols)==2160 and len(cols)==2152
    print('jet supports',list(map(len,rows)))
    multiples = [times(f,m) for d,f in enumerate(rows,4) for m in mons(15-d)]
    print('before deleting 8 columns:',len(multiples),'x',len(allcols), sum(map(len,multiples)), 'terms')
    for p in (65521,31):
        M = nmod_mat(len(multiples),len(cols),p)
        for i,f in enumerate(multiples):
            for m,v in f.items():
                if m in idx:
                    M[i,idx[m]]=v%p
        r = M.rank()
        print('prime',p,'rank after deleting REST',r,flush=True)
        assert r==len(cols)


if __name__=='__main__':
    try:
        test()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
