# Three further compact toroidal equilibria with exact regular rank

Evidence: **LEMMA**, written force-balance/topology proof and exact rank
over Q. The lower bounds are certified by nonzero minors at two primes;
the characteristic-zero upper bound is X18's symmetric-tail theorem.
These are actual analytic fields. No nonsymmetric field is constructed.

## 1. A shaped polynomial Grad--Shafranov family with varying current profile

Let q=R^2 and

    H6=q^3-12q^2 z^2+8q z^4-3q+2,
    psi=(q-1)^2+(c q+d)z^2+e H6,
    W(psi)=A-4d psi, I(psi)=sqrt(W(psi)),
    P(psi)=-(8+2c)psi+constant.

Use the positive square root on W>0. Put K=partial_phi and

    B=(K cross grad psi+I K)/R^2
     =(psi_z/R)e_R+(I/R)e_phi-(psi_R/R)e_z.

All quantities are real analytic wherever R>0 and W>0. Since

    Delta_* H6=0,
    Delta_* psi=(8+2c)R^2+2d,
    I I'=-2d,

the Grad--Shafranov equation

    Delta_*psi+I I'+R^2 P'=0

holds identically. More explicitly,

    div B=0, B cross K=grad psi,
    curl B=-I' B-P' K.

Consequently (curl B) cross B=P' grad psi=grad P. The original
one-system holds with

    u=P' K, C(P)=P' I(psi(P)), D(P)=I'(psi(P))=-2d/I.

For c!=-4 and I>0 this has C!=0. Each example below has d!=0,
so both I and C are nonconstant. At the regular points checked below
J.B is nonzero, so none belongs to the excluded zero-parallel-current
class. These equilibria are quasisymmetric by ordinary axisymmetry.

The circular magnetic axis is R=1,z=0: psi=0 and grad psi=0 there.
The meridional Hessian is diagonal,

    Hess psi(axis)=diag(8+24e, 2(c+d-12e)).

Thus the axis is elliptic when these two entries are positive.
The field on the axis is sqrt(A)e_phi, nonzero for A>0.

`gs_examples_symbolic.py` verifies the full parameter-dependent
Grad--Shafranov identity, div B, all three force-balance components,
and the full curl identity above in exact symbolic arithmetic. It also
recomputes all numerical-looking entries below as exact rational values.

## 2. Three explicit solid tori

All three certificate centers are (R,phi,z)=(1,0,1/2). The constant A
is chosen so that I(center)=1; in particular every spatial/profile Taylor
coefficient at this point is rational.

| Case | c | d | e | A | psi(center) | Convenient solid-torus cutoff s_* |
|---|---:|---:|---:|---:|---:|---:|
| current_positive | 2 | 1 | 0 | 4 | 3/4 | 7/8 |
| current_negative | 1 | -1/2 | 0 | 3/4 | 1/8 | 3/16 |
| shaped_current | 2 | 1 | 1/24 | 43/12 | 31/48 | 3/4 |

The domain is the rotation of the meridional disk component of
{psi<s_*} containing (1,0). Its closure is a compact solid torus;
0<psi<s_* are nested compact regular tori. The center lies strictly
inside this domain in each case.

Here is an explicit topology check, independent of the jet computation.
Write w=z^2.

For current_positive,

    psi=(q-1)^2+(2q+1)w.

At level s<1, q is between 1-sqrt(s) and 1+sqrt(s), both positive;
w=[s-(q-1)^2]/(2q+1). This gives two smooth graphs in z, joined at
w=0 into one regular oval. Their enclosed region is a disk. At the
two endpoints psi_R!=0; elsewhere psi_z!=0. The q endpoints stay away
from zero on every closed sublevel s<=s_*<1. Also W=4-4psi>0 there.

For current_negative,

    psi=(q-1)^2+(q-1/2)w.

For s<1/4, the same q endpoints lie strictly above 1/2. On that
interval q-1/2>0 and the identical graph/regularity proof applies.
The level line q=1/2 has psi=1/4 for every z, so the component containing
the axis cannot escape to q<=1/2 for s<1/4. Within q>1/2 there are no
other admissible q outside the stated interval. W=3/4+2psi>0 on this
disk. The listed s_* is below 1/4 and exceeds psi(center)=1/8.

For shaped_current the polynomial has the particularly useful form

    psi=f(q)+b(q)w+(q/3)w^2,
    f(q)=(q-1)^2(q+26)/24,
    b(q)=1+2q-q^2/2.

On 0<q<2 one has b(q)>0,

    f'(q)=(q-1)(3q+51)/24,
    f(0)=13/12, f(1)=0, f(2)=7/6.

For 0<s<=3/4, f(q)=s therefore has precisely two roots in (0,2),
one on each side of 1. Between them there is exactly one nonnegative w
solving the level equation, because its derivative with respect to w is
b(q)+2qw/3>0. This gives a single regular oval as before. On q=0 and q=2,
psi>=13/12 and >=7/6 respectively, so its disk component cannot escape
the strip. The entire disk is compact and disjoint from R=0. Moreover
W=43/12-4psi>=7/12>0 on its closed cutoff sublevel. The two Hessian
entries are 9 and 5. This proves the required nested torus geometry
without relying on a plot, continuity extrapolation, or a formal jet.

## 3. Exact guards and ranks

Write F=|B|^2, G=B.grad F. The cross column below is the e_phi component
of grad F cross grad G. At each center the remaining two components
vanish by axisymmetry.

| Case | B in (e_R,e_phi,e_z) | grad P in (e_R,e_phi,e_z) | F | G | cross_phi | C | D | J.B |
|---|---|---|---:|---:|---:|---:|---:|---:|
| current_positive | (3,1,-1) | (-12,0,-36) | 11 | 16 | 512 | -12 | -2 | 34 |
| current_negative | (1/2,1,-1/2) | (-5,0,-5) | 3/2 | 9/4 | 215/4 | -10 | 1 | 17/2 |
| shaped_current | (8/3,1,-13/24) | (-13/2,0,-32) | 4841/576 | -4895/864 | 2720141/1296 | -12 | -2 | 8297/288 |

Thus dp,C,G and dF wedge dG are nonzero at every center. These are all
X18's regular class-(b) and U guards.

For EACH case, the full original stage-nine Cartesian one-system has
765 equations and 731 unknowns, and

    rank_Q J9=673, dim ker J9=58=5*9+13.

The exact selected minor residues in the original rational formulation
are as follows. Every row/column index is saved in the JSON certificate.

| Case | p=40009 | p=40031 |
|---|---:|---:|
| current_positive | 24611 | 12907 |
| current_negative | 21543 | 16066 |
| shaped_current | 38639 | 20680 |

All rational series denominators used are units at the indicated primes.
In particular I(center)=1, R(center)=1, P' is -12 or -10, and the F
values shown above remain nonzero. Taylor binomial denominators only
involve primes <=9. Either nonzero 673-minor proves rank_Q>=673;
X18's actual 58-dimensional symmetric-tail manifold proves rank_Q<=673.
This last step is essential: a modular rank alone is not an upper bound
over Q. It is available because these are exact symmetric seeds with
the X18 guards, not arbitrary finite jets.

The primary code checks all seed residuals exactly and compares three
full random directional derivatives per prime against a separately
implemented dual-number evaluation. An independent Cartesian assembler
(X21 implementation archived read-only in X25) uses different monomial
ordering and forward polynomial differentiation on the cleared equations.
For every case/prime, it agrees on all 559,215 Jacobian entries and
independently returns rank 673. Its selected minor residues are

| Case | p=40009 | p=40031 |
|---|---:|---:|
| current_positive | 30786 | 32967 |
| current_negative | 296 | 2491 |
| shaped_current | 6639 | 26084 |

## 4. Consequence and reproduction

X18's rigidity theorem and X25's analytic global corollary apply to EACH
of these three actual toroidal equilibria. There is an ambient stage-nine
jet neighborhood at the indicated center such that every analytic
class-(b) full one-system solution with jet in that neighborhood has one
Euclidean symmetry on its connected analytic domain. If that perturbed
domain contains a compact connected regular pressure-level component,
the symmetry is rotational; hence the solution is axisymmetric, with
the axis allowed to move. Compactness is a hypothesis on the perturbed
solution, not an inference from a finite jet. The profiles may vary.

The stage includes p through spatial degree 9, B through degree 8,
C through profile degree 8, and D through profile degree 7, with pressure
recentered to p(center)=0. No assertion is made that arbitrary finite
stage-nine zeros extend to actual fields.

Reproduce from the repository root:

    SW_TIMEOUT=900 swarm/sw run X26 swarm/X26/gs_examples_certificate.py \
        > swarm/X26/runs/gs_examples_rank.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X26 swarm/X26/gs_examples_certificate.py --independent \
        > swarm/X26/runs/gs_examples_independent.txt 2>&1
    swarm/sw run X26 swarm/X26/gs_examples_certificate.py --replay
    swarm/sw run X26 swarm/X26/gs_examples_symbolic.py

Artifacts: `runs/gs_examples_rank.json`, `runs/gs_examples_independent.json`,
`runs/gs_examples_symbolic.json` and matching `.txt` logs. Every computation
has ended. All script writes are confined to X26.
