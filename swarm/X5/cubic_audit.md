# Cubic obstruction audit: numerical, not an exact theorem

At the negative-v exact seed of `exact_seed.md`, both real quadratic-null
transverse directions fail the cubic test in float64. This includes the full
stage-N cokernel, all second-order tangent freedoms, and tests of first-order
mixtures with the three known-family directions. The result is stable under
rho rescaling. An exact or interval certificate remains necessary for a theorem.

## Calculation

For F(y(t))=0 with y(t)=y+t v+t² a/2+t³ b/6+..., the equations are

    J v=0,
    J a+F''[v,v]=0,
    J b+F'''[v,v,v]+3F''[v,a]=0.

An affine-block right inverse gives one a. If W spans the left kernel of J and
K spans its tangent kernel, the third-order obstruction is the quotient of

    W^T(F'''[v,v,v]+3F''[v,a])

by the columns of 3W^T F''[v,K]. All derivatives are AD derivatives; the matrix
inverses and rank decisions use float64 SVDs. At stage12, K includes five low
directions and all42 invisible high-fiber directions (40 at stage11). There is
one resolved correction singular value; all remaining ones sit at the control
floor. No huge inverse of those numerical-null directions is taken.

The three explicit-family first-order directions f_i are also tested through
cubic polarizations at v+/-f_i and v+/-(f_i+f_j). After the same quotient their
linear, quadratic and cross contributions sit at the numerical control floor.
Thus they do not remove the observed obstruction at the resolved precision.

As usual for affine elimination, a smooth choice of high-fiber representative
removes invisible first-order high directions if the high rank is locally
constant on the low solution set. That is the rank regime used here, supported
by the observed gaps and M15's structural reduction. It is a stated hypothesis
of this numerical interpretation, not an independent exact rank theorem.

## Results

| Stage, rho | Cone0 cubic remainder | Cone1 cubic remainder | Controls |
|---|---:|---:|---:|
| 11, .3 | 1.170e-5 | 7.906e-8 | family6.5e-14; high corrections<=2.7e-12 |
| 12, .3 | 2.001e-5 | 1.716e-7 | family1.1e-13; family drift/mixed<=3.3e-12 |
| 12, .4 | 1.878e-4 | 8.688e-7 | family2.8e-13; family drift/mixed<=7.4e-12 |

The cone bases and unit tangent norms depend on rho; the absolute remainder
values need not agree. Their clear separation from zero and controls is stable.
The second-order correction solves have residuals<=1.2e-12. At stage12,rho=.3,
the one resolved tangent-correction singular value is1.929e-6; all other
singular values are<=8.4e-13. This is an obstruction in the quotient, not just
the failure of one arbitrary lift.

`seed_cubic.py` reproduces the calculation. Logs: `runs/seed_cubic_full11.txt`,
`runs/seed_cubic_full12.txt`, `runs/seed_cubic_r04.txt`. The stage11 log predates
the added first-order family-polarization checks; those checks are included in
both stage12 logs and in the current script.

## Interpretation and next exact task

The extra tangent cone survives quadratic compatibility but appears to fail at
cubic order. This gives a much sharper local explanation than an optimiser
plateau. It does not exclude non-symmetric solutions elsewhere, and it does not
turn the known translation-invariant field into a toroidal candidate.

The next proof task is exact cubic extension at both cone roots, with all lift
and first-order family freedoms retained. X4's independent full-MHS finite-field
calculation is the natural place to certify this. A statement that the local real
solution germ equals the explicit family would need further regularity/analytic
arguments; that statement is not claimed here.
