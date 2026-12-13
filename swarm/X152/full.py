"""Logarithmic R=1 using the four reduced rows before speed elimination."""
from transfer import raw, reduced, lower, group, delta, fmpq
from slowjet import Slow, reduce


def build():
    r, rows = raw()
    U = reduced(r,rows)
    U['N'] = lower(r,U,rows['C43'])
    return r,U


def transport(r,U):
    wt=dict(k=1,L=-1,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
    for i in range(10):
        wt['T'+str(i)] = 1
    wt_hi = dict(Q=2,C=3,M=2,N=4)
    T = Slow(1,None,2)
    J,n,H,p,S = T.J,T.n,T.H,T.P,T.S
    y = T.Z
    base = dict(X=-n*S,k=T.one,L=T.one)
    for s in 'b11 c21 b20 c30'.split():
        base[s]=T.env[s]
    for s in 'a b c d a3 b3 c3 d3'.split():
        den = T.ow[s]-wt[s]
        base[s] = T.env[s]//(H**den)
    xp = T.red(p-n*S)
    for i in range(10):
        base['P'+str(i)] = xp
        base['T'+str(i)] = y
        xp = T.D(xp)
        y = T.red(T.D(y)+p*y)
    table = {}
    r.rules.insert(0,r.g['J']**2+1)
    for f in U.values():
        for s in r.g.keys()-T.g.keys()-base.keys():
            assert f.degrees()[r.idx[s]]<=0
    for k,f in U.items():
        parts = group(r,f,wt)
        b = wt_hi[k]
        assert max(parts)==b
        v = T.z
        for i in (0,1):
            top = parts[b-i]
            if not i:
                high = delta(r,top)
                J0 = r.g['J']
                rem = r.sub(high,X=-J0*r.n,b=-J0*r.g['a'],d=-J0*r.g['c'])
                assert not rem
            v += H**i*top.compose(*(base.get(s,T.g.get(s,T.z)) for s in r.names))
        v = T.red(v)
        assert not T.coeff(v,H=0)
        table[k] = T.coeff(v,H=1)
        print(k,'order one',len(table[k]),'terms')
    F = {(j,k):f for (j,k),f in T.cond.items()}
    F.update({(1,k):table[s] for k,s in zip(['Q2','C32','Q3','C43'],'QCMN')})
    F, sol=reduce(T,F,'t1 A B F'.split())
    for s in sol:
        print('value',s,sol[s].factor())
    rem = F[1,'Q3']
    assert len(F)==1
    t, B, b, pp, p, I = T.get('T b11 b02 pp p1 I2')
    g = t**2
    D = J*B+2*b+pp
    W = n*I
    assert sol['A'] == (4*g+2)*p-2*t*T.h*(2*D+9*g+1)
    assert sol['B'] == -T.h*((2*g-1)*D+6*g*g-4*g)/2
    assert T.red(sol['F']-2*t*sol['B']/3+4*T.h**2*rem/9)==0
    assert 2*rem == n*(t*((45*g+9)*D+106*g**2-34*g+4-36*(g+1)*W+18*pp)+6*(2*g-1)*(g+1)*p*n)
    print('First-order identities and F=2 t B/3 passed.')


if __name__=='__main__':
    try:
        transport(*build())
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)

