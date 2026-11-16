# Direct second-transfer theorem at the three levels needed for stage ten

Evidence: exact rational polynomial identities and nonzero minors, with
a complete finite-level rank argument below. The independently constructed
matrices are saved in `runs/transfer_direct_n6.matrix.json`,
`runs/transfer_direct_n7.matrix.json`, and
`runs/transfer_direct_n8.matrix.json`. Their certificate summaries are
the corresponding files without `.matrix`. No theorem for all n is claimed.

## 1. Setting and precise statement

Fix the generic rational second jet used by X24:

```
p=x+x^2+2xy+3y^2-xz-yz-z^2+...,
B=(x+y+2z,-4x-2y+2z,1+x+2y+z)+...,
C=2+p+..., D=3+... .
```

In the polynomial Z5 chart let

```
a=k3_6, b=k3_7, L=a-4b-42, W=216-8a+16b.
```

The first jet is `B0=e_z`, `dp0=e_x`, `u0=(0,-1,2)`; `C0=G0=2`
and the normalized strain is the fixed nonzero tensor
`[[4,-1,0],[-1,-4,0],[0,0,0]]`.

Let K_n be the level-n symbol kernel. Its first-transfer kernel has
dimension seven. Let T2_n denote the obstruction to extending one of
these seven directions two levels, modulo the changes obtainable from
the next level's symbol kernel. It is a linear map out of a seven-
dimensional space, with coefficient polynomials in the lower jet.

**Theorem DT.** For each n in {6,7,8}, the direct quotient matrix M_n
constructed below depends only on a,b and has rank

```
rank M_n = 6 when L!=0,
rank M_n = 5 when L=0.
```

This holds at every a,b over every characteristic-zero field. In the
saved direct basis its kernel is

```
L!=0: span{e},
L=0:  span{e,v_n},
e=(0,0,0,0,0,1,0),
v_n=(n*(n-1)/2,n,1,0,0,0,0).
```

Thus the first-transfer junk has precisely one second-generation
survivor off L, and precisely two on L, at all three levels needed
to eliminate high junk through stage ten. The matrices and rank
identities exist algebraically even at lower data not admitting a
higher solution. Their interpretation as extension obstructions uses
the usual lower compatibility equations. The theorem neither asserts
that those equations have a solution nor that a finite jet extends
to a field.

## 2. Direct construction without a nonlinear high-jet model

Put

```
F=B.B, N=C(p)B+grad p cross B,
A=F curl B+N+D(p)F B,
E2=div B, E3=B.grad p, R=N.grad F.
```

These are X24's polynomial cleared equations. Since F0=1, they are
equivalent stage by stage to the original E1,E2,E3,Q equations.

For a variation `(q,bvec,Gamma,Delta)` of the pressure, magnetic field,
and the two profile functions at their old argument, define

```
dC=Gamma(p)+C'(p)q, dD=Delta(p)+D'(p)q,
dF=2B.bvec,
dN=dC B+C bvec+grad q cross B+grad p cross bvec.
```

Ordinary differentiation gives the identities

```
dA=dF curl B+F curl bvec+dN
    +dD F B+D dF B+D F bvec,
dE2=div bvec,
dE3=bvec.grad p+B.grad q,
dR=dN.grad F+N.grad dF.                            (1)
```

These are universal product-rule identities, not sampled formulas.
The script `transfer_direct.py` evaluates (1) using exact rational
multivariate polynomials.

For n>=6 the stage-(n+2) high block is affine in changes starting at
level n: its equations have weight at most n+1, whereas two such
changes have weight at least 2(n-1)>n+1. Consequently the first
variations in (1) are exactly the corresponding finite differences.
The remaining coefficient weight is at most two, so this two-step
coupling depends only on the third jet. The first step has remaining
weight at most one, so it depends only on the fixed second jet. Third-
jet dependence is affine. Thus setting the independent fourth/fifth
chart parameters to zero for the calculation loses no coefficient
of the operator. The complete Z5 chart is still used for the independent
full-model checks described below.

Let Sigma_n be the constant level-n symbol. Exact rational row reduction
of `[Sigma_n | identity]` supplies a full kernel matrix K_n and a
constant right inverse on its image. For each column v of K_n, apply
(1) at level n+1 to obtain the full coupling r(v). M19's complete
compatibility map Ccal_(n+1) gives the constant first-transfer matrix

```
T_n = Ccal_(n+1) r(K_n).
```

The script checks its rank n and computes a rational basis J_n of
its seven-dimensional kernel. Given v=K_n J_n z, solve the entire
level-(n+1) symbol equation

```
Sigma_(n+1) w = -r(v)                             (2)
```

using the selected constant pivot rows, with free symbol coordinates
set to zero. Every row of (2) is checked exactly after reconstruction;
the calculation does not merely solve an arbitrary subset of rows.

Let Q_n be a full constant left-nullspace matrix of T_(n+1). Apply
(1) at level n+2 to v+w, and define

```
M_n z = Q_n Ccal_(n+2) dE_(n+2)(v+w).             (3)
```

The dimensions of M_n are 8-by-7, 13-by-7 and 19-by-7 for n=6,7,8.
If the response w is changed by an element of K_(n+1), its value
before Q_n changes by an element of im T_(n+1), which Q_n annihilates.
Thus (3) is the well-defined second-transfer obstruction. Completeness
of M19's compatibility map proves that its zero set is exactly the
directions admitting a two-step extension, once the lower equations
hold. Using cleared rather than original rows makes no change here:
the lower homogeneous differences vanish, F0=1, and all other
convolution terms multiply those vanishing lower differences.

This derivation uses only constant rational symbol pivots. No divisor
L or W is inverted to construct or certify M_n.

## 3. Polynomial kernel identities and nonzero minors

Every identity in this section is checked with rational polynomial
arithmetic by `transfer_direct.py`. All matrix indices below are zero
based.

For each n in {6,7,8},

```
M_n(a,b)e=0,
M_n(4b+42,b)v_n=0.                                (4)
```

The first vector e is nonzero. On L=0 the two vectors e,v_n are
linearly independent at every point: their coordinates 5 and 2 form
the constant identity matrix. Therefore (4) gives the pointwise
upper bounds rank M_n<=6 everywhere, and rank M_n<=5 everywhere
on L=0. This argument uses constant independent kernels, not a
generic function-field rank at points where rational pivots might
vanish.

Select rows `(0,1,2,3,4,5)` and columns `(0,1,2,3,4,6)`. Their
six-square determinants are

| n | determinant |
|---|---|
| 6 | `-27052109211893760 * L` |
| 7 | `-35505893340610560000 * L` |
| 8 | `-6959155094759669760000 * L` |

Each is a nonzero constant times L. Thus rank M_n>=6 at every point
off L=0. Combined with (4), this proves exact rank six there.

On L=0, select rows `(0,1,2,3,4)` and columns `(0,1,3,4,6)`. Their
five-square determinants become the following nonzero constants:

| n | determinant after a=4b+42 |
|---|---|
| 6 | `-319365178195968` |
| 7 | `-59880970911744000` |
| 8 | `-2934167574675456000` |

They prove rank M_n>=5 everywhere on L=0, including every special
value of b. Combined with the two independent kernels, this proves
exact rank five there. The kernel descriptions follow by dimension.
This proves Theorem DT. QED.

The script additionally obtains the same upper bound by splitting the
matrix coefficients on L=0 into constant rational matrices and finding
their common kernel. It exports the two constant basis vectors and
checks their independence. A symbolic function-field rank is retained
as a redundant check, not as the pointwise proof.

## 4. Independent audit of the n=6 result

The earlier `second_transfer.py` extracts an 8-by-7 matrix by building
the nonlinear compact stage-eight model and differentiating its eight
new equations in the seven surviving k6 coordinates. The present
calculation builds no such nonlinear high-jet model: it starts with the
constant symbol kernel, computes the full linearized coupling directly,
solves a particular first response, and takes an explicit left quotient.

The source basis, response convention, and quotient basis differ, so
the two displayed matrices and their determinant constants need not
coincide. Their n=6 rank divisor L, precise ranks, and kernel dimensions
coincide. The direct six-minor is `-27052109211893760*L`; the earlier
model's chosen six-minor is `-15028949562163200*L`. This difference is
consistent with constant basis changes and is not a contradictory
rank statement. The direct construction extends the exact calculation
to n=7,8, where a nonlinear high-jet expansion is unnecessary.

At each of n=6,7,8, `--check-model` also evaluates a direct reconstructed
variation at rational third-jet coordinates and compares all level-
(n+2) differences with `Model.residual` applied to the complete Z5
chart. These checks passed. They are implementation checks at exact
rational points; the universal product-rule formulas and saved
polynomial identities carry the structural quantifiers.

The optional `--check-model-all` strengthens this to an exact polynomial
comparison certificate. It compares all seven junk responses at the
origin and each of the nine unit vectors in the third-chart parameters,
70 rational vector comparisons for each n. Both sides are affine in
these nine parameters: a high variation has weight at least n-1, a
stage-(n+2) row has weight at most n+1, and the remaining coefficient
weight is at most two. Fourth and higher jets cannot occur; the second
jet is fixed, and the third jet is affine in the nine chart parameters.
The first-response coefficients are constant, as checked in the
construction. Thus agreement at these ten affine-basis points proves
equality of every coefficient polynomial, rather than agreement at
random samples. The full nonlinear model evaluates the complete Z5
chart, providing an independent check that the order truncation used
by the direct engine omits nothing. The certificate is established
only when the saved result records
`full_Model_affine_interpolation_certificate.verified=true`.
The saved n=6,7,8 summaries now each record this successful certificate:
all 210 exact rational vector comparisons passed, in approximately
5.2,7.8,10.9 seconds for the respective levels.

Reproduction, with output saved and the parent coordinating the lane's
single heavy-process slot:

```
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X33 \
  swarm/X33/transfer_direct.py --levels 6,7,8 --check-model-all \
  > swarm/X33/runs/transfer_direct.txt 2>&1
```

## 5. Consequence: a 25-variable rational core off L

There is an exact finite stage-ten reduction, on `L W !=0`, to
27 rational equations in 25 variables, before adjoining inverse-guard
auxiliaries. This is a size and equivalence theorem; the rational
equations themselves still have to be exported and their zero set
decided.

Proof of the count and component preservation. The Z5 chart has 29
parameters: nine at level three, eight at level four, and twelve at
level five. The stage-six first-transfer rank five eliminates five
level-five coordinates using only constants, leaving 24 low parameters.
The symbol kernels K6,...,K9 add 13+14+15+16=58 coordinates. The first
transfer ranks at stages seven through ten eliminate 6+7+8+9=30
coordinates, again with constant pivots. The seven level-nine junk
coordinates cannot affect compatibility before stage eleven and can
be omitted. Thus there are 24+58-30-7=45 effective coordinates and
45 retained equations. Equivalently the 80 compatibility coefficients
at stages six through ten lose 5+6+7+8+9=35 equations under these
first-transfer eliminations.

The universal pressure tails starting at n=7 and n=8 allow the raw
profile gauges c6=c7=0 through stage ten, as proved in
`audit_reduction.md`. Their leading profile coefficients are 14 and
16, so these gauges remove two variables without imposing an extra
condition on the low jet. There remain 45 equations in 43 effective
variables.

Now use Theorem DT at n=6,7,8. At each level the six selected pivots
have determinant a nonzero rational constant times L. On L!=0 they
solve six first-transfer junk coordinates. These operations are
triangular by level: the junk starting at n cannot affect lower-stage
conditions, and solving it at stage n+2 does not introduce a dependence
on the subsequent levels' first-transfer junk into earlier conditions.
Constant changes between the model's junk coordinates and the direct
bases are invertible. Each elimination is therefore reversible on
L!=0. Three such blocks remove 18 variables and 18 equations, leaving

```
43-18=25 variables, 45-18=27 rational equations.
```

The remaining variables can be taken as the 24 low parameters and
the surviving pressure-tail coordinate beginning at n=6. The known
n=7 and n=8 pressure tails were removed by the preceding gauges.
The subsequent exact fourth-transfer calculation in
`pressure_fourth_theorem.md` supplies a nonzero constant coefficient for
the n=6 survivor. It therefore improves this presentation to 26 rational
equations in 24 variables on the same L!=0 patch, without a new guard.
The 25/27 presentation remains a valid intermediate implementation.

Only L and nonzero rational constants have been inverted in these
second-transfer steps. W remains the rank-two geometric guard. Clearing
the rational equations' denominators and adjoining
`sL*L-1=0`, `sW*W-1=0` gives a polynomial presentation preserving exactly
this open locus. Do not drop the L=0 component: it meets U (for example
a=42,b=0 has W=-120) and requires a separate algebraic branch. The
fixed strain and first-jet guards remain nonzero constants. No
assumption about X24's 769-minor determinant is needed for this
component-preserving finite-stage reduction.

No assertion about real roots, formal extensions, smooth solution
germs, or toroidal flux surfaces follows from the count alone.

## 6. Complementary L=0 branch: a polynomial 27-variable presentation

The complementary branch has a component-preserving presentation with
30 polynomial equations in 27 variables over Q, before the W saturation
variable is adjoined. On this branch

```
a=4b+42,
W=216-8a+16b=-16b-120.
```

Thus the geometric guard is `b!=-15/2`. This is a nonempty parameter
open set; for example a=42,b=0 gives W=-120. No existence of a stage-ten
jet at that parameter value is implied.

Proof. Start from the 45-equation, 43-variable presentation before
second-transfer eliminations in Section 5. Its two n=7,8 pressure-tail
gauges have already been imposed. There are 24 low parameters and 19
effective higher affine coordinates. Add the branch equation L=0 and
solve it for the low coordinate a with its constant coefficient one.
This gives 45 equations in 42 variables, with 23 low parameters and
the same 19 higher coordinates.

On L=0 the second-transfer rank is exactly five for n=6,7,8. The
five-square minors in Section 3 are nonzero rational constants on the
whole branch, including every b. Hence five affine coordinates can be
solved at each of the three levels using only constant denominators.
The same triangular-by-level argument as in Section 5 shows that these
are reversible operations on the entire branch; the surviving lower
junk does not alter the coefficient matrices for the subsequent
second-transfer blocks. No extra nonconstant minor guard is needed.
Fifteen variable/equation eliminations give

```
42-15=27 variables,
45-15=30 retained equations.                        (5)
```

The higher-coordinate count can be checked separately. The level-six
junk retains two directions on L=0, one pressure tail and the additional
direction v6. The level-seven and level-eight junk each retain two
directions before gauges, and one additional direction after removing
their pressure tails by c6=c7=0. Thus there are

```
23 low parameters + 2 level-six + 1 level-seven + 1 level-eight = 27.
```

The unreduced constant-pivot model is polynomial. Substitution of
a=4b+42 is polynomial, and each new affine solve has a matrix inverse
given by its polynomial adjugate divided by a nonzero rational constant.
The resulting 30 equations are therefore polynomial over Q, unlike the
generic off-L presentation which may have powers of L in denominators.
Adjoining `sW*(-16b-120)-1=0` gives a guarded polynomial presentation
with **28 variables and 31 equations**. This is the reason for a possible
27-versus-28 count: 27 counts the physical finite-jet core coordinates;
28 also counts the one Rabinowitsch guard coordinate. Fixed nonzero
constant guards have uniquely determined inverse coordinates and may
be omitted by exact substitution.

These counts describe a presentation, not dimension or independence.
The branch equation L=0 may already hold on a component of the stage-ten
zero set. This does not change the argument: add L=0 and solve it for a
regardless of whether it was implied by some prior equations. Earlier
generators may then become zero or redundant; retaining them still
gives the 30-equation presentation in (5), and removing them can only
shorten it. Likewise further reversible eliminations may reduce the
variable count, but none are assumed here.

The disjoint union of this L=0 branch and the L!=0 branch covers the
entire W!=0 finite-stage problem over the fixed second jet. Neither
branch has been decided by this reduction theorem. It establishes
no field, formal continuation, or compact nested tori.

### 6.1. Forgetting a free terminal coordinate on L=0

The 27-coordinate presentation above has one additional free terminal
fiber coordinate. It can be omitted to give an effective core of at most
**26 variables and 30 polynomial equations**, or 27 variables and 31
equations when only the W inverse guard is adjoined. This does not alter
the stated 27-coordinate presentation; it distinguishes that retained
coordinate space from its quotient by an irrelevant terminal fiber.

Proof. The n=8 first-transfer junk has dimension seven. On L=0 its
second-transfer kernel is the two-dimensional constant span of the
pressure vector e and the extra vector v8 in Theorem DT. The c7=0 gauge
removes the pressure direction transversely: on the pressure vector
normalized by delta p8=x^8 its derivative is 8*C0=16, a nonzero constant
(a different normalization of e changes this nonzero scalar only).
The restricted second-transfer map therefore
has a one-dimensional kernel. One can take a constant leading generator
`v8-e*(dc7(v8)/dc7(e))`, which lies in the gauge hyperplane and is nonzero.

This surviving direction starts at level eight. Its first-transfer
compatibility at stage nine vanishes by the definition of junk, and its
second-transfer compatibility at stage ten vanishes by Theorem DT.
The entire stage-ten high block is affine in directions starting at
level eight. Thus it admits the required symbol responses through ten,
and adding any scalar multiple is an exact affine translation of every
nonempty stage-ten fiber. All earlier conditions and the low data,
including W, stay unchanged. There is no stage-eleven condition in the
problem currently being represented.

After the five independent n=8 coordinates have been solved at stage ten,
the remaining gauge-compatible coordinate is therefore absent from every
retained compatibility equation. Forgetting it preserves emptiness and
the projection to the other finite-jet coordinates, and each nonempty
fiber of this last projection is an affine line. The particular exporter
leaves k8_5 as this unused coordinate, as its completed p=32003 calculation
records; the proof of the removable terminal fiber is the rank theorem
and affine-level argument, not that sample computation. QED.

Dimension statements must retain this distinction: a dimension computed
for the 26-coordinate effective zero set must be increased by one when
referring to this 27-coordinate retained presentation. Other omitted
terminal jet freedoms are separate and are not counted by this corollary.
