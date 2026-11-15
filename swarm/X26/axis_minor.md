# An explicit nonzero order-113 near-axis coefficient

Evidence: **LEMMA**, exact integer-polynomial nonvanishing from two
finite-field certificates. The modular valuations below are exact;
they are NOT asserted to equal the characteristic-zero valuation.

## 1. Statement and the fixed polynomial

Take the actual Solov'ev equilibrium

    psi=(R^2-1)^2+2R^2z^2, I=1, P=-12psi,
    B=(4Rz)e_R+(1/R)e_phi-[4(R^2-1)+4z^2]e_z.

For each real t, expand about the Cartesian center (1,0,t), and recenter
pressure to p(center)=0. Let Jc_9(t) be the full stage-nine Jacobian of
the cleared Cartesian equations

    F(curl B+D(p)B)+C(p)B+grad p cross B=0,
    div B=0,
    (C(p)B+grad p cross B).grad F=0,
    B.grad p=0.

The first five component equations are retained through spatial degree7,
and B.grad p through degree8. The unknown coefficients are p through
degree9 without its constant, B through degree8, C through profile
degree8 and D through profile degree7. Row and column order are those
of X25's independent assembler `MHS`, which is imported read-only.

Choose the 673 rows and columns in the FIRST record of the local file
`runs/axis_minor_source.json`. This is a preserved copy of X25's
independent certificate: the chosen minor at t=1/2 has residues5826 and
10055 modulo40009 and40031. The same row/column sets are used at both
primes in the present computation. Define

    A(t)=Jc_9(t)[chosen rows,chosen columns],
    Delta(t)=det A(t).

Then A(t) has entries in Z[t], each of degree at most20. The single
integer coefficient

    h_113=[t^113] Delta(t)

is nonzero. In fact

    h_113 = 25905 (mod40009),
    h_113 = 18025 (mod40031).

Thus ord_{t=0} Delta<=113 over Q. The calculation does not prove that
the coefficients below113 vanish over Q; their vanishing modulo two
primes is not enough for that conclusion and is not needed here.

This gives a concrete finite near-axis condition: a symmetric family
whose chosen determinant vanishes identically must in particular have
its analogous order113 coefficient equal to zero. At the displayed
elliptic-axis equilibrium this condition fails exactly. The genericity
argument applying this coefficient to varying analytic axis/profile
data is given separately in `genericity.md`.

## 2. Why the matrix entries have degree at most20

Use local coordinates (x,y,w)=(X-1,Y,Z-t). In the ordinary spatial Taylor
algebra, pressure p and all components of B are polynomials in t of
degree<=2. Their spatial coefficients are integers: the only spatial
inverse in B is

    1/((1+x)^2+y^2)
      = sum_{m>=0}(-1)^m(2x+x^2+y^2)^m,

truncated at a finite spatial degree. This has integer coefficients and
is independent of t. The background profiles are C=-12 and D=0.

Put H=C B+grad p cross B. Then F and H have t-degree<=4, as do their
spatial derivatives. Differentiate the cleared equations with respect
to every unknown jet coefficient.

The potentially largest degree in a force row is the D_k column

    F B p^k, k<=7,

of degree<=4+2+14=20. A C_k force column Bp^k with k<=8 has degree<=18.
All B and p derivative columns have smaller degree at this constant-C,
zero-D background.

In a cleared QS row, the potentially largest column is

    p^k B.grad F.

Although C_8 is an allowed unknown, p has zero spatial constant and
these rows are retained only through spatial degree7. Therefore the
k=8 column vanishes in those rows; the maximum nonzero k is7, giving
degree<=14+2+4=20. The remaining QS derivative columns have degree<=6.
The divergence/tangency rows also have lower degree. Hence degree20
is a genuine uniform upper bound, not an interpolation guess.

The cleared equations contain only integer polynomial operations and
spatial differentiation. This proves A(t) is an integer polynomial
matrix and makes reduction modulo either prime legitimate.

## 3. Exact interpolation and determinant valuation

The reproducer evaluates A(t) at the 21 distinct residues t=0,...,20.
A Vandermonde inverse over F_p reconstructs every coefficient of the
degree<=20 matrix polynomial exactly. Evaluations at t=23 and27 are
independent checks of the reconstructed matrix. No rank decision uses
floating-point arithmetic. The NumPy interpolation dot products have
at most21 terms of size<=40030^2, safely below the int64 bound; matrix
elimination uses FLINT finite-field arithmetic.

The determinant is computed locally as follows. For a square matrix
series M(t) whose constant term has rank r, choose invertible pivot
rows and columns and write, after those permutations,

    M(t)=[ B(t) E(t) ]
         [ C(t) D(t) ],  det B(0)!=0.

The determinant identity in F_p[[t]] is

    det M(t)=(permutation sign) det B(t)
             det(D(t)-C(t)B(t)^(-1)E(t)).

The Schur complement has zero constant term. A power-series solution
X(t)=B(t)^(-1)E(t) is formed recursively,

    X_k=B_0^(-1)(E_k-sum_{j=1}^k B_j X_{k-j}).

Dividing an n-by-n residual matrix with zero constant by t adds n to
the determinant valuation. Repeat the pivoting/Schur/division steps
until the residual constant matrix is invertible. Its determinant,
the pivot determinants at zero, and the permutation signs give the
leading determinant coefficient. The implementation keeps coefficients
through t^40. Input coefficients above degree20 are exactly zero;
Schur inversion generates the higher coefficients as needed.

At BOTH primes the initial constant matrix has rank664. The remaining
nine local elementary-divisor orders are

    5, 8, 8, 10, 12, 13, 14, 19, 24.

Their sum is113. The last division consumes only24 of the40 available
orders, so the final nonzero leading coefficient is certified with
16 unused orders. Every pivot index, rank, remaining precision and
accumulated valuation is retained in the result JSON. Consequently
Delta mod p has exact order113, with the coefficients stated above.
In particular the integer h_113 cannot be zero.

An exploratory run with working precision20 reached a one-dimensional
residual and exhausted its precision before deciding the last order.
The completed runs use40; no conclusion was drawn from the insufficient
run. This was a precision issue, not a positive or negative field result.

## 4. Reproduce and scope

    SW_TIMEOUT=900 swarm/sw run X26 swarm/X26/axis_minor_valuation.py \
        > swarm/X26/runs/axis_minor_valuation_40009.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X26 swarm/X26/axis_minor_valuation.py --prime 40031 \
        > swarm/X26/runs/axis_minor_valuation_40031.txt 2>&1

Each run takes about12 seconds in the recorded environment. All runs
have ended. Artifacts:

- `axis_minor_valuation.py` is the full reproducer.
- `runs/axis_minor_source.json` defines the fixed row/column minor.
- `runs/axis_minor_valuation_40009.json` and `_40031.json` store exact
  pivot/rank/valuation records and matrix-coefficient hashes.
- Matching `.txt` files show every interpolation and elimination stage.

This is a nonvanishing coefficient certificate at one actual equilibrium.
It is not a classification of all exceptional equilibria, not an exact
characteristic-zero determinant expansion, and not an existence claim
for fields represented by arbitrary finite stage-nine zeros.
