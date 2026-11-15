# An explicit exact order-four quotient, and where the decision stops

This reformulates the remaining K30 question; it does not solve it.

For generic reflection-planar S5 at K>=14, set g4(0)=lambda4=0 using
X1's proved local gauges. Discard only the eight unused high g4
coefficients and the c5,j5 constants proved irrelevant to Phi6. Let y
comprise g4 coefficients 1,...,K-8, c4's two sine constants and P3.
There are n=K-5 entries. All other inputs are lower data x. X1's proved
joint affinity gives the EXACT finite residual map

    F(x,y)=b(x)+A(x)y.

Choose n rows I for which A_I(x) is invertible. On this open chart,

    y(x)=-A_I(x)^(-1)b_I(x),
    H(x)=b_notI(x)-A_notI(x) A_I(x)^(-1)b_I(x).

A lower datum x in this chart has an S5 completion if and only if
H(x)=0. Necessity follows by solving the I rows; sufficiency follows
by substitution in every row. No row has been dropped by a numerical
rank tolerance. Cramer's rule expresses each H coordinate as an
augmented determinant divided by det(A_I). The denominators from the
tower units and det(A_I) must be saturated in any polynomial elimination.
The complement det(A_I)=0 requires other charts or separate rank-drop
analysis; it cannot be excluded by a certificate on this chart.

At K30 there are 124 residual rows and n=25 affine unknowns, leaving
99 compatibility equations H. Of these, 48 are the original Phi3/Phi4
rows, which do not involve y, and 51 come from Phi5/Phi6. The equations
are nonlinear in the remaining axis and order-two/three data. Rank
114 of the FULL Jacobian at a generic off-solution point is not an
inconsistency certificate for H=0 and gives no rank statement at its
zeros. Similarly an inconsistent linear fit at one lower datum is
not a global exclusion.

`reduced_chart.py` exports one row selection, its complete labels,
exact finite-field witness determinants, eliminated y values and all
99 remaining coefficients. It verifies selected rows vanish exactly,
the affine prediction agrees with an independent full-tower rebuild,
and all lower Phi3/Phi4 coefficients are unchanged. Both primes use
the SAME small-integer lower datum and SAME row selection. Nonzero
modular determinants give a nonzero rational minor at this datum,
because every denominator is a unit at those primes; this proves the
chart is nonempty. It says nothing about H having a real zero.

The unresolved step is a real zero of H at K30 with all required units
nonzero, or a saturated compatibility certificate covering all such
lower data AND all rank-drop charts. This lane has neither. Arbitrary
sigma/kappa profiles remain essential: the circular/reciprocal family
excluded separately is only a restricted subset of these inputs.

## Fully normalized lower-data count at K30

On each sigma1!=0 stratum, the five coordinate gauges and the similarity
normalization reduce to g2(0)=g4(0)=lambda2=lambda4=j3=0 and sigma1=+/-1.
All inactive coefficients may be set to zero. After eliminating the25
affine y coordinates, a K30 pivot chart has exactly89 remaining inputs:

* sigma_2,...,sigma_29 (28);
* kappa_0,...,kappa_28 (29);
* g2_1,...,g2_27 (27);
* j1,c2_s2,P1,c3_s1,c3_s3 (5).

Thus this chart asks for a real zero of99 rational compatibility
expressions in89 normalized variables, with unit and pivot-determinant
conditions. This is a count, not independence or nonexistence. The
normalizations are justified by radial_gauge.md, scale_normalization.md
and the X1 time-gauge proof; solution_rank_bound.md proves the associated
six zero-set directions are independent. The optional
X14_NORMALIZED_CHART=1 witness test retains all equations and selects
an exact nonzero pivot minor at a normalized integer point.

## Conditional S4 quotient: 36 equations on 26 parameters

There is a still smaller LOCAL formulation when the normalized S4
Jacobian has full row rank. The active, six-normalized S5 input space
has dimension4K-6. The Phi3/Phi4/Phi5 subset has4K-32 rows. At a zero
where these rows are independent, the analytic implicit function theorem
therefore gives a26-dimensional S4 solution chart. The remaining Phi6
conditions are2(K-12) analytic functions on that chart. AtK30, this is
36 equations in26 local parameters.

This dimension statement is conditional on regularity, not an explicit
elimination or an existence theorem. It follows by subtraction of the
proved input/row counts; analyticity follows from the rational tower on
its unit domain. The actual K30 chart has not been constructed in this
lane. Globally one must still analyze points where the S4 Jacobian loses
rank and different implicit-function charts/branches. The S4 numerical
correction experiment uses a local right inverse but does not by itself
produce a validated K30 quotient.
