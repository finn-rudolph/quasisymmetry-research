"""Referee check from M23, in k,k',P,T jets. Exact throughout.
Run from root with SW_MEM_GB=2 swarm/sw run X153 swarm/X153/review/rows_check.py.
"""
import sys
from pathlib import Path
import re
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx
sys.path[:0] = ['swarm/M23', 'swarm/X151']
from engine_p import EngineP
from speed import raw
from pole7 import build
from polar import derive


class Streamed(EngineP):
    """Same reconstruction, convolution before multiplication in the Jacobian."""
    def reconstruct(self, n):
        if n<4:
            return super().reconstruct(n)
        V = self.V
        Z = self.red(self.q*self.bS[n-2] -
                     sum(i*self.dot(self.D(n-i),V[i]) for i in range(1,n)))/n
        X = 2*self.dphi(Z)+self.nu*self.T(Z)+self.iota[2]*self.q*self.T(V[2][2])
        X += sum(self.dot(self.D(i),self.F(n-i)) for i in range(1,n))
        X = self.red(self.a*(X-self.GS[n]))/2
        target = self.S[n-1] - self.d*X.derivative('u') + self.b*X.derivative('v')
        for i in range(1,n):
            for j in range(1,n):
                k = n+1-i-j
                if not 0<=k<n:
                    continue
                left = [f.derivative('u') for f in V[i]]
                right = [f.derivative('v') for f in V[j]]
                for l in range(3):
                    target -= self.F(k)[l]*(left[l-2]*right[l-1]-left[l-1]*right[l-2])
        Y = self.red(self.d*self.red(target).integral(self.idx['v']))
        return [X,Y,Z]


def independent_rows():
    # EngineP starts from k,k', eliminates k'' by Riccati. Complete E5
    # in degree 3. T on cubics has minimal polynomial (t^2+1)(t^2+9).
    e = Streamed(9)
    e.setB()
    g, q, S = e.g, e.q, e.S
    force = e.red(g['pp']*S[3] + g['pp2']*q*S[1] - g['j2']*q*e.T(e.beta[1]))
    b3 = e.red(-e.nui*(10*e.T(force)+e.T(e.T(e.T(force))))/9)
    assert not e.red(e.nu*e.T(b3)-force)
    e.bS[3] = e.red(b3 + S[1]*e.beta[2] + S[2]*e.beta[1])
    e.IS[5] = e.red(q*g['I2']*S[3] + q*q*g['I4']*S[1])
    e.first_order()
    assert not e.terminal(2)
    F = {}
    for i in range(2, 5):
        c, F[f'Q{i}'] = e.level(i)
        for j in range(2, i):
            F[f'C{i}{j}'] = c[j]
        print('M23', i, {name:len(f) for name,f in F.items()}, flush=True)

    r, cmp = raw(4)
    mp = dict(r.g, k0=r.k, L=r.ki, k1=r.k*(r.g['P0']-r.g['x']), nui=r.ni)
    def sub(f):
        assert not f.derivative(e.idx['u']) and not f.derivative(e.idx['v'])
        return r.red(f.compose(*(mp[v] for v in e.names)))
    assert sub(e.dphi(-e.nu*e.sig)) == r.g['x']**2+r.nu**2*(1-r.ki**4)+2*r.nu*r.g['T0']*r.ki**2
    assert set(F) == set(cmp)-{'H'}
    for name in F:
        F[name] = sub(F[name])
        assert F[name] == cmp[name]
        print(name, len(F[name]), 'exact match after k substitution')
    return r, F


def diff(r, f):
    g = r.g
    x,p,t,k,l,n = (g[y] for y in 'x P0 T0 k ki nu'.split())
    result = (p-x)*(k*f.derivative('k')-l*f.derivative('ki'))
    result += (x*x+n*n*(1-l**4)+2*n*l*l*t)*f.derivative('x')
    for u in 'PT':
        assert not f.derivative(u+'12')
        for i in range(12):
            result += g[u+str(i+1)]*f.derivative(u+str(i))
    return r.red(result)


def necessary(r, F):
    """Rebuild the C and M subtractions using a direct jet reduction,
    and use just the indicated polynomial multipliers from drop43."""
    Q = F['Q2']
    g = r.g
    x,p,t,k,l,n,h,I = (g[y] for y in 'x P0 T0 k ki nu ni I2'.split())
    D = lambda f: diff(r,f)
    dQ, ddQ = D(Q), D(D(Q))
    C = r.red(F['C32']-k*k*h*(ddQ+x*dQ-5*(x*x+n*n)*Q)/8)
    M = r.red(F['Q3']+2*x*h*(D(F['C32'])-2*p*F['C32'])
              -(l*l+3*h*h*k*k*x*x-14*h*t-6*h*I+2*k*k)*ddQ/4)
    # Replace a P_j in a monomial by P_j - D^(j-1)(3Q/2k^2).
    changes = [r.red(-3*l*l*Q/2)]
    for _ in range(2):
        changes.append(D(changes[-1]))

    def clean(f, start):
        for power in range(int(f.degrees()[r.idx['k']]), start-1, -1):
            for j in (3,2,1):
                while True:
                    quot = {m:c for m,c in f.to_dict().items()
                            if m[r.idx['k']]==power and m[r.idx[f'P{j}']]}
                    if not quot:
                        break
                    mult,rem = divmod(r.ctx.from_dict(quot),g[f'P{j}'])
                    assert not rem
                    f = r.red(f+mult*changes[j-1])
        return f

    M = clean(M,4)
    v = -l*l*(10*x+16*p/3)+h*h*x*(4*g['b02']+2*g['pp'])
    v += h*(80*x*t/3+8*I*(p+x)+16*(p*t-g['T1'])+2*g['b11'])
    M = clean(r.red(M-3*v*dQ/8-(14*l**4*n-16*l*l*t-4*l*l*I-2*n)*C),2)
    base = dict(Q=Q,C=C,M=M)
    N = F['C43']
    for line in Path('swarm/X151/drop43.txt').read_text().splitlines():
        if line.startswith('jet '):
            _,count,coef = line.split(' ',2)
            name = 'Q'
        elif re.match(r'^[QCM]1* ',line):
            word,coef = line.split(' ',1)
            name, count = word[0],len(word)-1
        else:
            continue
        f = base[name]
        for i in range(int(count)):
            f = D(f)
        N -= f*fmpq_mpoly(coef,r.ctx)
    base['N'] = r.red(N)
    _,cmp = build()
    for name,f in base.items():
        assert f == cmp[name], name
        assert not f.derivative('pi')
    print('independent differential reductions match Q C M N',flush=True)
    return base


def polar(r,F):
    # Solve Q2 and C32 successively on unconstrained angular jets,
    # taking all derivatives on the explicit jet algebra.
    t,cmp = derive()
    g = t.g
    x,p,T,k,l,n,a,b,G,gi = (g[j] for j in 'x p T k ki nu a b G gi'.split())
    table = dict(k=k*(p-x),ki=l*(x-p), G=2*a*G,gi=-2*a*gi,
                 x=x*x+n*n*(1-l**4)+2*n*l*l*T,
                 p=a*p-b*T, T=b*p+a*T, a=g['u1'], b=g['b1'])
    table.update({f'b{i}':g[f'b{i+1}'] for i in range(1,6)})
    def D(f):
        assert not f.derivative('u1') and not f.derivative('b6')
        return t.red(sum((f.derivative(nm)*df for nm,df in table.items()),t.zero))
    def pull(f):
        mp = dict(g)
        for name,z in [('P',p),('T',T)]:
            last=max(i for i in range(13) if f.degrees()[r.idx[name+str(i)]]>0)
            for i in range(last+1):
                if i:
                    z=D(z)
                mp[name+str(i)]=z
        assert all(h in mp or d<=0 for h,d in zip(r.names,f.degrees()))
        return t.red(f.compose(*(mp.get(h,t.zero) for h in r.names)))
    Q = pull(F['Q2'])
    assert Q.derivative('u1')==8*G/3
    table['a'] = t.red(-3*gi*Q.subs(dict(u1=0))/8)
    C = pull(F['C32'])
    assert C.derivative('b2')==-G
    table['b1'] = t.red(gi*C.subs(dict(b2=0)))
    assert all(not table['b1'].derivative('b'+str(i)) for i in range(2,7))
    R = pull(F['Q3'])
    assert not pull(F['C32']) and not pull(F['Q2'])
    assert (table['a'],table['b1'],R)==(cmp['A'],cmp['B'],cmp['R'])
    print('polar pivots and full field incl Q3 match',flush=True)
    return t,dict(A=table['a'],B=table['b1'],R=R)


if __name__ == '__main__':
    r,F=independent_rows()
    polar(r,F)
    necessary(r,F)
