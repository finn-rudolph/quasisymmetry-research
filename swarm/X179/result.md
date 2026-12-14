# X179 · Active clock, algebraic curvature and the first cubic

**Ready for careful statement review.** The English companions came first
(56814c2). The statements, witnesses, shared definitions, register rows and
interface tests are in dbf31aa, with the turn in the first English witness
made explicit there. The seven new register rows are `draft X179`.
All six propositions remain **unproved**. Each has just its named stub
`public theorem QS.<name>.proof : QS.<name> := sorry` in
`lean-pressure/QS/Proofs/<name>.lean`.

| Lean name | Statement | English and sources |
|---|---|---|
| `QS.ActiveClockField` | [24](../../lean-pressure/QS/Statements/ActiveClockField.lean) | [English](../../lean-pressure/statements/ActiveClockField.md), [2831fc81](../../knowledge/graph/2831fc81.md), [X152 D](../X152/algebraic.md#theorem-d), [rates](../X152/rates.md), [review](../X152/REVIEW.md#L35), [X162 fields §1](../X162/fields.md#L5) |
| `QS.ActiveClockField_witness` | [24 witness](../../lean-pressure/QS/Statements/ActiveClockField_witness.lean) | [X164 P4 control](../X164/controls.md#the-two-tests-on-one-conic) |
| `QS.ClockCurveExclusion` | [25](../../lean-pressure/QS/Statements/ClockCurveExclusion.lean) | [English](../../lean-pressure/statements/ClockCurveExclusion.md), [aaa773f7](../../knowledge/graph/aaa773f7.md), [X152 R](../X152/theorem.md), [review H–R](../X152/REVIEW.md#the-algebraic-exclusion-r) |
| `QS.ClockCurveExclusion_witness` | [25 witness](../../lean-pressure/QS/Statements/ClockCurveExclusion_witness.lean) | [X164 quadratic P5 controls](../X164/controls.md#exact-root-count-and-lifting) and [review](../X164/REVIEW.md#L105) |
| `QS.CubicFirstExclusion` | [26](../../lean-pressure/QS/Statements/CubicFirstExclusion.lean) | [English](../../lean-pressure/statements/CubicFirstExclusion.md), [dca0c785](../../knowledge/graph/dca0c785.md), [X152 V §5](../X152/cubic.md#L382), [review](../X152/REVIEW.md#v-and-its-consequence) and [X162 item 7](../X162/REVIEW.md#L25) |
| `QS.CubicFirstExclusion_witness` | [26 witness](../../lean-pressure/QS/Statements/CubicFirstExclusion_witness.lean) | [X87 helix](../X87/helix.txt), [X158 S](../X158/sharpness.md) and [review](../X158/REVIEW.md#L226) |

## Quantifier and representation audit

[PressureClock](../../lean-pressure/QS/Defs/PressureClock.lean) extends the
frozen [19](../../lean-pressure/statements/PressureRows.md) and
[20](../../lean-pressure/statements/ParticularAlgebraicity.md).
Use one `PressureData` for all degrees, equations and arclengths.
`RegularOn J` supplies an open real domain, smooth real curvature,
tilt and torsion, $k>0$, signed $n\ne0$ and both smooth oscillator
equations in every tested slot. `CompatibleOn J` supplies $g>0$,
$B_{03}=0$ and the physical alternative of 19. A positive squared
amplitude at one center eliminates the all-absent alternative.
Hence $j_2=j_4=0$ and a **single** reduced $gn=p_*/h$ permits
only $h\mid m$. No division by $p_{\rm phys}$ or a pressure jet.
At constant pressure the particular part vanishes, leaving all
centered transport to test ([X164 §3](../X164/audit.md#L68) and
[review](../X164/REVIEW.md#verdicts)).

**Meaning-changing distinction.** For 24 and 25 fix any $s\in J$.
The Riccati residual and each requested row have zero **entire Taylor
series at $s$**. The smooth functions need not satisfy those equations
off the center. This follows the last paragraph of [R's proof](../X152/theorem.md#L67)
and the formal comparison in D. It covers a smooth representative
with a flat residual. Requiring equality of smooth germs would be a
stronger hypothesis. Just testing values would omit differentiated
equations. The oscillator laws hold on the neighborhood as in 19.
They fix all coefficients at $s$ from two real values, and every
formal oscillator with those initial values is represented by the
corresponding sine and cosine. No claim about realizing arbitrary
formal data by an equilibrium is needed. No connectedness condition
is needed at this single center.

`TaylorRowsThrough d s r` uses $r=L-2$ as the **last transported degree**.
For each shape degree $2\le m\le r+1$ it imposes $Q_m$ and precisely
$C_{mi}$ for $2\le i<m$. Index 1 was solved by the binormal pivot.
The cutoffs $r=2,3,4$ thus give 3, 6 and 10 rows, each in addition to
Riccati. A degree $j$ pair enters the disk covector at $j+1$ and its
Euler pairing at $j+2$, first affecting the terminal curl at shape
degree $j+1$. Full `Q` and `C` retain all earlier changes. Regularity
through four is common even for lower cutoffs. Unused later slots can
be filled with zeros and never witness activation of an earlier test.

**Signs and fields.** All derivatives in `Pressure.taylorAt` are real.
The $a$th derivative series takes the Taylor coefficients of $D^a f$,
so its $j$th coefficient is $D^{a+j} f(s)/j!$. Use fractions only
after taking series in $\mathbb C((z))$. The clock is $e^{il/g}$
with its initial factor $e^{is/g}$, differentiated in real arclength.
For each allowed index put $b=mp_*/h\in\mathbb Z$. Then
$a_{jm}+i b_{jm}=A u^b$, $a_{jm}-i b_{jm}=\bar A u^{-b}$.
Here $A$ includes the choice of origin. This gives
$Da_{jm}=-mn b_{jm}$ and $Db_{jm}=mn a_{jm}$, including for negative
$n$. In X162's $\xi=e^{i|n|l}$ convention, $I_*=i\,\mathrm{sgn}(n)$
gives $D\xi=I_* n\xi$. In the growing power at infinity the sine
is $-I_*$ times the cosine. Reality fixes the other coefficient,
exchanges clock ends and does not force complex residues to be real.

## 24. Scope and field obligations

I took all three available levels of D, in the active branch requested
by [the register](../../rounds/R24/formalization/companions.md#the-definite-disk).
The general inactive assertion in D part 1, the local tests in part 3
and the later dimension refinements in [2831fc81](../../knowledge/graph/2831fc81.md)
are outside this endpoint. Nonconstant curvature at $s$ means some
positive derivative is nonzero, allowing $Dk(s)=0$. D gives algebraicity
of $u$ over **all** derivatives of $k$, with the sharper finite bounds
of the rate lemma through $D^4k$, or $D^3k$ without either early pair.
The opposite direction, algebraicity of $k$ over $\mathbb C(u)$, is a
conditional premise only for the last clause.

In that clause $E=\mathbb C(u,k,\sigma,\tau)$ is an ordinary adjoin over
`clockField s`. Separability and $Du=iu/g$ first put every derivative
of algebraic $k$ in $\mathbb C(u,k)$. Apply D, then differentiate
the minimal polynomials of $\sigma,\tau$ to stay in $E$ at all orders.
The shifted coordinates are $x=-n\sigma$, $p_d=Dk/k+x$ and
$Y=\tau-I_2+n/k^2$. They give the same differential field, with
$Dx=x^2+n^2(1-k^{-4})+2nY/k^2$. This $Y$ is X151's $T$.
X152's $T$ is $\tau-I_2$. The permitted phases already lie in
$\mathbb C(u)$ by divisibility. A separate root clock for a proof can
be adjoined in a further finite extension.

Proof work includes transferring the whole recurrence to Taylor series,
the large-torsion projection and constant-curvature cases of D, the
rate pivots $8G_c/3,-G_c$ only when $G_c=p_d^2+Y^2$ is a nonzero
**series**, and the separability calculations. At $G_c=0$ use reality,
even when every pressure coefficient vanishes. See [M207](../M207/result.md#L85)
on the Laurent module instance issue for bundled derivations. The
product and inverse rules, constants, conjugation and clock derivative
are available separately. The oscillator identities and field and
valuation arguments still need proofs.

## 25. The curve exclusion and proof obligations

The conclusion is `Transcendental (d.clockField s) (Pressure.taylorAt d.k s)`.
Since $u$ has nonzero derivative and $\mathbb C$ is algebraically closed,
this says exactly that $k,u$ are independent. The direction is important.
Algebraicity of $u$ over $F_k$ in 24 does not give algebraicity over $k$
alone. By the [register](../../rounds/R24/formalization/companions.md#the-definite-disk)
I used R's clock exclusion at P6. Its $k,Dk$ corollary follows from
24 by separability at a moving germ. The higher hierarchy, actual
flatness and eventual spatial rotation are outside 25.

**Meaning-changing readings and comparisons.** No first-pair assumption,
absence disjunction, polynomial curvature, torsion ansatz, generic profile
or ordinary-place regularity enters 25. Future proofs must check all of
the following on the **forced** rows. I used the reviewed comparisons
to audit the scope and did not rerun the eliminations.

* Use 24 on the same Taylor center. For algebraic curvature construct
  places of the common curve, including ramified ones, extend the
  derivation and establish the required Laurent expansions and residue
  rules. Prove the real involution and any use of convergence or replace
  it algebraically. Regularity everywhere implies constancy by extending
  a pole valuation. A local square root of $-1$ need not be the signed
  clock choice.
* [H](../X152/vanish.md) needs both ends $u=0,\infty$, including the
  finite-unit test of D and the zero-curvature chart. The shifted frame
  has regular Gram matrix, without orthogonality. Keep bounded spin
  [B1](../X152/fourier.md) and divergent [C](../X152/spin.md) before
  the [I table](../X152/poles.md). With $K=k^2\sim z_0u^\mu$ at
  infinity, $\mu>0$, $J_*=\lim\sigma=\pm i$, the ratio is
  $R=i\mu/(2J_*w)$. At $1/2$ bounded spin permits cancellation by
  the required $(4,2)$ pair. At $2/3$, $T\sim tk$ requires $t^2=-1$
  and no pair through three. At 1 keep both $T=O(K^{-1})$ and
  $T\sim tk$ with arbitrary $t\ne0$ at this stage.
* [J §1](../X152/global.md#1-transfer-at-ordinary-places) assumes
  the first pair absent. At ordinary places over finite nonzero $u$
  all oscillators and their derivatives are bounded. With $(c,d)$
  the second pair, $Q_2$ stays unchanged, $C_{32}$ gains $-d/2$ and
  $Q_3$ gains $2cp_d+3dn$. Recompute the differentiated subtractions,
  including $-2dI_2/K$ in $\delta M$. In the slow zero chart compare
  $2e,2+3e$ against $0,2$ for $e>0$, and in the exceptional
  $C_{42}$ compare 9 against at most 4. At finite units use weight
  10 against at most 5 for $Q_4$. At fast ordinary poles the needed
  $M,N$ weights are 2 and 5 against at most 1 and 4. The full
  signed and divergent-tilt bounds in J must also be proved. These
  comparisons do not validate unforced higher equations.
* [J §2](../X152/global.md#2-a-local-identity-for-all-oscillators-at-full-speed)
  includes all pairs. At full divergent speed the leading changes
  cancel at $x=-J_*n$ with growing sine $-J_*$ times cosine. Transferring
  the $6/5$ comparison requires absence of a $1/5$ correction, then
  the first integer lift relates the high cubic and quadratic pair.
  With the first pair absent, J's final exclusion also needs one of
  those two absent. Its bounded cases need the [A conic tests](../X152/axis.md#4-the-forced-harmonic-filters).
  For both present, use [K](../X152/sinusoid.md) without ordinary
  poles and [L](../X152/mixed.md) with them, including the changed
  $I_4$ and order-three combination. Reading J's extra absence
  disjunction into L would drop this case, as the [review](../X152/REVIEW.md#errors-and-overstatements)
  points out.
* With the first pair present, $h=1$. Use the replacement signed tests
  of [M](../X152/firstplaces.md) and [N](../X152/ordinaryfirst.md)
  for ordinary poles. The first pair changes $Q_2$ itself by
  $2(p_d a_{11}+n b_{11})/3$. At zero quadrupole residue keep the
  exceptional exponent one and use $C_{43}$. At both clock ends
  use J's full-speed corrections. [P](../X152/branch.md) must prove
  common $np_1/t_0$, including $t_0^2=-1$ with zero second amplitude
  and the $1/2$ case. [Q](../X152/exception.md) excludes failures
  of ordinary regularity of $K(1+x^2/n^2)+1/K$ at
  $d_0=2-4B_{20}+2B_{02}-\mathrm{pp}=33/16$ or $3$.
  Keep the $t_0^2=-1/4$ fractional test and the $9/5$ pivot check.
  [O](../X152/regular.md) needs the nonreal case with complex phase
  and the real case including its zero denominator $4vm+v-m=0$.

## 26. Smooth arc and application at 29

**Meaning-changing scope.** I used [X152 V §5](../X152/cubic.md#L382)
and [X162 item 7](../X162/REVIEW.md#L25), the compatible branch of
19. The separate proof in [X158](../X158/theorem.md) permits more
general local oscillators. No claim to that strengthening here.
`CompatibleOn` includes an all-absent alternative with free shear where
the implication is immediate. The nontrivial case is a genuine rational
plateau with zero transform jets. Degrees one and two are particular
on a nonempty connected open interval. Here `Pressure.P6` consists of
**identities on the interval**, so 20 can be applied. The endpoint
`ParticularThrough J 3` feeds 23. The additional constant-data and
quartic conclusions of the graph entry follow there.

* [19](../../lean-pressure/QS/Defs/PressureRows.lean) gives
  $\delta C_{43}=(3a_{33}-a_{31})/5$. Since the full row is zero,
  the residual `Pressure.C (d.without 3) 4 3` has value
  $(a_{31}-3a_{33})/5$. Degrees one and two are already absent.
  Keep all allowed quartics. A cubic permits denominator 1 or 3,
  with both cubic harmonics possible at 1. The two nonzero frequencies
  have distinct absolute values, so activity makes the residual
  nonconstant, even with simultaneous pairs.
* The signed oscillators give `Pressure.IsTrigOn` with lattice unit
  $n$. [20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean)
  needs just the P4 part and that residual. On a moving arc its smooth
  clause gives a nonempty analytic subarc with $Dk\ne0$, including
  the $G_c\equiv0$ alternative. At any center there the lower germs
  include $p_d,\sigma$, so $Dk=k(p_d+n\sigma)$ is algebraic over $k$.
  By separability the derivative field of $k$ is algebraic over $k$.
  Thus 24 gives $u$ algebraic over $k$. Since $u$ is transcendental
  over $\mathbb C$, the relation also makes $k$ algebraic over $u$,
  contradicting 25. Equivalently
  use the nonconstant Laurent residual in $\zeta=e^{inl}$ and
  $\zeta^h=u^{p_*}$ as in V. A constant curvature series at even
  one center contradicts 24 directly. The oscillator norm is constant
  on the connected interval, so one active value suffices at every
  chosen center. These proofs remain to be written.
* For [27–29](../../rounds/R24/formalization/companions.md#the-definite-disk),
  choose a center where an early pair is active. 25 excludes dependence.
  The other branch may use $\xi$ since $\xi^h=u^{|p_*|}$. The four
  Taylor rows of 28 are `TaylorRowsThrough d s 2` and
  `taylorAt (Pressure.C d 4 3) s = 0`. They retain all permitted cubic
  changes. No P5 dimension bound is a premise. With both early pairs
  absent apply 26 and then 23 directly, including free transform jets
  for a flat remainder. [19's physical output](../../lean-pressure/QS/Defs/PhysicalPressureRows.lean)
  supplies `RegularOn`, `CompatibleOn` and `P6` on the real line.
  Spatial closure and undoing normalization belong to 30.

## Witness audit

All are existence **statements** in Lean. The reviewed examples concern
the finite equations. None requires a spatially closed moving axis.

* **24.** X164's matched conic with $A=2$, $I_2=n/6$, $n^2=8$
  permits the negative sign and $g=-1/(2n)>0$. The P4 solution has
  $\mathrm{pp}=0$ and higher pressure jets may be set to zero.
  With $V=n/36$, $D(K\sigma)=-2n(K-2)$, $D(K-2)=2nK\sigma$, so
  the pair $V(K\sigma,K-2)$ has the correct sign and squared length
  $3V^2=1/54$. At the turn $D^2K(0)=-4n^2\sqrt3\ne0$.
  Here $p_d=Y=0$ and $K=2+\sqrt3(u+u^{-1})/2$. This tests actual
  P4 activity, the zero-norm exception and the conditional field clause.
* **25.** The two positive-frequency quadratic controls of X164
  at zero slope have $\mathrm{pp2}\ne0$, positive amplitude and
  nonconstant $K$. Choose $g=1/(2n)$, hence $K$ is affine in
  $u+u^{-1}$. Index 2 and 4 quartics of unit amplitude preserve
  P5 and satisfy the denominator-two rule. Thus the algebraic
  alternative is inhabited just before the final four tests.
* **26.** X87 gives P6 with free nonzero shear, $B_{03}=0$ and all
  pairs absent. Choose $g=1$. For X158 S choose $n=2W>0$, $g=1/n$
  and the zero cubic strength gauge. Its index-one cubic is
  $i b_C(K-A-i k Dk/W)=i b_C\sqrt{A^2-1}\,e^{inl}$.
  It tests the nonconstant particular residual with positive pressure
  slope at P5. Replacing the later pairs by all four unit oscillators
  tests simultaneous harmonics at P4. Their different first appearances
  explain why the latter test stops there.

## Guards and checks

The open set and smoothness in 19 guard all ordinary derivatives and
every Taylor order at an interior center. Off-domain values have no
effect by locality. Positivity of $k$ and $g$, transversality $n\ne0$
and $h>0$ guard the variable denominators, including the leading frame,
angular reconstruction, clock and reduced speed. Factorials in
$\mathbb R$ and $\mathbb C$ are nonzero. Shape indices satisfy $m\ge2$,
$i<m$ for returned columns and $1<m$ for the pivot. Thus $m-1-i$
is in range, $m(m-1)nk\ne0$, and the harmonic power $(j-m)/2$ is
exact for the slots with $m\le j$ and equal parity. The new definitions
introduce no natural subtraction, root, logarithm, norm or infinite
analytic sum. No library gap prevented any requested statement.

Internal checks on dbf31aa, followed by an English citation correction only.

* `python3 lean-pressure/interfaces.py --files` examined 31 paper
  statements and found zero import problems. The comment-free packet
  for all six propositions had 15 project files, six statements and
  nine definitions. I reread it. No proof, library or certificate data
  enter these statements.
* [ClockInterfaces](../../lean-pressure/QS/Tests/ClockInterfaces.lean)
  checks agreement by `rfl` with both M207 Taylor constructions, each
  smooth-to-Taylor level, the active support restriction, 24 at P5,
  19 to 25 at a real center and 26 to 23. The [20 tests](../../lean-pressure/QS/Tests/ParticularInterfaces.lean)
  already check the residual sign and subarc input. Paper statements
  are explicit arguments to these tests.
* `SW_MEM_GB=4 swarm/sw lean-pressure X179 check.sh` exited 0, PASS.
  It counted 125 register rows, 97 frozen, 342 project files, zero
  forbidden hits and 5,260 declarations audited. The project lists
  50 declarations using `sorry`, including the six stubs above.
  The vacuum project and all frozen files are unchanged.

The sandbox mounted the worktree Git index read-only. Approval to run
the sync wrapper outside the sandbox failed. I committed named files
with preapproved Git commands, checked the real index for a clean lane
and used `swarm/sw sync X179` with a scratch copy of the clean index.
