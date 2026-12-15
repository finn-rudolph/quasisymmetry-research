"""Companion 20 at F. Exact internal checks from the X151 rows.

Run at the root with swarm/sw run X250 swarm/X250/fast.py
See fast.md. The exponent on a row is after multiplication by z^4, z^5,
z^5, z^7 for Q,C,M,N respectively. H is the fourth spin slot.
"""
import sys
import traceback
sys.path.insert(0,'swarm/X153')
from fast_space import PolyLog, build


def low(r):
    # X153 jet rules, with free A and profiles throughout the recursion.
    n,S,X,U,V,A,t,P,Z,R,H,W,Y,J = [r.g[k] for k in
        'nu S X U V A t P Z R H W Y J'.split()]
    r.norm()
    first = r.current(A,P,t)
    assert first['N']==-32*P
    r.replace(dict(P=r.zero))

    def solve(f,pivots):
        for k,u,j in pivots:
            r.pivot_at(f,k,u,j)
        assert not any(f[k] for k in ['Ric','Q','C'])

    two = r.current(X,Z+P*W,U)
    solve(two,[('Ric','X',0),('Q','P',0),('C','U',0)])
    p = r.unlog(r.V[2],1)
    assert p==n*n+2*A*A+5*two['N']/32
    assert p.derivative(r.idx['b02'])==-3*n**2
    assert r.V[2]==Z+p*W and not r.U[2] and r.X[2]==-n*n-A*A
    assert not r.map(p,A=n*S,b02=r.g['b20']+(r.g['d']-7)/12+S*r.g['b11']) % (2*S*S+1)

    three = r.current(X+P*W,V+Y*W,R+H*W+J*W**2)
    solve(three,[('Ric','P',1),('Ric','X',0),('Q','Y',1),
                 ('Q','V',0),('C','J',1),('C','H',0)])
    # Temporarily S is the auxiliary log^2 coefficient of V4.
    four = r.current(X+P*W,V+Y*W+S*W**2,H+U*W+J*W**2)
    solve(four,[('Ric','P',1),('Ric','X',0),('Q','S',2),
                ('Q','Y',1),('Q','V',0),('C','J',1),('C','U',0)])
    for i,f in [(2,two),(3,three),(4,four)]:
        replay = r.evaluate(i)
        assert all(not r.red(replay[k]-f[k]) for k in ['Ric','Q','C','N'])
    assert r.unlog(four['N'],2)==128*p**2/5
    assert not four['N'].derivative(r.idx['W']).derivative(r.idx['W']).derivative(r.idx['W'])
    print('N1,N2 and [W^2] N4 = 128 P^2/5 verified')

    # Specialize P=0. No reality test on the profile entries is needed.
    r.rules.insert(0,2*S*S+1)
    def special(f):
        assert not f.derivative(r.idx['S'])
        return r.map(f,A=n*S,b02=r.g['b20']+(r.g['d']-7)/12+S*r.g['b11'])
    def scalar_in_t(f):
        for k in 'X V U A P Z R H W Y J'.split():
            assert not f.derivative(r.idx[k])
    slope = special(r.unlog(four['N'],1))
    scalar_in_t(slope)
    assert slope.derivative(r.idx['t']).derivative(r.idx['t'])==32*n**2/5
    scalar_in_t(special(r.unlog(three['N'],0))-32*S*n*Z/3)
    for i,slot in [(3,R),(4,H)]:
        u = special(r.U[i])
        a = r.unlog(u,1)
        scalar_in_t(a)
        assert u==slot+W*a
    print('[W] N4 leading 16 n^2 t^2/5, N3 pivot 32 A/3, L R and L H scalar in t verified')


def top(r):
    # Check the proposed top homogeneous coefficients, with R and H both
    # free. Every term of defect 3 or higher is discarded. See fast.md.
    A,R,H,t,e = [r.g[k] for k in 'A R H t Y'.split()]
    assert all(w>=0 for row in r.rows.values() for _,w in row)
    assert [m for m,w in r.rows['M'] if w==0]==[(0,0,0)]
    r.rules.insert(0,e**3)
    r.rows = {k:{(m,w):f*e**w for (m,w),f in r.rows[k].items() if w<=int(k=='M')+1}
              for k in 'QCM'}
    for l in [r.X,r.V,r.U]:
        l.extend([r.zero]*14)
    r.X[1] = A*e
    r.U[1] = t*e
    r.U[3] = R
    r.V[4] = -t*R*e
    r.U[4] = H*e
    r.V[6] = -R**2/2
    r.V[7] = (2*A*R**2/5-R*H)*e
    r.U[10] = (2*A*R**3/21+R**2*H/42)*e
    r.V[10] = -t*R**3*e/2
    r.V[12] = -R**4/8
    r.V[13] = (226*A*R**4/1155-11*R**3*H/21)*e
    # The omitted Riccati sources have defect at least two.
    prod,val = r.jets(14)
    for i in range(14):
        if i%3==2:
            continue
        ric = r.su(r.V[i-j]*(1-j)*r.X[j]-r.X[j]*r.X[i-j] for j in range(i+1))
        assert not ric
        for key in ['Q','C']:
            assert not val(r.rows[key],i)
    print('top table for all Ric,Q,C entries of defect 0 or 1 through 13 verified')
    for i,expect in [(8,36*A*R**2-12*R*H),(14,-34*A*R**4+14*R**3*H)]:
        m = val(r.rows['M'],i)
        assert m==expect*e**2
        print(i,'top M',expect)


if __name__=='__main__':
    try:
        source = build()
        low(PolyLog(3,2,source))
        top(PolyLog(3,2,source))
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
