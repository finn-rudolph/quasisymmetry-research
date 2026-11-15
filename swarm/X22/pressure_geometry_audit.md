# Independent audit of Gaussian-pressure second division

Evidence: **written analytic audit**, with the arithmetic separately certified
over Q and independently audited modulo two primes by
`pressure_screw_curvature_q.py`. This audit accepts X20's previously proved
45-dimensional finite family and seven-tail transfer theorem as inputs, then
checks the new lifting and second-division steps rather than recounting them
as assumptions.

## 1. General-K lifting retains the error with the claimed signs

Use the notation of `pressure_geometry.md`: E=S_v B, div v=0, and K Killing,
with symmetric background B cross K=grad s, K.B=I(s). Choose Kq=-v(s) and
b from the cross/dot algebraic formulas. They imply pressure tangency exactly.
Put c=[K,b]+[v,B]. Lie derivatives of the cross equation give c cross K=0
without using E=0. For the parallel component, the metric Lie derivative is

    K.[v,B]-B.[K,v]=I'v(s)-2K.E,

while differentiating the dot equation along K gives

    K.[K,b]=-I'v(s)-B.[K,v].

Thus c=-2(K.E)K/ell, ell=K.K. Taking curl of the exact linearized cross
equation yields c-K div b=0, so div b=-2(K.E)/ell. These signs agree with
the geometry file.

For e=curl b+P'v+P''qK+I'b+I''qB, Cartan's formula gives

    e cross K=c+2E=2(E-(K.E)K/ell).

Consequently e=alpha K+2K cross E/ell. Direct divergence cancels the P''
terms by Kq=-v(s), and the I'' terms by Bq+b(s)=0, leaving

    div e=I' div b,
    K alpha=-2I'(K.E)/ell-div(2K cross E/ell).

No vacuum assumption, invariant-mode assumption, or omitted derivative of
K is used here.

## 2. Order preservation in the finite lift

Suppose E=O(|x|^d). The last scalar transport equation has right side of
order at least d-1. The invariant q0 correction changes e only by an
invariant scalar times K. On a section transverse to the nonvanishing K,
its quotient elliptic CK equation can therefore set alpha to zero exactly.
In analytic flow coordinates (xi,y), where K=partial_xi and the section is
xi=0, integration from 0 to xi raises the order of every monomial by one.
Thus alpha=O(|(xi,y)|^d), and analytic coordinate equivalence gives
alpha=O(|x|^d). The other defects c,div b,e have the same order.

The normalized quasisymmetry variation is explicitly

    delta(k(|B|²))=v(|B|²)+K(2B.b)
                 =2B.E+2B.c
                 =2B.E-4I(K.E)/ell.

This is algebraic in E, hence also order d; there is no additional
spatial derivative hidden in this step. Original-witness quasisymmetry
adds only the nonzero profile factor P' because the background QS residual
vanishes. The pressure-tangency variation remains exact.

Taking d=L-1 therefore suffices for all first-order equation rows retained
through degree L-2, while the separately retained tangency rows through
L-1 vanish exactly. The CK and integration choices depend analytically on
parameters, so these arguments remain valid over the dual numbers.

## 3. The extra pressure coefficient and the tails are covered

X20's additional finite-pressure base is an actual analytic symmetric
translation equilibrium carrying an analytic invariant divergence-free v
with v_z=R(s) exactly and E=O(|x|^(L-1)). Its lack of an all-order exact
strain mode is not an obstruction here: the preceding finite lift needs
precisely this residual order.

The universal screw formula has, on z=0, zero planar first strain residual
and vertical residual -Omega.E, with Omega vanishing at the Taylor origin.
Its extension contains z times Lie_Omega E; differentiation loses one
order, Omega restores it, and z adds one. The first screw error is therefore
at least order L. Hence the full dual-number first pair still meets the
finite-lift requirement at every one of these low bases.

After subtracting a symmetric tangent to kill the full original level-one
mode component, the accepted X20 restricted-tail proof applies over the dual
numbers. The required transfer image statement holds for every valid second
jet, not merely for an exactly translation-symmetric second jet. Its
constant-rank right inverses therefore persist with the screw variation.
Only the level-two mode versus penultimate-tail pairing survives; the
normalization eliminates top-tail interactions. These are the same weights
as in X20 and do not acquire new lower-order terms over dual numbers.

This supplies the extra incidence tangent throughout D_11, including all
45 parameters. It is transverse to TD because normalized Killing gradients
are zero at the low translation bases, whereas its axial screw gradient is
nonzero. Neither high tails nor a constant flux normalization can remove
that low skew derivative.

## 4. Division and curvature

The numerical dimensions are consistent:

    n=1242, rank J=1173, dim M=69, dim N=68,
    rank DF=23, dim P=46, dim D=45.

The 45 tangents to D and the additional screw tangent bound rank DF by 23
at every nearby point of D. A nonzero 23-minor at the seed gives the matching
lower bound after shrinking. Hence F|P=hG vanishes to second order along D,
and D is a manifold of G-zeros. The exact-Q curvature rank increase proves
DG is nonzero. Since D is a hypersurface in P, its rank is exactly one,
and a single component of G defines D. The second division excludes every
zero with nonzero normal amplitude; the ideal argument a³ in (E) follows
from h in (G), a|P in (h), and multiplication by the first amplitude.

The curvature formula includes D³E(t,t,e)/2. This was checked by six-coefficient
polynomial substitution, not by importing the quadratic vacuum formula.
Changing the first mode correction changes R by H(t,ker J), which lies in
im J in this corank-one setting: H(t,TN) is in im J from E|N=0, and H(t,e)
is in im J from the first screw pair. No extra mixed correction space is
being discarded.

The exact-Q rank sequence is 1173/1195/1196/1197. Full-column audits at
32003 and 32009 independently match the complete Jacobian, every mixed
Hessian column at the actual rational mode/tangent basis, and all six
substitution coefficients. Thus the rank input needs no inference from
finite-field vanishing to rational upper bounds.

## 5. Conclusion and scope of the audit

Subject to the stated previously proved X20 family and transfer inputs,
the new argument establishes Z_11=N_11 near the Gaussian TRANSLATION
pressure seed and the resulting actual/formal germ symmetry. The passage
to formal germs uses the analytic ideal power and an integral-domain formal
series ring, so it does not assume convergence of the spatial formal solution.
The proof does not settle the hyperboloidal rotational pressure exception
or produce any compact toroidal field.
