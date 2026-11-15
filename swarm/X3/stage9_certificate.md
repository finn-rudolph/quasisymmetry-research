# Validating the stage-9 positive control

This document sets out a computer-assisted proof protocol for an exact finite jet, not a proof of an infinite formal series or a field with quasisymmetry on an open set. Numerical output is recorded separately; a successful run of `certify9.py` is needed to instantiate the inequalities below.

## Exact finite polynomial system

Chi is harmonic of degrees1..9, parametrized by its coefficients with z exponent0 or1. Harmonic continuation uses exact rational coefficients. The vector u has degrees0..8. This gives594 real unknowns. Stage9 imposes div u and [u,grad chi] through degree7, and u.grad chi=1 through degree8, giving645 scalar polynomial equations.

The exact polynomial identity

    div[u,B] + B.grad(div u) = 0,  B=grad chi, Lap chi=0,

holds. Retain all divergence rows, all dot rows, all x/y bracket rows, and only those z bracket rows whose monomial has z exponent0. This removes84 rows and leaves561.

If these561 rows vanish, div u vanishes through degree7. The identity then implies div[u,B]=0 through degree6. The x/y bracket components vanish through degree7, hence partial_z[u,B]_z=0 through degree6. Each discarded bracket coefficient is therefore zero: its z derivative has a nonzero positive integer coefficient. This proves exact equivalence of the reduced561-equation system and the full645-equation stage9 system in characteristic zero. No numerical rank assumption enters this reduction.

## Square slice and contraction

Choose561 columns by pivoted QR; hold the other33 coefficients equal to their specified decimal center values. All centers are exact real rationals given by decimal strings in `runs/certcenter_decimal.json`. Let f:R^561->R^561 be the retained polynomial equations on this slice, x0 the center, A0=Df(x0). Let C be the computed floating inverse, regarded as an exact matrix of binary rational numbers. We do not assume that this inverse is accurate.

Obtain outward bounds Y, Z, H with

    ||C f(x0)||_infinity <= Y,
    ||I-C A0||_infinity <= Z,
    ||Df(x0+h)-A0||_infinity <= H ||h||_infinity.

The script uses the larger valid bounds

    Y <= ||C||_infinity max_i |f_i(x0)|,
    H <= ||C||_infinity max_i sum_jk |partial_j partial_k f_i|

in the contraction formula (thus H includes C there). The Hessian is constant because f is quadratic. With radius rho=1e-40, verify

    q=Z+H*rho <1/2,
    Y+q*rho <rho.

The map T(x)=x-C f(x) is a contraction of the closed infinity ball into itself. Banach's fixed-point theorem gives a unique fixed point within this square slice and ball. Since ||I-C A0||<1, the square matrix C A0 is invertible, so C is invertible. Therefore the fixed point is a zero of f. The syzygy argument above then proves every stage9 equation exactly.

## Arithmetic bounds

Residual and Jacobian entries at the rational center are evaluated using mpmath interval arithmetic at110 decimal digits, with every coefficient introduced as an integer ratio. No float64 evaluation is used to bound f(x0).

Let A be the entrywise float64 midpoint of the interval Jacobian and E an outward entrywise bound for |A0-A|. Let P=fl(C A). For n=561 and epsilon=2^-53, set gamma_n=n epsilon/(1-n epsilon). The standard floating dot-product error bound gives

    |C A-P| <= gamma_n |C||A|.

The script bounds Z by the row sums of

    |I-P| + gamma_n/(1-gamma_n) fl(|C||A|)
          + epsilon*(I+|P|)
          + fl(|C| E)/(1-gamma_n).

The subtraction allowance is explicit. An additional factor1.00000001 bounds the remaining summation and scalar-rounding errors; it greatly exceeds all gamma bounds here. Positive matrix products use the same gamma correction. The computation assumes ordinary IEEE754 float64 round-to-nearest operations (including a conventional BLAS matrix multiply); the relevant magnitudes are far from overflow or meaningful underflow. C is not required to be a rigorously computed inverse: the norm test validates it.

## Excluding degeneracy and magnetic symmetry

The script evaluates G0=B0.grad|B|^2 and grad F x grad G over the entire coefficient box using110-digit intervals; a component interval separated from zero proves each required nondegeneracy for the exact zero.

For magnetic symmetry form the six coefficient columns of K.chi, where K ranges over three translations and three infinitesimal rotations. For a Euclidean Killing field K, [K,grad chi]=grad(K.chi). Thus a nonzero infinitesimal Euclidean symmetry of the retained magnetic jet would make the nonconstant coefficients of K.chi vanish. The script chooses a six-row minor and evaluates its determinant, summing the720 signed products with interval arithmetic on the whole coefficient box. A determinant interval separated from zero proves no such nonzero Killing field exists.

The conclusion concerns Taylor coefficients only. The finite harmonic polynomial itself is vacuum, but its displayed u only satisfies the quasisymmetry witness equations through the stated orders. Stage10 extension, convergence of any infinite formal extension, and nested compact tori are not consequences.

## Instantiated certificate (first successful run)

`runs/certificate9.txt` and `runs/certificate9.json` record a successful run on the center in `runs/certcenter_decimal.json`. Coarse outward bounds, deliberately rounded well away from the computed values, are

    ||C||_infinity <190000,
    max_i sum_jk |f_i,jk| <17440,
    max_i |f_i(x0)| <3.46e-79,
    ||I-C Df(x0)||_infinity <2.2e-6.

Consequently Y<6.6e-74 and H<3.314e9. At rho=1e-40,

    q <2.2e-6 +3.314e-31 <3e-6,
    Y+q*rho <6.6e-74 +3e-46 <1e-40.

The whole box has G0 in(-.021173,-.021172) and the first component of grad F x grad G in(-.145551,-.145549). The selected six-row Killing minor is in(1.0374e10,1.0375e10). All intervals are separated from zero. Thus, subject to the arithmetic implementation and its stated IEEE754 bounds, this is a validated computer-assisted existence proof for a real nonsymmetric stage9 jet. Under the swarm's reporting convention it is posted as a CLAIM with a written proof argument for referee review, since the final inequalities are computational.

Reproduce from committed decimal data:

    SW_TIMEOUT=1800 swarm/sw run X3 swarm/X3/certify9.py

No untracked M16 numpy array is needed for this command. The target finite jet is defined uniquely within the stated square slice and box; no claim that the decimal center itself solves the equations exactly is made.

## Stronger low-order symmetry check and dimension

The final rerun (`runs/certificate9_low.txt`, current `runs/certificate9.json`) restricts the Killing matrix to coefficients of K.chi of degrees1..4. Its six-row determinant lies in(-1.880,-1.879) throughout the same coefficient box. Thus non-symmetry is already visible using chi through degree5; it is not a free highest-degree artifact. A component of sym grad u is also interval-separated from zero. The earlier high-degree minor above is redundant and its older value is retained only in `certificate9.txt`.

The contraction test also certifies invertibility of the selected561-column Jacobian at the exact zero: throughout the ball, ||I-C Df||<1. The implicit-function theorem therefore gives a smooth33-dimensional local family of full stage9 solutions in594 variables. The equivalence of the retained561 rows and all645 rows proved above holds identically, so this is the dimension of the full stage9 solution variety near the certified point. Nondegeneracy and the low-order Killing minor persist on a sufficiently small neighborhood. This verifies the stage9 dimension in M16's count at one actual real solution; it supplies no information about the zero set of the stage10 extension conditions on that family.
