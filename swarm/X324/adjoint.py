"""Finite adjoint in *Lean's orthonormal coordinates*, generated from beforeFree.

The independent variables are the four actual lower residuals E=euler, G=longResidual,
J=jacResidual, C=terminal (already divided by 6), evaluated on shape d 4.
Internal indices use k, external ones K. No coefficient from X312, X313 or M279
enters the construction. The comparison with X313 is only at the end.
"""
from collections import defaultdict
from functools import lru_cache
import math
import sys
import traceback

from brief import lean_rows as r
from brief.lean_rows import A, b, k, ki, om, g, ZERO, ONE, IX, normal, Dc
from emit_values import pack, HERE

NAMES = 'EGJC'
CONVERSION = {'E':('T',-1), 'G':('X',1), 'J':('d',-1), 'C':('f',6)}
DIM = dict(E=5,G=5,J=4,C=4,N=5,L=5,t=5,c=4,u=5,v=5,Q=0)
# u,v denote the two velocity increments G_N,G_L below.
LEVELS = 'QcuvLNt'
K = k**2
sigma = b*ki**2
I = g['I2']


def scalars(z):
    """Terms c * k^p b^e with c constant on the arc, z fully reduced."""
    terms = defaultdict(dict)
    for m,c in normal(z*ONE).to_dict().items():
        p,e = m[IX['k']]-m[IX['ki']],m[IX['b']]
        t = list(m)
        t[IX['k']] = t[IX['ki']] = t[IX['b']] = 0
        assert e <= 1 and tuple(t) not in terms[p,e]
        terms[p,e][tuple(t)] = c
    return tuple((p,e,r.ctx.from_dict(t)) for (p,e), t in sorted(terms.items()))


def leading(a):
    """Leading W_{Nu},W_{Nv},W_{Lu},W_{Lv} from Pressure.Xl,W."""
    n = a*om
    tau = I + (1-a)*A*om - om*ki**2
    return tuple(map(normal, (Dc(ki)-tau*k*sigma, -tau*k-n*ki,
                              Dc(normal(k*sigma))+tau*ki+n*k, Dc(k)-n*k*sigma)))


@lru_cache(maxsize=None)
def edges(a,h,i):
    """Terms of the forward scalar equation h_i = sum z * (D^d of g_j).
    c_i is the undivided pre-free curl. Retain the output odd internal k powers.
    """
    assert 0 <= i <= DIM[h]
    n = a*om
    tau = I + (1-a)*A*om - om*ki**2
    es = []
    def add(f,j,z=ONE,derivative=False):
        if z and 0<=j<=DIM[f]:
            es.append((f,j,scalars(z),derivative))
    def rot(f,z):
        add(f,i+1,z*(i+1))
        add(f,i-1,-z*(DIM[f]+1-i))
    if h=='Q':
        add('c',0,4*n/6)
        add('c',1,ONE/6,True)
        add('c',1,(n-om)*sigma/3)
    elif h=='c':
        # skew(delta W, leading) + skew(W_1, delta shape)
        A1,A2,B1,B2 = leading(a)
        add('C',i,6)
        add('v',i,k*(5-i))
        add('v',i+1,-k*sigma*(i+1))
        add('u',i+1,-ki*(i+1))
        add('N',i+1,A1*(i+1))
        add('N',i,-A2*(5-i))
        add('L',i+1,B1*(i+1))
        add('L',i,-B2*(5-i))
        add('t',i+1,-(i+1))
    elif h=='u':
        add('N',i,ONE,True)
        rot('N',n)
        add('t',i,k)
        add('L',i,-tau)
    elif h=='v':
        add('L',i,ONE,True)
        rot('L',n)
        add('N',i,tau)
    elif h=='L':
        if i:
            add('J',i-1,-k/i)
            add('N',i-1,-K*(6-i)/i)
            add('N',i,b)
    elif h=='N':
        add('G',i,ki/2)
        add('t',i,ki,True)
        rot('t',ki*n/2)
    elif h=='t':
        add('E',i,-ONE/5)
    else:
        raise KeyError(h)
    return tuple(es)


def kmul_pull(p,e,r0,s,z):
    """Pull [k^p b^e] back through multiplication by z k^r0 b^s."""
    if not s:
        yield p-r0,e,z
    elif e:
        yield p-r0,0,z
    else:
        yield p-r0,1,-z
        yield p-r0-2,1,2*A*z
        yield p-r0-4,1,-z


def diff_pull(p,e,z):
    if e:
        yield p+2,0,(p+2)*om*z
    else:
        yield p+2,1,-(p+2)*om*z
        yield p,1,2*(p+1)*A*om*z
        yield p-2,1,-p*om*z


def seeds(name):
    """Q means Pressure.Q, c_i/6 means the pre-free column for i >= 2."""
    if name == 'H':
        return [('Q',0,-2,0,ONE)]
    if name == 'L':
        return [('Q',0,0,0,ONE), ('c',2,0,0,-2*om/6),
                ('c',2,1,0,4*A*om/18), ('c',2,2,0,8*(3*A*A+1)*om/18),
                ('c',3,0,1,-4*A*om/6)]
    assert name=='B'
    return [('c',2,2,0,ONE/6), ('c',2,4,0,-(5*A*A+1)/6)]


def pull(a,targets,trace=None):
    """Propagate exact weights, using the full preimage at each edge."""
    d = {h:defaultdict(lambda:ZERO) for h in LEVELS+NAMES}
    for h,i,j,e,z in targets:
        d[h][i,2*j,e] += z
    for h in LEVELS:
        if trace is not None:
            trace[h] = {key:z for key,z in d[h].items() if z}
        for (i,p,e),v in d[h].items():
            if not v: continue
            assert p % 2 == (h in 'uvNL')
            for g0,j,fac,der in edges(a,h,i):
                for q,s,c in fac:
                    for m,t,z in kmul_pull(p,e,q,s,v*c):
                        if der:
                            for l,b0,zz in diff_pull(m,t,z):
                                d[g0][j,l,b0] += zz
                        else:
                            d[g0][j,m,t] += z
    out = {}
    for h in NAMES:
        for (i,p,e),z in d[h].items():
            if z:
                assert p%2==0 and set(r.variables(z)) <= {'A','om','I2'}
                out[h,i,p//2,e] = z
    return out


def weights(name,trace=None):
    return pull(2 if name=='B' else 1,seeds(name),trace)


def as_metric(tab):
    """Translate E,G,J,C to X313's T,X,d,f before comparing."""
    return {(CONVERSION[h][0],i,j,e): z/CONVERSION[h][1] for (h,i,j,e),z in tab.items()}


def split(f, degree):
    """A homogeneous disk polynomial in monomials u^(degree-i)v^i K^j b^e."""
    pieces = defaultdict(dict)
    for m,c in f.to_dict().items():
        i = m[IX['v']]
        assert m[IX['u']]+i == degree
        p,e = m[IX['k']]-m[IX['ki']],m[IX['b']]
        assert p%2==0 and e<=1
        t = list(m)
        for key in ('b','k','ki','u','v'):
            t[IX[key]] = 0
        assert tuple(t) not in pieces[i,p//2,e]
        pieces[i,p//2,e][tuple(t)] = c
    return {key:r.ctx.from_dict(t) for key,t in pieces.items()}


def forcing(p,X):
    """The actual lower evaluations, with C already divided by six."""
    return {h:f.p.get(DIM[h],ZERO) for h,f in
            zip(NAMES,(p.euler(X),p.longResidual(X),p.jacResidual(X),p.terminal(X,5)))}


def split_forcing(forces):
    return {(h,*key):z for h,f in forces.items() for key,z in split(f,DIM[h]).items()}


def contract(tab,slots):
    return normal(sum((z*slots.get(key,ZERO) for key,z in tab.items()),ZERO))


def lift_metric(p,z):
    """Convert X312.Disk elements to the local chart (K=k², B=b)."""
    out = {}
    for m,c in z.to_dict().items():
        t = [0]*len(r.names)
        for label,j in p.names.items():
            if m[j]:
                entry = {'B':'b','K':'k','Ki':'ki'}.get(label,label)
                t[IX[entry]] = m[j]*(2 if label in ('K','Ki') else 1)
        assert tuple(t) not in out
        out[tuple(t)] = c
    return normal(r.ctx.from_dict(out))


def compare_stencil():
    """Only now import the previous metric implementation."""
    sys.path.insert(0,str(HERE.parent/'X313'))
    import projection
    lines = ['# Weights on E=euler[5], G=long[5], J=jac[4], C=terminal(5)[4].',
             '# K=k^2; b=k Dk / om. I2=I₂. Rational multipliers, no global scale.',
             '# Test  input   i(v)  j(K)  e(b)   weight']
    for name in 'HLB':
        trace = {}
        tab = weights(name,trace)
        assert not any(h=='G' and j==e==0 for h,i,j,e in tab)
        # No dependence on an extra function in the u^5 binormal slot.
        assert not any(i==0 for i,p,e in trace['L'])
        p = projection.Disk(2 if name=='B' else 1)
        compare = {key:lift_metric(p,z) for key,z in projection.stencil(p,name).items()}
        assert as_metric(tab) == compare
        print(name,'stencil',len(tab),'match X313, components',*(sum(k[0]==h for k in tab) for h in NAMES))
        print('  pullback sizes',*(f'{h}={len(t)}' for h,t in trace.items()))
        print('  terms',sum(map(len,tab.values())), 'common scale',
              math.lcm(*(pack(z)[0] for z in tab.values())))
        for (h,i,j,e),z in sorted(tab.items(),key=lambda x:(NAMES.index(x[0][0]),*x[0][1:])):
            lines.append(f'{name}       {h}       {i}     {int(j):+2}    {e}      {z}')
    (HERE/'weights.txt').write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        compare_stencil()
        print('PASS. Orthogonal-frame adjoint vs metric weights, every input.')
    except Exception:
        traceback.print_exc()
        sys.exit(3)
