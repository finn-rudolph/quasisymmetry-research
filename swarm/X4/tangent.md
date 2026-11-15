# Full MHS tangent calculation: definitions and evidence limits

The base is Lemma E at A=alpha=k=1, ell=-3/4, (x,y,z)=(1,0,0), with
u=-curl B and n=B/|B|. The amplitude |B|(0)=5/4 is rational, so all Taylor
coefficients of B,u,n,beta are rational. Computation uses exact finite fields.

At the base B=(0,1,-3/4), u=(-1,1/4,-1), n=(0,4/5,-3/5), C=1 and D=0.
The direction invariants are tau=-16/25, div n=48/125, |kappa|^2=10496/15625,
and n(u.n)=192/625; all required nondegeneracies hold.

## Unknowns and equations

M14's F1 is imposed first:

    n.n=1, S_u n=0, div u=0, [u,n]=0.

Its level M has u coefficients through degree M+1 and n through degree M;
the first three equations are tested through degree M, [u,n] through degree M-1.
This is exactly the imported M14 Rows/Cols convention, not a new truncation.
Let K be its full linearized kernel at the base. Introduce a completely general
scalar amplitude variation delta beta through degree M, independent of K. With
B=beta n, impose the following additional equations:

    div B=0, u(beta)=0,
    curl F=0, u.F=0,             F=(curl B) cross B.             (1)

The first two and last equations are tested through degree M-1; curl F through
degree M-2. A curl-free F has a local potential p; B.F=0 automatically, while
u.F=0 says u(p)=0. Conversely a strong-QS MHS pair with p constant on its QS
surfaces satisfies (1). In conjunction with F1, u(beta)=0 also gives [u,B]=0
and S_u B=0. No pressure profile or C,D profile is held fixed. Pressure's additive
constant is not counted. A constant scaling of the unnormalized u remains a gauge.

`mhs_tangent.py` forms the derivative of (1) restricted to K plus all amplitude
coefficients. The right kernel of this second matrix is the tangent of the full
truncated system. The cutoff is conservative: every formal exact solution gives
a vector in it. Extension to larger M, not a large low-order kernel alone, is the
relevant test. The reported projection uses u through degree L+1, n and beta
through degree L; the physical B projection uses degree L.

## Symmetry test

The base B has exactly one infinitesimal Euclidean symmetry, partial_z: the images
L_eta B of all six Killing fields have rank five on the tested jets. A variation
delta B preserves a possibly changing Killing generator partial_z+epsilon eta
to first order precisely if

    partial_z delta B + L_eta B = 0.

The obstruction dimension is rank([E,D])-rank(E), where E contains Killing images
and D contains z-derivatives of tangent B jets. It detects symmetry breaking modulo
all infinitesimal Euclidean motions of the generator, not just explicit z dependence.

## Checks and current results

`check_tangent.py` independently checks the MHS derivative against degree-five
polynomial interpolation in an auxiliary epsilon; F1 is checked by exact centered
differencing (its degree is two). All six Euclidean motions, field scaling, and
u scaling satisfy the derivative. Base residuals are zero at every tested level.

At p=67108859:

| M | L | F1 projected dimension | full projected dimension | B dimension | breaking |
|---|---|---|---|---|---|
| 6 | 4 | 49 | 32 | 31 | 22 |
| 10 | 5 | 26 | 11 | 10 | 1 |
| 12 | 5 | 21 | 11 | 10 | 1 |

These are CLAIMs with exact finite-field evidence, not real existence theorems.
The M=12,L=5 row is reproduced with exactly the same dimensions at p=33554393.
Full tangent data, including high-degree kernel directions invisible in this
projection, are saved in compressed NPZ files in `runs/`. Individual files stay
under the protocol's 2 MB limit. The second prime and second-order extension are
in progress. A successful finite-field second-order lift will still not establish
a convergent real family or nested tori.

The base has a regular all-orders L5 chart representation (`chart_seed.md`), so
there is no chart-singularity explanation for these jets. It is itself excluded
by the magnetic symmetry and the absence of compact pressure surfaces.

## Quadratic obstruction, with all lift choices

For a first-order kernel vector v, extension x=x0+epsilon v+epsilon^2 w requires

    J w + Q(v,v)=0,

where Q is the coefficient of epsilon^2 (not the full nonlinear residual at x0+v).
`second_order.py` evaluates Q explicitly; `check_tangent.py` verifies it by independent
degree-five interpolation in epsilon. The F1 and MHS maps together have degree at
most five in the chosen n,u,beta coordinates.

At M12,p33554393 the first selected breaking lift passes F1 but fails MHS. This
does NOT exclude all lifts or all mixtures. `batch_obstruction.py` therefore picks
an 11-dimensional complement to the high-jet kernel and computes EVERY low-low and
low-high Hessian product. It eliminates F1 with all these right-hand sides together,
then eliminates the amplitude/force matrix, obtaining an exact linear cokernel map.

At M10,p67108859, the 23 high-kernel directions start at degrees (u,n,beta)=(10,10,9).
All high-high products vanish by degree. There are 66+11*23=319 remaining products.
The full quadratic obstruction has rowspace rank one and is independent of every
high-jet choice. It is a rank-two quadratic form on the 11-dimensional low tangent,
not the square of its symmetry-breaking coordinate. Its dependence is entirely
through the two drift parameters (lambda,omega)=(A'(z),ell'(z)), after removing
axis-translation/tilt gauges (`physical_obstruction.py`).

The M10 form is anisotropic over the first tested field, but that is NOT a real
positivity proof. Indeed the M12 calculation at p33554393 has the same rank-two
obstruction, also anisotropic, whereas M10 at p16777213 reproduces the dimensions
and has a SPLIT quadratic. Independent three-prime rational reconstruction gives

    963926 lambda^2 - 4874415 lambda omega - 1598350 omega^2.       (2)

The two-prime reconstruction was reproduced unchanged at the third prime. This is
still a reconstruction, NOT an exact characteristic-zero certificate. Its real
form is indefinite. X5 independently reports an indefinite quadratic in the chart
at stages11/12 (bulletin19:47/49), agreeing with this interpretation.

M14 at p16777213 again has full projected dimension11, B dimension10, breaking
dimension1. Selecting lambda=1 and omega=4539082, a root of (2) in this field, gives
a FULL second-order lift, checked coefficientwise. Thus force balance does NOT
kill every symmetry-breaking tangent direction at second order in these truncations.
All three orders epsilon^0, epsilon^1, epsilon^2 vanish through the cutoffs above;
the data are `runs/second_M14_p16777213_cone0.npz`. The zero test for a random selected
breaking vector was misleading if read as exclusion: the mixed quadratic-null
directions must be tested instead.

`higher_order.py` attempts further deformation orders. At order r it is allowed to
change the preceding coefficient by any full kernel vector k. This preserves order
r-1 and contributes the polarized Hessian Q(v+k)-Q(v)-Q(k) at order r. The script
solves for both this freedom and the new order-r coefficient, then directly
re-evaluates the two affected orders. This is more permissive than freezing the
arbitrary second-order lift.

## Completed higher-order result

The projected dimensions (full11, B10, breaking1) are reproduced at M10 with
primes16777213 and4194301, at M12 with primes67108859 and33554393, and at M14
with prime16777213. At M14 the generic tangent does not close at second order,
but a quadratic-null mixture does. That mixture fails at third order even after
every homogeneous change of its second-order lift.

The stronger exhaustive audit at M10 tests BOTH quadratic-null roots at BOTH split
primes16777213 and4194301. Each root has a verified second-order lift. Each has a
nonzero cubic quotient obstruction after all second-order lifts, all23 high
first-order coefficients, and the k-family drift are included. The eight exact
equation symmetry directions are quotiented as explained in `cubic_audit.md`.
The high-coefficient dependence vanishes and the remaining k-polynomial ideal has
gcd1 in all four cases. No cubic lift in this gauge-fixed problem survives.

This is a CLAIM with exact finite-field evidence, not a characteristic-zero
nonexistence theorem. X5's independent chart/AD calculation sees the corresponding
nonzero obstruction at both real roots, with numerical controls; see its
`result.md` Section4. The two formulations agree on the qualitative outcome.

`check_formal.py` independently verifies the cubic coefficient evaluator by
degree-ten polynomial interpolation in epsilon on random jets. `summarize.py`
checks the complete four-case audit set. All runs ended normally.
