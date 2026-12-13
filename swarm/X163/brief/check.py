"""Direct projection at a tilt pole. Run from the repository root."""
import sys
from collections import Counter
import sympy as sp
sys.path.insert(0, 'swarm/X152')
from full import build, group, delta
from rates import build as polar


def field():
    r, R = polar()
    x, p, Y, A, W, gi, f, b, d, k, n, I, B, h, pp, L = r.get(
        'X p Y A W Gi a b d k n I2 b11 b02 pp L')
    da, ds = [delta(r, r.d[key]) for key in ('A', 'W1')]
    assert da == -gi*(p*f+n*b)/4
    assert ds == gi*(gi*k*k*Y*(p*f+n*b)/16 + Y*(-3*A*f+b*n)/4
        + W*(-p*f+2*b*n)/4 - (21*p*f+13*b*n)*n*L**2/8
        + f*B/4 + b*(n*I/4-h/4-pp/8) - d/2)
    print('both polar increments verified with both pairs')


def signed_test(r, M, E, E2):
    J, = r.get('J')
    r.rules.insert(0, J*J+1)
    sig = {}
    for i in range(10):
        u,v = r.get(f'P{i} T{i}')
        sig[f'P{i}'] = (u+v)/2
        sig[f'T{i}'] = J*(v-u)/2
    for key,f,deg in [('mcR',M,5),('E',E,6),('E2',E2,6)]:
        f = r.sub(f, **sig)
        counts = Counter()
        bad = {}
        for mon,C in f.to_dict().items():
            d = {s:i for s,i in zip(r.names,mon) if i}
            def power(names):
                return sum(d.get(s,0) for s in names)
            k2 = d.get('k',0)-d.get('L',0)
            assert k2%2 == 0
            m = -k2//2
            a,b,t = power('ab'),power('cd'),power(['a3','b3','c3','d3'])
            g = a+b+t-1
            paired = min(sum(d.get(f'{s}{i}',0) for i in range(10)) for s in 'PT')
            e = deg-power('X')-sum((i+1)*d.get(f'{s}{i}',0)
                                    for s in 'PT' for i in range(10))-a-3*b-5*t
            if g < 0 and paired:
                e += 2
            elif g < 0:
                m += 1
            else:
                e -= 2*g
            counts[(a,b,t)] += 1
            if e < 2*max(0,-m):
                bad[mon] = C
                assert (m,e,a+b,t) == (-1,1,1,0)
        print(key, len(f), 'signed terms by oscillator degrees', sorted(counts.items()))
        print('  residual c/m terms',len(bad))
        if key == 'E':
            x, p, y, t1, t2, k, n, a = r.get('X P0 T0 T1 T2 k n a')
            leak = 2*n*k**2*a*(x**2*p*y + x**2*t1/2 + 2*x*p*t1 - x*t2)/5
            leak += 4*n*k**2*x*p*r.g["d"]/5
            assert r.R.from_dict(bad) == r.sub(leak, **sig)
        else:
            assert not bad


def euler(r, rows):
    x,p,p1,p2,p3,y,t1,t2,k,n,h,a,b,d,a3,c3 = r.get(
        'X P0 P1 P2 P3 T0 T1 T2 k n h a b d a3 c3')
    first = dict(Q=2*(a*p+b*n)/3, C=-3*a*t1/4,
                 M=a*h*(x**2*t1/2-x*t2),
                 E2=11*x**4*(a*p+b*n)/6 +
                    a*(41*x**3*p1/60-7*x**2*p2/20-61*x*p3/180))
    second = dict(Q=r.z, C=-d/2, M=r.z, E2=r.z)
    for key, bound in [('Q',2),('C',3),('M',5),('E2',6)]:
        f = delta(r,rows[key])
        assert delta(r,f,'a3 b3 c3 d3') == (x*(3*c3-a3)/5 if key == 'E2' else r.z)
        h1 = delta(r,f,'a b')-first[key]
        h2 = delta(r,f,'c d')-second[key]
        assert not delta(r,h1,'c d')
        # For the first pair take growth 2+l, and for the second pair
        # use the bound L+l+3 after C. Check the three vertices.
        for L, ell in [(0,0),(1,-1),(1,1)]:
            gamma = L+ell
            w = dict(X=1,a=2+ell,b=2+ell,c=gamma+3,d=gamma+3)
            w.update({s+str(i):i+L for s in 'PT' for i in range(10)})
            for f0 in (h1,h2):
                gap = max(group(r,f0,w),default=-100)-bound-gamma
                assert gap < 0 if L==0 else gap <= 0
        print(key, 'first-pair terms after subtraction',len(h1),
              'second-pair terms',len(h2),'strictly lower for L < 1')
    v = sp.Symbol('v')
    H = sp.Rational(11,6)+41*v/60-7*v*(v+1)/20-61*v*(v+1)*(v+2)/180
    P = 26*v**4+277*v**3+1276*v**2+3782*v+5250
    Z = -v*P/180+(v+5)*v*(v+2)
    Z -= H.subs(v,v+2)*v*(2*v+1)
    assert sp.expand(Z-v*(v+2)*(8*v**3+68*v**2+120*v-91)/15) == 0
    assert H.subs(v,0)/2 == sp.Rational(11,12)
    print('coefficient on g after Q substitution',sp.factor(Z))


def main():
    field()
    r,F = build()
    p,x,k,n = r.get('P0 X k n')
    M = F['M']
    E = r.red(x*F['N']-2*k**2*(x*r.D(M)-(2*x*(p-x)+3*r.D(x))*M)/15)
    E2 = r.red(E-2*n*n*k**2*M/5)
    signed_test(r, M, E, E2)
    euler(r, dict(F,E2=E2))
    print('PASS')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
