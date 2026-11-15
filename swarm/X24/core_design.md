# X24: an exact finite-stage polynomial core and a conditional finite-type reduction

This file does **not** claim that a real solution, a formal solution, or a field exists.
It gives (i) a fully specified stage-11 algebraic problem at one rational second jet,
(ii) its exact affine reduction to low coefficients, and (iii) the additional rank
hypothesis needed to turn a finite-stage rank result into a finite-type theorem.
The generation-four computation and any certificates for that hypothesis belong in
X24's main theorem, not in the unconditional claims below.

## 1. Exact fixed second jet

Use M19's levels, and fix every coefficient of levels 1 and 2 to the following values:

```
p = x - 2 y z - z^2 + (terms of level >= 3),
B = (2y+2z, -y+2z, 1+x+2y+z) + (terms of level >= 3),
C(p) = 2 + 0*p + (profile terms of level >= 3),
D(p) = 0 + (profile terms of level >= 3).
```

Here a degree-j coefficient of B has level j+1, c_j has level j+1, and d_j
has level j+2. The displayed second jet is a point of Z_2 over Q:

- B0=e_z, grad p0=e_x, u0=(0,-1,2), curl B0=(0,1,-2), div B0=0.
- `u0 . grad F0 = (0,-1,2).(2,4,2)=0`.
- `d_z p2 + B1_x = -2y-2z+2y+2z=0`.

C'(0)=D(0)=0. Therefore the normalized strain at the point agrees with S_u:

```
S_u(0) = [[0,5/2,0],[5/2,0,0],[0,0,0]].
```

Thus the strain is nonzero without an extra saturation variable. Also G0=2.
The remaining U guard is W0 != 0. For this fixed second jet,

```
W0 = det(grad F, grad G, B)(0)
   = 8 + 4*b_z,(0,1,1) - 8*b_z,(1,0,1).
```

The b's in this formula are ordinary Taylor coefficients of the quadratic part
of B_z (both have level 3). In the manifest variable naming they are
`B2_0_1_1` and `B2_1_0_1`. Over the reals, G0 != 0 and W0 != 0 are the desired U
guards for solutions. This is a restricted second-jet slice; nothing here
excludes or constructs other second jets.

## 2. Polynomial equations: no inverse series and no lost components

Let

```
F = B.B,
N = C(p) B + grad p x B,
A = F curl B + N + D(p) F B,
H = div B,
P = B.grad p,
R = N.grad F.
```

For every level l=1,...,11 impose

```
[A]_(l-2)=0, [H]_(l-2)=0, [R]_(l-2)=0       (l>=2),
[P]_(l-1)=0.
```

All profiles are Taylor polynomials to the levels stated in M19. Because F0=1,
multiplication by F is an invertible triangular operation on truncated power
series. These equations are exactly equivalent to M19's E1,E2,E3,Q equations
through stage 11. This equivalence is over Q or any field, and does not require
inverting any polynomial in the unknown higher coefficients.

There are 1218 unfixed coefficients, all of levels 3 through 11. The raw system
has 1386 coefficient equations; nine equations at levels 1 and 2 vanish
identically for the fixed second jet.

The rows `A_z` at monomials with positive z exponent can be dropped inductively,
provided all lower-level equations and all R rows are retained. To see this,
write E1=A/F, Q=R/F in M19 identity (I1). At level l, all terms in the degree-(l-3)
part of div A other than `div[A]_(l-2)` depend on lower-stage equation values.
Thus div[A]_(l-2)=0 once those equations vanish. Since the coefficient of
`d_z A_z` at a monomial with z exponent k-1 is k times the coefficient of A_z
at exponent k, the discarded row is determined by the two retained transverse
components. This is valid in characteristic zero; over F_p require p>11.
There are 165 such rows in stage 11, of which 20 are at levels <=6.

No Groebner basis, unit ideal, real root or empty-variety conclusion is asserted.

## 3. Unconditional low-jet core for stage 11

Put z = all coefficients of levels 3,...,6 and y = all coefficients of levels
7,...,11. After the preceding syzygy removal and omission of the nine fixed
zero rows, the stage-11 equations are exactly

```
q(z)=0,                    202 equations in 238 low variables,
M(z)y+b(z)=0,              1010 equations in 980 high variables.
```

The counts of high variables by level are 122,155,192,233,278. The original
stage-11 coefficient equations have degree at most 5 in the unfixed variables.
The first 202 equations are quadratic or linear. Entries of M are quadratic at
most: its level-7 columns have degree <=2, its level-8 and level-9 columns have
degree <=1, and its level-10 and level-11 columns are constant. Entries of b
have degree <=5.

Proof of the degree and affinity bounds. Give a level-l coefficient weight l-1.
Every monomial in a level-l equation above has weight at most l-1. Fixing the
second jet replaces weights 0 and 1 by constants, and every remaining variable
has weight >=2. Hence a stage-11 equation has ordinary degree <=floor(10/2)=5.
Two high variables would have total weight >=12 and cannot occur. A coefficient
multiplying a level-j high variable has remaining weight <=10-(j-1), giving
the stated bounds on M. For low rows the maximum weight is 5, so degree<=2.

Consequently the exact finite-dimensional nonlinear consistency core is

```
q(z)=0,
rank M(z) = rank [M(z) | -b(z)],
W0(z) != 0.
```

This is an explicit rank-stratified algebraic problem in 238 coordinates. On a
chosen nonzero rank-r minor it can equivalently be written as rational Schur
complement equations, with the pivot determinant inverted. It is **not** safe
to assume the sampled rank of M on every point. Keep all rank strata, or state
precisely which minor chart is being treated. The equivalent polynomial model
with the 980 affine auxiliaries is often the safer input for an algebra system.
Adjoin a variable `sat` and equation `sat*W0-1=0` to impose U; the saturated raw
polynomial model then has 1219 variables.

M19's sampled rank953 of this 1010x980 high matrix gives57 compatibility
conditions and27 affine tails *at those sample points*. It is not used in any
of the equivalences or size/degree assertions above. In particular it does not
supply a universal 57-equation core or a nonexistence proof.

## 4. Saved equations and checks

`core_export.py` writes the equations as an exact arithmetic circuit over Q
(all constants happen to be integers). The manifest is
`runs/core_stage11.json`; its ordered node list is in the 25 compressed chunks
`runs/core_stage11.nodes_0000.json.gz` through `...0024.json.gz`.
Each chunk is far below the repository's 2 MB per-file limit; total compressed
node data are 2,388,896 bytes. The circuit has 619361 nodes.

Each node is one of

```
["c", integer], ["v", variable_index], ["+", earlier_node, earlier_node],
["*", earlier_node, earlier_node].
```

The manifest records every variable's level/component/monomial and each
coefficient equation's root node, level and syzygy-drop flag. It also records
the W root. Thus it stores all polynomial equations exactly, without expansion.
To obtain an ordinary algebra-system input on a large-memory machine, evaluate
the circuit with polynomial generators replacing the variable nodes (over Q
or F_p), retain the specified root polynomials, and adjoin `sat*W-1`. To obtain
M and b, set high variables to zero for b and differentiate the root circuit
once with respect to each high variable; the derivative is independent of all
high variables by the proved affinity bound. No series geometry code is needed
to interpret the saved artifacts.

Reproduction, within this lane's rules:

```
SW_TIMEOUT=600 swarm/sw run X24 swarm/X24/core_export.py --stage 11 \
  --trials 3 --prime 32003 --also-prime 32009 --tag core_stage11 \
  > swarm/X24/runs/core_stage11.txt
```

The circuit builder asserts the degree<=5 and high-degree<=1 bounds for every
row. It independently evaluates all1386 rows and W at three random full jets
at each of p=32003 and32009, comparing them with M19's `Cart` implementation
using inverse series. All checks passed. Construction is exact over Q by the
polynomial formulas; these implementation checks are exact finite-field tests,
not a rational identity certificate for the code or evidence of field existence.

## 5. Conditional passage from one finite block to all orders

The following logical route can avoid proving an n-dependent transfer formula.
Let x denote a full variable-base fifth jet, including the profile Taylor
coefficients, and let stage10 be written as an affine system in levels6,...,10:

```
M10(x)y + b10(x)=0.
```

If, on a specified rank patch, every vector in ker M10 has zero level6 part,
then the level6 coefficients of a solvable jet are rational functions f(x).
For a formal/analytic solution remaining in this patch, recentering at a nearby
base point gives the same relation at every point. Total differentiation
therefore determines all higher coefficients recursively from the fifth jet.
For profiles the recentering rule is essential:

```
partial_i c_k = (k+1)c_(k+1) partial_i p,
partial_i d_k = (k+1)d_(k+1) partial_i p.
```

Together with ordinary differentiation of p and B coefficients, the rational
sixth-level function closes a first-order system on fifth-jet states. This
proves uniqueness of formal solution germs on that patch, but does not prove
existence: the three total-derivative vector fields and the low equations must
still satisfy all compatibility conditions. Differentiating the stage10
identity shows that a stageN jet (N>=10) has its levels through N-4 determined
by its fifth jet, with the last four levels still subject to affine equations.

A pointwise rank calculation alone does **not** produce the required open
patch. One needs a structural bound on the rank of the columns of levels7,...,10
(or an equivalent constant-rank statement on the solution locus), together
with a nonzero minor certifying the necessary extra rank from level6. For
example, a target column (1,0)^T and other columns (0,1)^T,(t,0)^T determine the
target uniquely at t=0 and not when t!=0. A universal 26-dimensional tail
kernel would supply the needed upper bound in the MHS stage10 block, if proved.
This issue must be settled separately before calling the generic four-generation
observations a finite-type theorem.

## 6. Smaller stage-10 core at the generic second jet

The additional CLI choice `--seed generic` uses precisely the fixed second jet
of `rational_lowjet.py generic`:

```
p=x+x^2+2xy+3y^2-xz-yz-z^2 + higher,
B=(x+y+2z, -4x-2y+2z, 1+x+2y+z) + higher,
C=2+p + higher profile terms, D=3 + higher profile terms.
```

It has G0=2 and normalized strain
`H=[[4,-1,0],[-1,-4,0],[0,0,0]]`. Its W guard is
`84+4*B2_0_1_1-8*B2_1_0_1`. Both fixed second jets satisfy Z2 exactly.

`runs/core_stage10_generic.json` and its17 compressed node chunks save this
stage10 system. There are940 variables:145 of levels3,...,5 and795 affine
variables of levels6,...,10. After fixed zero rows and the stated divergence
syzygies are removed, there are116 low rows and800 high rows. All equations
have degree<=4; all high-variable dependence is affine. The saved circuit has
416701 nodes and1,615,720 compressed node bytes. Three random comparisons at
each of p=32003,32009 passed, as recorded in `runs/core_stage10_generic.txt`.

On the regular rank769 patch established by the main X24 finite-type argument,
this high block has31 compatibility equations. Thus an exact nonlinear core
is the116 low equations plus31 Schur complement equations in145 coordinates.
The exact29-parameter polynomial chart in section9 removes those116 low
equations, leaving31 equations in29 parameters. The count alone proves nothing
about their joint zero set; algebraic independence is not asserted.

The universal26-dimensional tail proof and the nonzero769 minor are required
for this statement; the previous conditional rank warning cannot be replaced
by a rank observation alone. The root's theorem and transfer Lemma R/R10 supply
those ingredients. The exact low fifth jet in
`runs/rational_generic_Z5.json` certifies that the minor patch is nonempty;
it is not asserted to satisfy the31 compatibility equations.

## 7. Universal-base artifact for differentiation and all-order recurrence

`--seed unfixed` leaves **all** coefficients, including levels1 and2, variable.
`runs/core_stage10_unfixed.json` and its25 compressed chunks contain964
variables:169 fifth-jet coordinates and795 higher affine coordinates. There
are1045 raw rows, or125 low rows and800 high rows after syzygy removal.
The root equation degree is at most12; the high-variable degree is at most1.
The circuit has624900 nodes and2,331,942 compressed node bytes. Independent
Cart comparisons at three full random jets at each of p=32003,32009 passed.
Here random jets are deliberately not solutions of the low equations.

The larger ordinary degree occurs because the formerly fixed coefficients
have weight0 or1. For example the coefficient of `D(p)FB` may contain a
profile coefficient, eight factors of the linear pressure coefficient and
three field coefficients. The high-affinity weight argument is unchanged.

The universal manifest also saves polynomial roots for F0,C0,G0,W0,
`|grad p0|^2`, and a squared norm of the numerator of the normalized strain.
Explicitly, let N=CB+grad p cross B and alpha=(C'-D)/C. The numerator is

```
Hnum_ij = C0*F0*(partial_j N_i+partial_i N_j)
          - C0*(N_i partial_j F+N_j partial_i F)
          - (c1-d0)*F0*(N_i partial_j p+N_j partial_i p),
H_ij = Hnum_ij/(2*C0*F0^2).
```

All quantities in this display are evaluated at0. The norm guard is the sum
of the nine Hnum_ij squared. These squared norms characterize nonvanishing
over the reals; a nonzero complex or finite-field isotropic tensor may have
zero norm, so such a saturation is a restricted complex chart. G0 and W0
are the full variable-base polynomials, not the normal-form specializations.

This universal artifact must be used for total differentiation. Differentiating
the fixed-second-jet models as if their constants stayed fixed would incorrectly
remove the base-point translation directions.

## 8. Explicit Schur and recurrence recipe; stage11 without expansion

`runs/core_recurrence_recipe.json` records the following algorithm and its
artifact references. The retained minor is given in
`runs/core_retained_minor.json`; the original full-row certificates are in
`runs/finite_type_certificates.json`. All row and column indices refer to
M19's original Cartesian row and column ordering, which is the same ordering
used by the universal manifest.

**Important row convention.** The saved polynomial roots are A=F E1 and R=F Q,
whereas the certified minor was calculated for E1 and Q. Before using its
selected row indices, divide these two coefficient series by F. Compute the
inverse series by

```
I_0=1/F0,
I_m=-(1/F0) sum_(0<a<=m) F_a I_(m-a).
```

This is a rational circuit with only F0 inverted. Multiplication by I recovers
the original E1 and Q series. The E2 and E3 roots need no change. Dropping
syzygy rows is an equivalence only together with the low equations, as proved
above. Do not apply the original minor's indices directly to the cleared rows
and assume its determinant is unchanged.

Let x be the169 universal low coordinates, y the795 high coordinates, and
write the retained high equations as M(x)y+b(x)=0. Let I,J be the selected
769 rows and769 columns of the retained minor, K its26 complementary columns,
and Delta=det M_IJ. Adjoin Delta!=0 and all regular-patch guards. Then

```
y_K=eta                      (26 affine tail parameters),
y_J=-M_IJ^{-1} b_I-M_IJ^{-1} M_IK eta,
c(x)=b_Ic-M_Ic,J M_IJ^{-1} b_I=0        (31 equations).
```

On the rank769 patch, the coefficient of eta in the31 remaining rows is zero.
The projection of y to its93 level6 coordinates is independent of eta; these
93 rational functions are f6(x). All93 level6 columns occur among J, because
kernel vectors have zero projection there. This gives an exact explicit
matrix-inverse circuit, without expanding any determinant or numerator.
The construction uses only a nonzero pivot, so it preserves every component
on that specified chart.

For stage11, generate the universal stage11 coefficient equations with
`build(11,'unfixed')` from the same checked builder and insert the preceding
stage10 parametrization. Alternatively use the36 coefficients of M19's
Phi_7, which omit the level11 unknowns exactly. Since level6 is already a
function of x and all remaining eta directions start at level7, these36
conditions are affine in eta:

```
q_low(x)=0, c(x)=0, A11(x) eta+b11(x)=0.
```

This is a finite exact stage11 core with169 nonlinear coordinates and26
linear auxiliaries, or145 nonlinear coordinates on the fixed generic second
jet slice. It does not require expanding the rational f6 or taking a
Groebner basis. Further reduction to19 stage11 conditions requires working
on an additional rank17 minor chart of A11; that rank statement and a chosen
minor must be supplied if the19-equation version is used. Retaining all36
conditions and26 affine auxiliaries preserves all rank strata and is safe.

Finally define the three rational total-derivative vector fields on the169
low coordinates. For ordinary Taylor coefficients,

```
V_i(p_m)=(m_i+1) p_(m+e_i),
V_i(B_j,m)=(m_i+1) B_j,(m+e_i),
V_i(c_k)=(k+1)c_(k+1) p_(e_i),
V_i(d_k)=(k+1)d_(k+1) p_(e_i).
```

Whenever the right side has level6, substitute f6. Repeated application then
constructs all higher coefficients. Existence still requires preservation of
the low equations and all compatibility conditions, including commutation of
the three vector fields. An algebraic Noetherian closure can, in principle,
turn their differential closure into finitely many equations on a localization
of the low-coordinate ring; neither the stabilization order nor those fully
expanded equations have been computed here. The saved recurrence is an
explicit handoff, not an all-order existence or nonexistence certificate.

## 9. Exact polynomial29-parameter chart and final handoff size

`chart29_export.py` constructs and verifies a polynomial parametrization of
**every** stage5 jet at the generic fixed second jet of section6. Its artifact
`runs/chart29_generic.json` contains all169 coefficient polynomials, including
the24 fixed coefficients, in29 free parameters. The polynomials have degree
at most2, with2167 terms in total. The file is164876 bytes. All M19 equations
through stage5 vanish identically as rational polynomials in the29 parameters;
this is an exact Q computation, not a point-sampling check.

Here is a constructive proof of coverage and the parameter count. Every
symbol matrix is constant because the first jet is fixed.

1. Solve the level3 equations with kernel K3 of dimension10. In a fixed symbol
   basis this is an affine polynomial map. Solvability at level4 is the one
   scalar Phi0=0, affine in these10 parameters. Its chosen coefficient is-24,
   so one parameter is uniquely eliminated and9 remain.
2. Solve level4 with its11-dimensional kernel K4. Solvability at level5 is
   Phi1=0, three equations affine in those11 new parameters. The selected
   3x3 coefficient matrix has determinant-73728. Thus three parameters are
   uniquely eliminated and8 remain. The right sides can be quadratic in the
   nine earlier parameters. This rank3 is also consistent with the pressure
   stream spanning P1(x,y), and one nonplanar image when H!=0.
3. Solve level5 and retain its12-dimensional kernel. There are no further
   constraints in Z5, giving9+8+12=29 parameters.

All particular solutions, symbol bases, pivot matrices and eliminations are
exact over Q. The script records the constant symbol-pivot determinants
-12288,-20639121408,35059533538614312960 and the complete transfer matrices.
Only nonzero constants are divided by. Conversely, every solution decomposes
uniquely into the selected particular solution and kernel coordinates at each
step; the four eliminated coordinates are recovered uniquely from the
compatibility equations. Thus no algebraic component of this fixed-second-jet
Z5 is omitted. The parametrization and its triangular inverse are polynomial.

The degree bound follows from weights: the lowest free parameter has weight2,
and a level5 equation has weight at most4. The level4 compatibility elimination
introduces only quadratic expressions in those lowest parameters. No later
operation raises the degree beyond2. The exact output verifies this bound.
The coefficient-denominator least common multiple is480. The saved chart can
be reduced modulo primes other than2,3,5; for the entire stage11 workflow use
p>11 and also require the retained pivot determinant nonzero at the candidate.
A nonzero minor at the rational reference point does not authorize removing
its zero locus in a global decision: that locus is outside this chart's
finite-type conclusion and remains a separate problem.

Substitute these polynomials for the low coefficients in the stage10 generic
circuit. Keep its795 high coefficients as affine variables, and use the
retained769-minor Schur recipe of section8. The resulting explicit nonlinear
core is **31 rational equations in29 parameters**, together with W!=0 and
the retained-minor guard. The saved equation data are the polynomial chart,
the exact coefficient circuit, and the selected minor: evaluating the stated
matrix-inverse circuit specifies each of the31 equations uniquely, without
expanding a large determinant.

For stage11 on the same fixed second jet, the saved matching artifact is
`runs/core_stage11_generic.json` plus27 compressed node chunks. Its664003
nodes store all stage11 equations; three random comparisons at each of
p=32003,32009 passed. It has degree<=5 before substitution, with affine
levels7,...,11. The older `core_stage11.json` artifact uses the different
simple second jet and is an additional slice, not the one certified by the
finite-type minor.

After the29-parameter chart and stage10 Schur parametrization are substituted,
the safe stage11 handoff is

```
31 equations in29 nonlinear parameters,
36 further equations affine in26 tail parameters,
W!=0 and the selected769-minor!=0.
```

The36 equations can be obtained as Phi7 using M19's explicit formula, or by
eliminating the constant level11 symbol block from the saved stage11 equations.
No generic rank17 assumption is needed for this handoff. A31+19-equation
version without those26 affine auxiliaries requires an additional certified
rank17 pivot; it is not included or presumed here.

This completes the equation handoff without a large-memory Groebner run.
The real zero set has not been decided; a full factorization of every
second-generation degeneracy has not been obtained; finite jets are not
fields. No numerical or finite-field rank observation substitutes for these
open decisions.
