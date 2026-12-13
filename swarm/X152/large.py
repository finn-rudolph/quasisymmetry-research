"""Divergent-spin exclusion for b>1/2. See spin.md."""
from powers import Powers, large, F, fmpq, support


def fast(e):
    n, s, A = e.n, e.S, e.A
    z = e.zero
    env = e.env(1, e.R, e.b, s, -n*s**2/2, A, z)
    q = e.face(F(2), env, True)
    assert q['Q2'] == n*s*(s**5*n**3-4*A)/6
    assert q['Q3'] == (s**5*n**3-2*A)**2/8
    print('b>1 incompatible Q2 and Q3.')


def linear(e):
    J, R, n, h, A, C, s = e.J, e.R, e.n, e.h, e.A, e.C, e.S
    z = e.zero

    def face(sign, speed, a, c):
        env = e.env(sign, speed, e.one, J*s, n*(s**2-1)/2, J*n**3*a, J*n**5*c)
        f = e.face(F(1), env, True)
        return {k: e.red(v*h**({'Q2': 4, 'C32': 5, 'Q3': 6}[k])) for k, v in f.items()}

    f = face(1, R, z, z)
    q, u, v = [f[k]/(s**2-1)**2 for k in ('Q2', 'C32', 'Q3')]
    assert q == -(16*R**2+22*R*s+s**2-4)/6
    for w in (u, v):
        d = q.resultant(w, 's')
        print('b=1 resultant', d.factor())
    d = q.resultant(u, 's').gcd(q.resultant(v, 's'))
    assert not ((4*R**2-9)*(64*R**2-1)) % d
    for rr in (fmpq(3, 2), fmpq(1, 8), fmpq(-3, 2), fmpq(-1, 8)):
        q0, u0, v0 = [e.subs(p, R=rr*e.one) for p in (q, u, v)]
        assert not (s**2-1) % q0.gcd(u0).gcd(v0)
    for sign in (1, -1):
        f = face(sign, R, A, z)
        assert f['Q3'].derivative(e.idx['A']).derivative(e.idx['A']) == -1
        q, u, v = [e.subs(f[k], R=sign*e.one/4) for k in ('Q2', 'C32', 'Q3')]
        d = q.resultant(u, 'A').gcd(q.resultant(v, 'A'))
        print('b=1 first oscillator', sign, d.factor())
        assert not (s**2-1)**4 % d
        f = face(sign, sign*e.one/3, z, C)
        q, u, v = [f[k] for k in ('Q2', 'C32', 'Q3')]
        d = q.gcd(u.resultant(v, 'C'))
        print('b=1 second oscillator', sign, d.factor())
        assert not (s**2-1)**2 % d


def middle(e):
    R, b, t, A = e.R, e.b, e.t, e.A
    d = F(3, 4)
    q = e.moderate(d)
    assert q['Q2'] == -2*(4*R*b-2*R+3)*(8*R*b-1)*t**2/3
    assert q['C32'] % (8*R*b-1) == 3*t**3/8
    assert q['C32'] % (4*R*b-2*R+3) == -(26*R-47)*t**3/4
    for s in (1, -1):
        c = e.moderate(d, s, 2)
        assert c['Q2'] == q['Q2']
        print('1/2<b<1 second match', s, (q['Q2'] % (3*R*b-s)).factor())
        a = e.moderate(d, s, 1)
        f, g = [a[k] % (4*R*b-s) for k in ('Q2', 'C32')]
        if s == 1:
            assert f == 2*(2*t**2-A)*(R-2)/3
        else:
            assert f.resultant(g, 'A') == -(12*R-5)*t**3/2
    print('1/2<b<1 leaves 4 R b = 1 with a ~ 2 J n T^2.')


def consequence(r, rows):
    S, P, T, T1, T2, n, h = r.get('S P T T1 T2 n h')
    f, c, q = rows['Q2'], rows['C32'], rows['Q3']
    w = r.red(q-2*S*(r.D(c)+(-2*P+3*n*S)*c)
              + 7*T*h*r.D(r.D(f))/2 - (-31*S*T/2+6*P*T*h-6*T1*h)*r.D(f)
              - (3*S*P*T-27*S*T1/2+6*P*T1*h+T*n-3*T2*h)*f)
    return w


def final_weight(e):
    S = e.r.g["S"]
    r = e.r
    w = consequence(r, e.rows)
    w = r.sub(w, c=r.z, d=r.z)
    blocks = {}
    for (z, t, s, a, _), p in support(r, w).items():
        i, j = 3-t-2*a-z, 3-t-2*a-2*z
        assert i >= 0 and j >= 0
        blocks[i, j] = blocks.get((i, j), r.z)+p
    # For every j=0 monomial group kill the sum at S=J, b1=-J a.
    for (i, j), p in blocks.items():
        if j:
            continue
        p = r.sub(p, b=-r.g['S']*r.g['a'])
        assert not p % (S*S+1)
    J, R, n, h, E = e.J, e.R, e.n, e.h, e.E
    ell = 2*R-e.one/2
    env = e.env(1, R, e.b, J+2*J*h*E, e.one, 2*J*n, e.zero)
    for i in range(1, 10):
        env['T'+str(i)] = e.red((J*n/2)**i)
    test = e.evaluate(blocks[0, 0], env)+(2-ell)*E*e.evaluate(blocks[0, 1], env)
    assert e.red(test) == 2*n**2*(4*R-5)**2*(2*R-3)*E
    print('Residual times (2-ell) gives 2 n^2 (4R-5)^2 (2R-3).')


def main():
    e = Powers()
    fast(e)
    linear(e)
    middle(e)
    final_weight(e)
    print('PASS. Every logarithmic z pole through level four has T=O(k).')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
