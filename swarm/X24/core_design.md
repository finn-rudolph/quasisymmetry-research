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
