"""M63 prior test (brief writer): the jet-side count behind U1, in M40's engine (imported by path, unchanged).
At every Galois orbit of invariant stage-9 jets of a slice (h, g, s) mod p, the 12 even stage-10 conditions are affine
in 12 unknowns: 5 even coordinates of levels 7-8 left free by stage 9 and 7 even level-9 kernel coordinates
(M40 `m40_ext10.py`).  Write them as A_free(y) f + A_9 e9 + b(y).  Measured here:
  - rank A_9 (the level-9 block), and whether A_9 has entries in F_p and is the same at every orbit (only the 2-jet,
    i.e. the parameters, should enter it: M18 Remark 2);
  - rank A (expected 7) and whether the A_free columns lie in the column span of A_9;
  - the left kernel of A_9 (9-dim) and of A (5-dim): whether A's is in F_p and the same at every orbit;
  - the split of the 12 conditions by their monomial x^a y^b z^c (a odd): z-type (c >= 1, seen by re-centring along
    e_z) and z-free; the ranks of A_9, A_free, A on each class, and the rows that carry A's left kernel.
usage: swarm/sw run M63 swarm/M63/prior/ext10_struct.py p h g s
Last updated 2026-11-21 by the brief writer of M63 (Claude Opus 5.5)
"""
import sys, os, time
from fractions import Fraction
M40 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M40')
sys.path.insert(0, os.path.abspath(M40))
from m40_engine import Model, modp
import m40_red, m40_point as mp

HERE = os.path.dirname(os.path.abspath(__file__))
p = int(sys.argv[1])
h, g, s = [Fraction(a) for a in sys.argv[2:5]]
t0 = time.time()
M9 = Model(p, 9, verbose=False)
M10 = Model(p, 10, verbose=False)
B = M9.build(h, g, s, verbose=False, extra_vars=['zz'])
B10 = M10.build(h, g, s, verbose=False)
assert M10.validate(B10, verbose=False)
Rd = m40_red.reduce_even(B, verbose=False)
gens = B['gens']
q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
if modp(s, p) != 0:
    polys, vs = list(Rd['inv']), Rd['ev']
else:
    polys, vs = list(Rd['inv']) + [gens['zz'] * q - 1], Rd['ev'] + ['zz']
st, orbits = mp.solve_points(polys, vs, p, os.path.join(HERE, 'ext10_%d.ms' % os.getpid()))
for x in os.listdir(HERE):
    if x.startswith('ext10_%d' % os.getpid()):
        os.remove(os.path.join(HERE, x))
print('(%s,%s,%s) p=%d: %s, %d points in %d orbits; free even coordinates: %s (%.1fs)'
      % (h, g, s, p, st, sum(o.deg for o in orbits), len(orbits), Rd['free'], time.time() - t0), flush=True)
names = B10['names']
eqs = [f for stg, mon, f in B10['inv'] if stg == 10]
mons = [tuple(int(x) for x in mon) for stg, mon, f in B10['inv'] if stg == 10]
e9 = [n for n in M10.enames if n.startswith('e9_')]
free = list(Rd['free'])
A9_ref = None
LamA_ref = None
for ob in orbits:
    K = ob.K
    zero = K(0)

    def F(u):
        v = mp.full_point(B, Rd, ob.coords, K, free_vals={n: u[n] for n in free})
        for n in e9:
            v[n] = u[n]
        return [mp.eval_poly(f, names, v, K, {}) for f in eqs]
    unk = free + e9
    u0 = {n: zero for n in unk}
    b = F(u0)
    cols = {}
    for n in unk:
        u = dict(u0); u[n] = K(1)
        cols[n] = [x - y for x, y in zip(F(u), b)]
    A9 = [[cols[n][i] for n in e9] for i in range(len(eqs))]
    A = [[cols[n][i] for n in unk] for i in range(len(eqs))]
    # entries of A9 in the prime field?  (an element of K = F_p[theta]/phi is in F_p iff its polynomial is constant)
    def is_const(x):
        return (x ** p - x).is_zero()      # x in F_p iff x^p = x
    A9const = all(is_const(x) for row in A9 for x in row)
    same = None
    if A9const:
        A9s = [[str(x) for x in row] for row in A9]
        if A9_ref is None:
            A9_ref = A9s
        same = (A9s == A9_ref)
    rA9 = mp.rank_K(A9, K)
    rA = mp.rank_K(A, K)
    free_in = all(mp.in_span([[cols[n][i] for i in range(len(eqs))] for n in e9], cols[m], K) for m in free)
    # left kernel of A9: kernel of its transpose
    A9T = [[A9[i][j] for i in range(len(eqs))] for j in range(len(e9))]
    Lam = mp.kernel_K(A9T, K)[0]
    phi = [sum((l[i] * b[i] for i in range(len(eqs))), zero) for l in Lam]
    # left kernel of the full A (rref-normalised): in F_p?  the same at every orbit?
    AT = [[A[i][j] for i in range(len(eqs))] for j in range(len(unk))]
    LamA = mp.kernel_K(AT, K)[0]
    LamA_const = all(is_const(x) for l in LamA for x in l)
    LamA_s = [[str(x) for x in l] for l in LamA] if LamA_const else None
    if LamA_const and LamA_ref is None:
        LamA_ref = LamA_s
    phiA = [sum((l[i] * b[i] for i in range(len(eqs))), zero) for l in LamA]
    print('     left kernel of A: dim %d, entries in F_p %s, same as first orbit %s; non-zero Lambda_A b: %d; '
          'free-block rank %d' % (len(LamA), LamA_const, (LamA_s == LamA_ref) if LamA_const else None,
                                  sum(1 for x in phiA if not x.is_zero()),
                                  mp.rank_K([[cols[n][i] for n in free] for i in range(len(eqs))], K)))
    nz = sum(1 for x in phi if not x.is_zero())
    print('  orbit deg %d: rank A9 %d, A9 in F_p %s, A9 same as first orbit %s; rank A %d; free columns in span(A9) %s; '
          'dim left kernel %d; non-zero obstruction functions %d of %d (%.1fs)'
          % (ob.deg, rA9, A9const, same, rA, free_in, len(Lam), nz, len(phi), time.time() - t0), flush=True)
    # split by the monomial x^a y^b z^c of each condition: z-type (c >= 1, seen by re-centring along e_z) and z-free
    zrows = [i for i in range(len(eqs)) if mons[i][2] >= 1]
    frows = [i for i in range(len(eqs)) if mons[i][2] == 0]
    A9_on_z = [A9[i] for i in zrows]
    A9_zero_on_z = all(x.is_zero() for row in A9_on_z for x in row)
    rA9f = mp.rank_K([A9[i] for i in frows], K)
    rFz = mp.rank_K([[cols[n][i] for n in free] for i in zrows], K)
    rAz = mp.rank_K([A[i] for i in zrows], K)
    supp = sorted({i for l in LamA for i in range(len(eqs)) if not l[i].is_zero()})
    print('     monomials (a,b,c): z-type rows %s; z-free rows %s' % ([mons[i] for i in zrows], [mons[i] for i in frows]))
    print('     A9 zero on z-type rows %s; rank A9 on z-free rows %d; rank A_free on z-type rows %d; rank A on z-type '
          'rows %d; left kernel of A supported on rows %s (z-free rows among them: %s)'
          % (A9_zero_on_z, rA9f, rFz, rAz, [mons[i] for i in supp], [mons[i] for i in supp if i in frows]), flush=True)
