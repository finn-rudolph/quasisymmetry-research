"""Check a six-column minor at each exact X31 root, using its (a,b) box.
Run via swarm/sw run M178 swarm/M178/review/minor.py. See REVIEW.md for
the t-derivative bounds in the quadrature error estimate.
"""
from transport import arb, arb_mat, DATA, json, PI, transport


def check(row):
    a, b = [arb(row[key], '1e-35') for key in ('a', 'b')]
    rho = arb(row['rho'])
    w = 1/(a*b).sqrt()
    A = (a/b+b/a)/2
    L = 3*PI/w
    assert 0 < b < a < arb(5)/2 and a/b < 4 and abs(rho) < arb(1)/2
    assert 1/w < arb(13)/10 and L < 12 and rho >= 0
    n = 1024
    h = PI/n
    J = [[arb(0) for _ in range(6)] for _ in range(6)]

    def add_sample(t, rows, aa, bb):
        c, s = aa*t.cos(), bb*t.sin()
        length = (c*c+s*s).sqrt()
        T, U, V, X = zip(*rows)
        B = [(s*u+c*v)/length for u, v in zip(U, V)]
        phase = 2*t/3
        weights = [arb(1), phase.cos(), phase.sin()]
        for block, vec in enumerate((B, T)):
            cross = [X[i-2]*vec[i-1]-X[i-1]*vec[i-2] for i in range(3)]
            for i, z in enumerate([*vec, *cross]):
                for j, f in enumerate(weights):
                    J[i][3*block+j] += f*z

    transport(A, w, rho, steps=n, cells=3, order=16, sample=add_sample)
    # At the certified root the integrand is periodic on [0,3pi].
    error = L*h*h*330/12
    enclosed = arb_mat([[z*h/w+arb(0, error) for z in line] for line in J])
    Y = arb_mat(6, 6, [z.mid() for z in enclosed.entries()]).inv()
    test = Y*enclosed
    bounds = [sum(abs(test[i, j]-int(i == j)) for j in range(6)) for i in range(6)]
    print('rho', rho.str(4), 'entry error', error.str(6), 'upper bound on ||Y J - I||_inf',
          max(x.upper() for x in bounds).str(6), flush=True)
    assert all(x < 1 for x in bounds)


if __name__ == '__main__':
    for example in json.loads((DATA/'closure_mp.json').read_text()):
        check(example)
    print('Six independent columns on each X31 closed axis')
