# X251 proof review · The weight-15 section

**ACCEPTED** at `15576520e9dc29d8f6679d1140cb28e8b3bd406b`.
[Direction.cut_span](../../lean-pressure/QS/Lib/ShellDirectionCut.lean#L139)
proves exactly X239's rational spanning hypothesis. Its dependency closure
has no new or inherited admission. I found no mathematical GAP or proposed
change to a frozen file. There is one wording issue below. Companion 27
still needs the separate H1 calculation.

## Evidence checked

I compared the nine pressure files added since `37a552a` with the
[report](result.md). The entire `lean-pressure` tree at the reviewed revision
and at `cddfb513481b02e80b557abcde4ad96ab7bf0a5a` has Git object ID
`e7963f65b4f1662570ee27961eda14ed5db148f0`. I checked the stripped log with
`git show fbd1c07:rounds/R24/cluster_out/X251_section/section_33141005.txt`,
compared the returned copy byte for byte, and checked the archive revision
guard and target selection in the two pressure scripts at `7bf585012`.

Job **33141005** completed with exit 0. Lean 4.36.0 built
`QS.Lib.ShellDirectionCut` and `QS.Lib.ShellCutCheck` and printed the five
roots in [Axioms.lean](Axioms.lean). Under `QS.IndependentClock.Shell`,
`CutTest.verified` uses only `propext`. `CutTest.sectionJet_gives`,
`CutTest.fullRank_sound`, `CutTest.spans` and `Direction.cut_span` each use
only `propext`, `Classical.choice` and `Quot.sound`. The [closed check](../../lean-pressure/QS/Lib/ShellCutCheck.lean#L13)
uses `decide +kernel` on the computed inputs and matrix. No external
table, generator or native evaluation enters the proof.

I ran the following smaller checks on cores 2–3 with the 5 GB cap.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X251 lake build QS.Lib.ShellCutMatrix
SW_MEM_GB=5 swarm/sw lean-pressure X251 lake lean ../swarm/X251/CutTest.lean
```

Both passed. The [controls](CutTest.lean) cover the weight-six block,
orders 1 and 3, the mixed 56 columns, the highest 100 columns and both
rank-deficient cases. Locally `sectionJet_gives`, `fullRank_sound`, `spans`
and `row_spec` use the three standard axioms. `idx_spec` uses only
`propext` and `Quot.sound`. The two replayed unused-variable warnings are in
`PressureInputPilot`. I left the large build on the cluster and ran no
package audit or comparator.

## Inputs and independent calculation

I decoded the term expressions in [ShellChecks](../../lean-pressure/QS/Lib/IndependentClockDimensionShellChecks.lean#L18)
and [Lie.field](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean#L24)
as polynomials with FLINT via `swarm/sw run X251 -`. All coefficients agree
with twice [X151's Q3](../X151/principal_rows.txt) and twice
[X153's principal field](../X153/directions.md#compact-chart), respectively.
Slots $4,5,12,40,41,42$ are $x,u,v,a,b,s$. [ShellCutJets](../../lean-pressure/QS/Lib/ShellCutJets.lean#L24)
packs $s$ before $b$. Its derivation on the free integer polynomial ring
implements `Lie.next` on all six variables. Only after each full jet is
computed does packed slot 5 become $x+v$. The [inputOK](../../lean-pressure/QS/Lib/ShellCutMatrix.lean#L33)
test checks the weight and 1200-term limit and supplies the `ok` premise
of `sectionJet_gives`, including the earlier carry and derivative checks.
For the doubled field $D$ and quartic $Q$, restricting too early misses
$(Db-Dx-Dv)\partial_b Q$. I get 46 terms after restriction and value
$-16$ at $(x,u,v,a,b,s)=(0,1,0,0,0,1)$.

I iterated $Q_{n+1}=\sum_i D_i\partial_i Q_n$ over the rationals starting
at $Q_0=Q$. Each restriction has integer coefficients and weight $4+n$. The support sizes
are $34,62,104,161,242,350,491,670,894,1170$, matching [the pilot](pilot.txt).
For weights $(1,1,1,1,2)$ the count is
$m(d)=\sum_{h=0}^{\lfloor d/2\rfloor}\binom{d-2h+3}{3}$.
I formed an unpacked `nmod_mat` by adding each exponent tuple to every
tuple of weight $11-n$. This gives $\sum_{d=2}^{11}m(d)=2571$ rows,
$m(15)=2160$ columns and 352179 terms before modular reduction.
**Modulo 31 I found rank 2152, rising to 2160** on adjoining the unit rows for

$$
a^{15},\ a^{13}s,\ u^{15},\ u^{14}v,\ x^{15},\ x^{14}u,\ x^{14}a,\ x^{13}u^2.
$$

These are exactly `remaining` and the eight terms of `rest`. Projecting away
those columns gives the equivalent test used by the writer at 31 and 65521
and by the X250 referee at 1009 (`61b343a` §1).

## Packing, elimination and rational transfer

* [Columns](../../lean-pressure/QS/Lib/ShellCutColumns.lean#L77) uses
  base 256 for exponents. Complementary weights sum to 15, so exponent
  addition is carry-free. `columns` and `idx_spec` check the enumeration
  in increasing $(s,x+u+v,x+u,x)$ and recover every weight-15 monomial.
* [Rows](../../lean-pressure/QS/Lib/ShellCutRows.lean#L86) places column
  $j$ in word $j+1$. The low word $j\bmod256$ of each unit row is
  excluded from the dot product and included in the bound. Signed
  coefficients act by their nonnegative residues on classes killed by 31.
  [Shrink](../../lean-pressure/QS/Lib/ShellCutWords.lean#L96) sums five
  5-bit pieces in each live word. Since $32\equiv1\bmod31$, it preserves
  that action and bounds a pivot word by 155. Even the worst total
  $1200\cdot30\cdot255+2160\cdot30\cdot155=19224000$ is below $2^{25}$.
* [Elimination](../../lean-pressure/QS/Lib/ShellCutRank.lean#L38) checks
  $u p_i\equiv1\bmod31$ for each proposed inverse. A missing pivot fails.
  Adding $(-u r_i\bmod31)p$ preserves the equation and kills the top
  word's action. Induction on the shorter system kills the lower entries,
  then the pivot equation kills the last one.
* In [spans](../../lean-pressure/QS/Lib/ShellCutMatrix.lean#L65), $M$ is
  the finitely generated **integer** span of the columns. Take
  $W=(\mathrm{cutJet}_0,\ldots,\mathrm{cutJet}_9)+\operatorname{im}_{\mathbb Q}(\mathrm{rest})$
  in $\mathbb Q[x,u,v,a,s]$. By `row_spec` and `dot_unit` the column
  classes in the additive quotient by $W+31M$ solve every row equation,
  since the corresponding jet multiples and remainders lie in $W$.
  Thus `fullRank_sound` gives $M\subseteq W+31M$.
  [lift_span](../../lean-pressure/QS/Lib/ShellCutLift.lean#L20) applies
  the determinant trick to get $rM\subseteq W$ with $r\equiv1\bmod31$.
  Thus $r\ne0$ and rational scaling gives $M\subseteq W$. Decomposing
  in this sum gives **rational coefficients** for all eight terms and
  the required difference in the actual jet ideal. No coordinate is
  inverted and no modular membership is lifted individually.

**Wording only.** The [comment on fullRank_sound](../../lean-pressure/QS/Lib/ShellCutRank.lean#L135)
can suggest that the entire quotient has exponent 31. The proof needs this
only for the image of $M$. The class of $1$ survives multiplication
by 31 since $W+31M$ vanishes at the origin. The formal hypothesis `hx`
is exactly the condition on the column classes, and `spans` proves it.

## Use in X239 and remaining work

I checked X239 at `c0a6f49` against its handoff at `e507cf0` and its
`0080f24` checks. The definitions and target are unchanged. X239's
`checks.txt` reports only the three standard axioms for the conditional
`Direction.classify` and records the old admission in `Direction.cut_span`.
`Direction.CutSpans` in `ShellDirectionLift.lean` asks for precisely this
weight-15 identity over $\mathbb Q$. Restriction has kernel
$(H)$ for $H=b-x-v$. On forms vanishing on the parametrizations the two
vertical values, two angular values and two roots for each isotropic sign
force all eight coefficients to vanish. Taking the weight-15 component
then supplies the weight-14 quotient by $H$ modulo the jets. This explains
why `cut_span` needs no degree condition on its ideal witnesses. On each
parametrization $H$ is nonzero in $\mathbb C[T]$, so cancellation preserves
vanishing. For the rational space $U$ of these weight-14 values, this gives
$zU\subseteq HU$ for each weight-one coordinate $z$. If all three families
fail their tests, separation gives $U\ne0$. Taking $z=1$ forces $H\ne0$
before dividing. Each $z/H$, including $1/H$, preserves a nonzero
finite-dimensional rational space and is algebraic. The quartic with
leading term $8s^2$ then handles $s$.

* At `1557652` alone `Shell.ten_jets` still has the earlier admission.
  At `c0a6f49` the caller is `Direction.classify Direction.cut_span h₁ hj`.
  X251 supplies its sole missing input. Over any characteristic-zero field,
  if one weight-one coordinate equals 1 and ten jets vanish, either all
  six coordinates are algebraic over $\mathbb Q$ or the point lies on V,
  A or I. Algebraicity over $\mathbb Q$ implies algebraicity over the
  ground field, contradicting motion in `Shell.quartic_curves`. This
  feeds `Slice.families`. ORCH owns the combined check.
* In 27 the inherited [Horizon.h1_section](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L42)
  must still prove four linear and two quadratic memberships at $u=1$ for
  the isotropic exclusion. This blocks `norm_bound` and
  `QS.IndependentClockDimension.proof`. The witness is a separate admission
  at `c0a6f49`.
* As in X250 §1, 13's `Fast.Projective.curves` needs normalization of
  the formal motion in the Laurent field before specializing to recover
  the stationary rate. For 20, `principal_faces` still needs the passage
  from a place and the stationary classification. The local exclusions
  and leading residual tests are separate.

The following evidence covers the finite theorem on the cluster revision.

Lean: QS.IndependentClock.Shell.Direction.cut_span, commit cddfb513481b02e80b557abcde4ad96ab7bf0a5a, check passed
