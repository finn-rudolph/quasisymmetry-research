"""Exact identities for logarithmic curvature zeros. See vanish.md."""
from collections import defaultdict

from check import free_jets


class Zero:
    def __init__(self):
        r, src = free_jets(3)
        self.r = r
        s, n, k, L, P = r.get('S n k L P')
        # No ninth derivative is needed. P9 is a constant square root of -1.
        self.J = J = r.g['P9']
        for q in src.values():
            assert q.degrees()[r.idx['P9']] <= 0 and q.degrees()[r.idx['T9']] <= 0
        r.rules.insert(0, J*J+1)
        r.d['P8'] = r.z
        r.block.remove('P9')
        # Use S for s, T_i for D^i s, and enforce Riccati identically.
        r.d['S'] = r.g['T1']
        x = s+J*n*L**2
        T = r.red((r.D(x)-x**2-n**2-n**2*L**4)*k**2*r.h/2)
        assert T == r.red(-J*(s+P)+(r.D(s)-s**2-n**2)*k**2*r.h/2)
        env = dict(S=-x*r.h)
        for i in range(9):
            env['T'+(str(i) if i else '')] = T
            if i < 8:
                T = r.D(T)
        self.rows = {label: r.sub(q, **env) for label, q in src.items()}

    def groups(self, g):
        """Powers of k^(-2), of s incl jets, and of first/second pairs."""
        r = self.r
        tab = defaultdict(dict)
        for m, c in g.to_dict().items():
            a = {s: int(v) for s, v in zip(r.names, m) if v}
            d = a.get('L', 0)-a.get('k', 0)
            assert d % 2 == 0
            v = sum(x for q, x in a.items() if q == 'S' or q[0] == 'T')
            i = a.get('a', 0)+a.get('b', 0)
            j = a.get('c', 0)+a.get('d', 0)
            tab[d//2, v, i, j][m] = c
        return {k: r.R.from_dict(v) for k, v in tab.items()}

    def large(self):
        r, J = self.r, self.J
        s, n, h, k, L, a = r.get('S n h k L a')
        for key, pol in self.rows.items():
            cap = dict(Q2=4, C32=5, Q3=7)[key]
            slope = dict(Q2=6, C32=8, Q3=10)[key]
            groups = self.groups(pol)
            at_one, interior = r.z, r.z
            for (d, v, i, j), g in groups.items():
                assert i <= (2 if key == 'Q3' else 1)
                if j:
                    assert j == 1 and not i
                    continue
                assert d+v+3*i <= cap and v+5*i <= slope
                if d+v+3*i == cap:
                    at_one += g
                    if v+5*i == slope:
                        interior += g
            p = r.sub(at_one, S=J*n*s, a=J*n**3*a, k=r.one, L=r.one)
            F = s**3*(s+2)**3+4*(s+1)*a
            if key == 'Q2':
                assert interior == s**6*h**2*k**4/6+2*s*a/3
                assert p == -n**4*F/6
            elif key == 'Q3':
                assert interior == r.red((a+s**5*h**2*k**4/2)**2*L**2/2)
                assert p == -n**6*(s**3*(s+2)**2+2*a)*(s**2*(s+2)**3+2*a)/8
            else:
                assert p == -11*n**5*s*(s+2)*F/48
                assert r.diff(pol, 'd') == r.R.constant(-1)/2
                assert not r.diff(pol, 'c')
        print('Large tilt faces and the three factorizations at exponent one passed.')

    def shifted(self):
        r, J = self.r, self.J
        s, n, P, L, a, b, d = r.get('S n P L a b d')
        Q, C = self.rows['Q2'], self.rows['C32']
        top = r.z
        for (i, j, v, w), q in self.groups(Q).items():
            assert not w and i <= 1 and i+j+3*v <= 4
            if i == 1 and i+j+3*v == 4:
                top += q
        assert top == 2*J*n*L**2*(a-2*s**3)/3
        p = P+s+J*n*L**2
        f = r.sub(-3*Q/2, a=r.z, b=r.z)
        assert r.red(3*Q/2+f-p*a-n*b) == 0
        den = r.red(p**2+n**2+r.D(p))
        ca = r.red(p*f+r.D(f))
        cb = r.red((den*f-p*ca)*r.h)
        assert not r.red(den*f-p*ca-n*cb)
        assert not r.red(den*r.D(f)-(r.D(p)+n**2)*ca+n*p*cb)
        assert C == r.sub(C, a=r.z, b=r.z)+a*r.diff(C, 'a')+b*r.diff(C, 'b')
        rem = r.red(den*(r.sub(C, a=r.z, b=r.z)+d/2)
                    +ca*r.diff(C, 'a')+cb*r.diff(C, 'b'))
        top = r.z
        for (i, j, v, w), q in self.groups(rem).items():
            assert not v and not w
            assert i <= 2 and i+j <= 6
            if i == 2 and i+j == 6:
                top += q
        assert top == 15*J*n**2*L**4*s**3*r.D(s)
        print('Shifted slopes 0 to 1 passed.', len(rem),
              'monomials in the cleared C32 remainder.')
        print('Top term', top, '(S=s, T1=Ds, P9=J, L=1/k).')


if __name__ == '__main__':
    try:
        test = Zero()
        test.large()
        test.shifted()
        print('PASS. Logarithmic zeros.')
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
