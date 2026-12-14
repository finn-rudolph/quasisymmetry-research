# X180 · Independent curvature and clock

**Ready for careful statement review.** The English files came first in
4ce6281. The definitions, four propositions, proof stubs, five draft
register rows and interface tests are in d9ad634. All four propositions
remain **unproved**. Each has just the named `QS.<name>.proof` stub in
`lean-pressure/QS/Proofs/<name>.lean`.

| Lean name | File and sources |
|---|---|
| `QS.IndependentClockDimension` | [27](../../lean-pressure/QS/Statements/IndependentClockDimension.lean), [English](../../lean-pressure/statements/IndependentClockDimension.md), [c85d154f](../../knowledge/graph/c85d154f.md), [X165 norm 1–126 and 135–152](../X165/norm.md), [review §1](../X165/REVIEW_1.md#1-p4-and-the-norm) |
| `QS.IndependentClockDimension_witness` | [27 witnesses](../../lean-pressure/QS/Statements/IndependentClockDimension_witness.lean), [X165 family](../X165/examples.md#the-family), [Riccati example](../../lean-pressure/statements/IndependentClockDimension.md#witnesses) |
| `QS.IndependentClockExclusion` | [28](../../lean-pressure/QS/Statements/IndependentClockExclusion.lean), [English](../../lean-pressure/statements/IndependentClockExclusion.md), [f7336e11](../../knowledge/graph/f7336e11.md), [dd58d814](../../knowledge/graph/dd58d814.md), [X161 theorem](../X161/theorem.md#L9), [rows](../X161/rows.md) and [review](../X161/REVIEW.md#verdicts), [X165 review §§2–3](../X165/REVIEW_1.md#2-curvature-infinity) and comparisons below |
| `QS.IndependentClockExclusion_witness` | [28 witnesses](../../lean-pressure/QS/Statements/IndependentClockExclusion_witness.lean), [X165 four-row lift](../X165/examples.md#how-far-the-four-rows-go), [X164 quadratic controls](../X164/controls.md) |

## Domain and quantifiers

**Meaning-changing scope.** I used the real Taylor endpoints of the
[companion register](../../rounds/R24/formalization/companions.md#the-definite-disk).
This is the real application of [X165](../X165/result_1.md#L3).
The proof also has intermediate assertions in arbitrary differential
fields over $\mathbb C$. In particular the bound for $G_c\ne0$ works
there, and the four-row comparisons work in each of the two algebraic
cases with the stated real profiles and Laurent pairs. These intermediate
lemmas are left to the proof. The statements make no assertion extending
the zero-norm or third-coordinate reality arguments to arbitrary complex
states. No library gap prevented either assigned real statement.

* Fix **one** `PressureData`, open `J` and real $s\in J$. Use
  [19](../X175/result.md#19-physical-inputs-and-independent-algebra),
  [20](../X178/result.md#20-the-residual-algebraicity-and-smooth-restriction)
  and [24–26](../X179/result.md#quantifier-and-representation-audit)
  with their [X175](../X175/REVIEW.md), [X178](../X178/REVIEW.md)
  and [X179](../X179/REVIEW.md) reviews. `RegularOn` gives positive
  curvature, smooth real data, $n\ne0$ with either sign and both
  oscillator equations near the center. `CompatibleOn` gives $g>0$,
  $B_{03}=0$ and the common selection rule. A pair active at $s$
  rules out the all-absent alternative even on a disconnected set.
  This forces $j_2=j_4=0$ and one reduced $gn=p_*/h$.
* `ActiveThroughAt s 2` means $(1,1)$ **or** $(2,2)$ has positive
  squared amplitude there. Simultaneous activity is allowed. The first
  requires $h=1$. A quadratic permits $h=1,2$. At one retain both
  cubics, both quartics and both phases of every pair. At two no
  odd index is permitted and both quartics are still allowed.
  Modes above the row cutoff need only obey the common selection and
  oscillator laws. Zero extension is possible. No common spatial or
  phase closing condition occurs.
* **Meaning-changing row convention.** `TaylorRowsThrough d s 2`
  means all derivatives of Riccati, $Q_2,C_{32},Q_3$ vanish as
  residuals at the center. In 28 add just
  `taylorAt (C d 4 3) s = 0`. No claim of equality on a smooth
  neighborhood is needed. Only evaluating the rows at $s$ would
  lose their differential consequences. There is no connectedness,
  analyticity, moving-arc, pressure-slope, dimension or pole premise.
  At constant physical pressure the particular radial solution is
  zero and the entire centered remainder stays eligible for transport
  ([X164 §3](../X164/audit.md#3-the-definite-case-and-all-rational-plateaus)
  and [review](../X164/REVIEW.md#verdicts)).
* The [longitudinal recursion](../../lean-pressure/QS/Defs/PressureShape.lean)
  solves anew at every degree, keeping the preceding displacement.
  $W\cdot X_l=W^2-\omega W\cdot RX$ and the angular velocity lies
  in the span of the first two determinant columns. The terminal curl
  uses $u\partial_v-v\partial_u$ in disk variables, with column 1
  solved. At fixed earlier input the changes are
  $2(p_da_{11}+nb_{11})/3$ in $Q_2$, $-b_{22}/2$ and
  $2p_d a_{22}+3nb_{22}$ in $C_{32},Q_3$, and
  $(3a_{33}-a_{31})/5$ in $C_{43}$. Here lowercase $b$ is an
  oscillator phase. In 20 and 26 the **remaining** particular residual
  has the opposite sign when this last sum cancels it. Earlier inputs
  in 27–28 can change the entire residual. A degree $j$ addition
  enters the covector in degree $j+1$ and first affects a row at
  shape degree $j+1$. Neither quartic affects these four tests.
  See [X161's comparison](../X161/REVIEW.md#from-the-embedding).

## 27. Clocks and field

[IndependentClock.lean](../../lean-pressure/QS/Defs/IndependentClock.lean)
uses the Laurent field of 20. At $l=s+z$, `pairClockAt` gives
$\xi=e^{i|n|l}$, including the initial phase. The old `clockAt` is
$u=e^{il/g}$. Since $g>0$, $I_*=i\,\operatorname{sgn}(n)$ gives
$D\xi=I_* n\xi$. With $a+ib=c e^{imnl}$, the coefficient of $\xi^m$
in $a$ is $A=c/2$ for $n>0$ and $\bar c/2$ for $n<0$. In $b$ it
is $-I_* A$. The $\xi^{-m}$ coefficients are the conjugates, with
sine to cosine ratio $+I_*$. This retains both terms of every active
pair even if a component is zero at $s$. It imposes no reality on a
general place. See [X162 §1](../X162/fields.md#1-a-finite-common-field).

The reduced speed and $\xi^h=u^{|p_*|}$ are conclusions in 27,
as is the equivalence of the two independence tests. In particular
the denominator-two case can require a finite clock extension.
Both exponents are positive, so the clocks are algebraic over one
another. Both are transcendental over $\mathbb C$ by their nonzero
derivatives. Hence `Transcendental (d.pairClockField s) k` says
exactly that $k,\xi$ are jointly independent. Algebraicity of $u$
over the derivative field of $k$ from 24 would not settle that test.

**Meaning-changing dimension convention.** `pairStateField` adjoins
$\xi$ and all derivative orders, starting at zero, of $k,x,p_d,Y_c$
over $\mathbb C$. Here $x=-n\sigma$, $p_d=Dk/k+x$, $Y_c=\tau-I_2+n/k^2$.
Here $Y_c$ is X152's $Y$, obtained by shifting $\tau-I_2$ by $n/k^2$. The rate is
$Dx=x^2+n^2(1-k^{-4})+2nY_c/k^2$. Derivatives of $\xi$ are constant
multiples of it. The field already contains all permitted phases.
There is no need to include $u$ in this particular field.
`Algebra.trdeg` takes the ordinary cardinal transcendence degree.
The disjunction gives exactly two or three. At three, $x$ must be
transcendental over the whole $\mathbb C(k,\xi)$, which is stronger
than pairwise independence. In each case the inclusion and
`FiniteDimensional` via `IntermediateField.extendScalars` refer to
the **same** field of all derivatives. An infinite algebraic union
alone would be insufficient. Separability after adjoining the state
coordinates and the displayed rates justify this proof target.

The zero test uses the **series** of $G_c=p_d^2+Y_c^2$. If that is
zero, real leading coefficients force both terms to vanish, giving
$D^2k=n^2(k^{-3}-k)$ and the constant first integral
$(Dk)^2+n^2(k^2+k^{-2})$. This accounts for the explicit dimension-two
clause under independence. A single zero of $G_c(s)$ cannot license
that argument. For nonzero series X165 uses the polar pivots
$8G_c/3,-G_c$. If $G_c$ is transcendental over the base, use its
pole at generic $k,\xi$, the X153 quartic and the V, A and I boundary
tests with forcing. In I the two Laurent terms allow a boundary phase
zero, and projection must kill the linear change also at nearby phases.
For algebraic $G_c$ use the conic and tilt degree comparison, retaining
the quadratic source if the first pair is absent. The separate real
third-coordinate argument uses the pole of $p_d$ if $x$ is algebraic
over the base. None of these reductions is a hypothesis.

## 28. Four rows and the application to 29

I stated the equivalent implication from activity to algebraicity over
**each** of the two clocks. For $\xi$ this is the contrapositive of
the independent exclusion. The comparison in 27 gives the $u$ clause
on precisely that active branch. In particular a dependent clock does
not rule out activity at four rows. The proof owes the following steps
from the shorter reviewed route. I audited their inputs and signs
without rerunning the eliminations.

1. Use 27 at the same center, before taking places. In either finite
   field choose $H=1/k$ at zero with generic clock, also generic $x$
   in dimension three. Use [X161's differential combinations](../X161/rows.md)
   $Q,C,M,N$ of the four reconstructed identities. The lifts and
   cancellations require differentiated equations. Neither a pilot
   polynomial equality on an interval nor a calculation at a single
   numeric jet supplies the needed formal transfer.
2. For $P=p_d-x$ with a pole, use the [slopes](../X161/slopes.md)
   and [ordinary lift](../X161/growing.md). The four surviving
   squares of $P/k$ are $-1/4,-1/9,5/583,-3711/57904$, all at
   exponent one. Retain the mixed spin and both signs. Check the
   [quadratic changes](../X165/second.md#1-growing-logarithmic-speed)
   after first transport is excluded. With a free tilt the coefficient
   derivative in $x$ can cost the growth of $Y_c$ minus two. Use
   [fast spin](../X165/high_spin.md) before straightening positive-order
   drifts. The bounded-tilt correction $2x_*^2+n^2=0$ would already
   contradict a generic tilt residue.
3. For bounded $P$ the [two successive limits](../X161/slow.md)
   use $x=O(1),Y_c=O(k)$. Orient $t=\xi$ or $1/\xi$ with
   $Dt=jn t$, $j=\pm I_*$. For $X=x/(jn),U=p_d/(jn),T=HY_c$
   the limits are $(1,1-R,T_*)$. Thus $P/(jn)$ tends to **$-R$**.
   Put $g_*=T_*^2$, distinct from the length scale. Keep $R=1$
   and $(R,g_*)=(1/2,0),(2/3,-1),(7/16,1/32)$.
   In [X165's projection](../X165/projection.md) the extra tilt gives
   a moving residue with $X_0=1+2ct^2+\cdots$, $c\ne0$.
   Justify the formal Taylor substitution for its drift, with common
   ramification and polynomial log degree bounded separately at each
   $H$ degree. With $H=tZ$ at **all** speeds the rate on $Z^a t^b$
   is $b+(R-1)a$, augmented by differentiation in the log variable.
   [X161's columns](../X161/matrix.md#linear-tests) require the
   free-jet divisibilities. The cubic terms in the scaled $N$ start
   at $H^4$. This estimate is used only after retaining the full row.
4. First transport at $Z^2t$ leaves full speed and $g_*=-1,1/2$.
   The moving-tilt comparison excludes both. On the surface
   [the opposite polarization](../X165/endpoint.md) eliminates
   $1/2$ and at $-1$ forces
   $d_0=2-4B_{20}+2B_{02}-\mathrm{pp}=26/3$, then leaves
   $2nT_*A_-$ in the scaled $M$, impossible. Here $A_-$ uses
   X165's normalized opposite term. A one-sided complex oscillator
   would lose this obstruction.
5. [Second transport alone](../X165/second.md) contributes the column
   $(0,-1/2,-12T_*)$ at $Z^3t$. The lower nonzero spins fail the
   determinant tests. At full speed with nonzero spin, retain
   $g_*=1/2,-2/3$ for both moving and fixed residue tilt.
   Zero spin at half and full speed leaves $30B^2$ and $-20B^2$,
   respectively, for growing amplitude $B\ne0$. The latter is the
   quadratic log coefficient. These calculations require no
   restriction on $\mathrm{pp}$.

[IndependentClockInterfaces](../../lean-pressure/QS/Tests/IndependentClockInterfaces.lean)
uses paper statements as explicit premises. It checks the clock against
`TaylorField`, the derivative and conjugation at negative $n$, and the
finite extensions supplied by 27. It projects the exclusion in $\xi$
from 28. For the real finite-field corollary in [f7336e11](../../knowledge/graph/f7336e11.md),
28 supplies algebraicity over $u$ to 24 at **P4**, giving
`FiniteClockStateAt s 2`. Adjoining $\xi$ if needed is a further finite
extension. Thus 28 itself need not depend on 24 for its statement.

For 29 take the open-set P6 equations of [19](../../lean-pressure/QS/Defs/PhysicalPressureRows.lean).
The last test uses their pointwise Taylor consequence, checked in
[ClockInterfaces](../../lean-pressure/QS/Tests/ClockInterfaces.lean)
as `atP6`. Restrict to P4 and $C_{43}$ at the same center. An active
early slot is active through four, so 25 gives transcendence over $u$
and 28 contradicts it. Doing this at each point gives
`ParticularThrough J 2`. On the nonempty connected interval, use 26
and then 23 to get constant curvature, torsion and tilt. This includes
the case of a flat remainder with free shear. The particular theorem
20 would require the early slots absent and cannot justify the
forced dimension bound. Closure and spatial rescaling belong to 30.

## Witness audit

* **27.** In [X165](../X165/examples.md) at $A^2=112/85$, $n>0$,
  $n^2=56/(243A)$, $g=1/n$, $v=1972/8649$, put
  $K=k^2=A+\sqrt{A^2-1}\cos(nl)$,
  $K\sigma=\sqrt{A^2-1}\sin(nl)$. The first pair
  $nv(-K\sigma,K-A)$ has zero cosine at zero and positive squared
  amplitude $n^2v^2(A^2-1)$. The norm $G_c=9n^2(A^2-1)/4$ is
  positive. Higher pressure jets can be zero. This realizes the
  P4 and activity inputs, testing the clock comparison. Separately
  $k=e^l,\sigma=l,n=-1,g=1,I_2=0$ gives $x=l$ and
  $\tau=(e^{-2l}+l^2e^{2l})/2$ by Riccati. All six signed unit
  oscillators are allowed. Independence follows by separating the
  exponentials with distinct exponents $a+ib$ over the polynomial
  ring in $l$, for instance by constant-coefficient differential
  operators. This tests the triple before the P4 rows.
  **Simultaneous independent curvature and clock, P4 and early
  activity remain an open existence question** in the
  [review](../X165/REVIEW_1.md#open-questions-and-next-steps).
  Neither example assumes an answer.
* **28.** The [second X165 specialization](../X165/examples.md#how-far-the-four-rows-go)
  gives $v=36/37$ and $\mathrm{pp}>0$ with a nonzero index-one cubic.
  The $[4,0]$ coefficients of $C_{42}/n^3$ and $Q_4/n^4$ are
  $-108/37,540/37$ in its conic reduction, so each missing P5 row
  fails somewhere. In [X164](../X164/controls.md) use one of the
  two zero-slope P5 quadratic solutions as in [25](../../lean-pressure/statements/ClockCurveExclusion.md).
  Here $p_d=Y_c=0$, $u=\xi^2$ and $K$ is affine in $u+u^{-1}$.
  Both unit quartics are allowed and invisible to the four rows.
  These two examples meet the hypotheses of 28 in the stated
  activity formulation. For each, $k$ is algebraic over both clocks.
  Neither claims spatial closure or an equilibrium.

## Guards and checks

On the open set smoothness and locality guard all arclength derivatives
in the shape recursion and every Taylor coefficient. Values off the
set do not affect them. Real and complex factorial denominators are
nonzero. Positivity of $k,g$, $n\ne0$ and $h>0$ protect the variable
denominators. The clock absolute value is real. The clocks have
nonzero constant terms. For shape degree $m\ge2$ the pivot
$m(m-1)nk$ is nonzero, each column $i<m$ gives $m-1-i\ge0$, and
the disk integral divides by an exponent plus one. For a slot
$(j,m)$ the quotient $(j-m)/2$ is exact and nonnegative. The
statements introduce no square root, logarithm, infinite analytic
sum or division by a possibly zero norm, amplitude or pressure jet.

I ran the final internal checks at 06e08d3 with project files from d9ad634.

* `python3 lean-pressure/interfaces.py --files` examined 33 paper
  statements with zero import problems. The comment-free packet for
  both statements and witnesses contains 14 files, four propositions
  and ten definition files. No data, tests, proof code or pilot
  libraries enter their imports.
* `SW_MEM_GB=4 swarm/sw lean-pressure X180 check.sh` passed with
  exit 0. The check counted 130 rows, 104 frozen, 352 project files,
  zero forbidden hits and 5,276 declarations audited. Of the 54
  declarations using `sorry`, the four new ones are exactly the
  requested stubs. The tests compiled. Neither the vacuum project
  nor any frozen file changed.
* The sandbox made the Git worktree index read-only. The approval
  request for running the sync wrapper outside it failed. I used
  the preapproved Git commands for named paths, then ran
  `swarm/sw sync X180` on a scratch copy of the clean index and
  checked the real index separately.
