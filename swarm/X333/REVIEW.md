# X333 proof review · 19π

**ACCEPTED at `c914c9ff3e33130d60893bad59a21db7a12a53cd`.** The
[proof](../../lean-pressure/QS/Proofs/ConicFifthSlots.lean) closes the
[frozen statement](../../lean-pressure/QS/Statements/ConicFifthSlots.lean)
by route (b) of [NL1b §§8–9](../X324/NL1b.md). No inherited or new
obligation, mathematical GAP, new trust mechanism or proposed frozen change.
The pressure tree is identical to the one built at `3c65b53`.

Lean: QS.ConicFifthSlots.proof, commit 3c65b533c4714e5596af023eab28f9e9f6d94111, check passed

This is the targeted pressure check. ORCH still has to check the combined
revision, including the 23F/H wrappers against this proof and the updated
M330 imports. I ran no package audit or comparator.

## What the proof uses

- [FifthApply](../../lean-pressure/QS/Proofs/FifthApply.lean) consumes exactly
  two `eqvT` checks and two `ShapeOK` proofs. Each branch constructs the
  **same triple for both implications**, including all three expansions
  even at half speed. Existence suffices here. Transfer to another triple
  in 23F/H uses uniqueness separately.
- I re-elaborated `from_shapes` in scratch with the same four premises,
  deleting P5 and replacing `CompatibleOn` by `d.profiles.b 0 3 = 0`.
  Changing the introduction and the two uses of `hco.2.1` sufficed.
  The result has only the three standard axioms. The oscillator laws
  still come from `RegularOn`. Neither positivity of g nor the absence,
  shear or resonance alternatives enter. Keep the agreed statement.
- `four_ok` iterates the actual [recurrence](../../lean-pressure/QS/Lib/ConicRecurrence.lean#L57)
  from the leading displacement, adding the solved free binormal term
  at each step. The two literal tables represent this **cumulative**
  displacement before conic division or setting $B_{03}=0$. Both pole
  contributions remain. These reconstruction solves are distinct from
  eliminating profile parameters with vanishing P5 rows.
- [FifthSources](../../lean-pressure/QS/Proofs/FifthSources.lean) proves
  the scalar representations directly from the pressure sources.
  [FifthOscillators](../../lean-pressure/QS/Proofs/FifthOscillators.lean)
  uses the nonvanishing spin $Z=K-A-ib$ on the connected arc. The two
  quartics have constant amplitudes multiplying $Z,Z^2$ or $Z^2,Z^4$.
  There is no division by $b$ or choice of a nonzero lower wave.
  This bypasses both errors in X324's `FifthSourceJet` and the unfinished
  `FifthStage14` and `FifthStage24` reductions. I checked the 117 project imports of the
  root. None is a scratch stage, an M330 regular evaluator or one of the
  retiring 101. Keep `QuarticRigidityPhases` and the shared quartic libraries.

## Odd sign and free solve

[FifthSpace](../../lean-pressure/QS/Proofs/FifthSpace.lean#L97) evaluates a
pair as $k^s(p(K)+bq(K))$ with $b=-\eta$. At $s=-20$ the frozen expansion
uses $(p,-q)$ since its multiplier is $\eta$. For the undivided pre-free
curl pair $c_i$, [post_C](../../lean-pressure/QS/Proofs/FifthFree.lean)
leaves columns 2 and 3 unchanged apart from division by six.
[FifthResponse](../../lean-pressure/QS/Proofs/FifthResponse.lean#L280)
lowers their shifts by multiplying by $K^2,K^3$. Thus
$[K^{10}]q_{53}=-[K^7]c_3.q/6$. The frozen $+4A\omega$ becomes
$-2A\omega/3$ at index 7, precisely [L_Q](../../lean-pressure/QS/Data/FifthStencil.lean#L311)
via [read3](../../lean-pressure/QS/Proofs/FifthTransfer.lean#L38).
The even $C_{52}$ lookups use $j-2$ with positive $1/6$, and H reads
index 8 of the already solved $Q_5$. B reads indices 10 and 12 of $c_2.p$.

A sensitive check is the coefficient of $j_4$ at full speed. Its extra
velocity is $(u^2+v^2)^2 R V_1$ per unit $j_4$. It leaves the three
pre-free displacement updates unchanged. Pairing it with the leading
disk columns gives the undivided curl coefficients
$(4K+2A,-8b,12A,-8b)$ at indices 0 through 3. Since $p_D=0$,
$6Q_5=4\omega\,\mathrm{raw}_0+D\mathrm{raw}_1$ and $Db=2\omega(A-K)$.
The contributions to L are therefore
$(-4/3-4+16/3)A\omega=0$. Reversing the odd sign would leave
$-32A\omega/3$ multiplying $j_4$. The direct fifth solve below also
gave $[j_4]C_{53}=-4b/3$. With all parameters retained the wrong sign
would change 286 Laurent coefficients of L.

## Certificate and physical inputs

1. Per speed I checked all three components in degrees 1–4 (42 disk
   coefficients) and the five parts $[qS\beta]_5$, $[SG_*]_5$, $[S]_4$,
   $[R(S\beta)]_4$, $[SJ_*]_4$ (27 coefficients). The first shifts degree
   three by two, the second keeps fifth strengths, and the rotation
   preserves degree four. The particular solution includes the fourth mean.
   The radial source adds both transported quartics. The angular source keeps $I_6$.
2. [FifthRecode](../../lean-pressure/QS/Proofs/FifthRecode.lean) maps
   the signed powers to $k,k^{-1}$ and $b$ to $-kz$ with $z=-Dk/\omega$.
   The remapping is injective on the 35 digits, bounds each factor to
   22 or 35 digits and checks that the unused inverse-A digit is zero.
   For every $0\le j\le m$, the original table column is checked against
   the sum of the matching atoms scaled by $N$, plus
   $(k^2+k^{-2}-2A+z^2)Q+x_{23}R$. Here $x_{23}=B_{03}$ in the
   differential chart. The unit pairs there are $k,k^{-1}$ and
   $\omega,\omega^{-1}$. The six rounds of quotient generation supply
   witnesses only. `checkProducts_sound` checks the original identity
   with carry guards. Missing tables and zero scales fail, and
   $(N/d)d=N$ in naturals with $N\ne0$ checks each denominator before
   cancellation. `part_eq` also proves zero beyond degree $m$.
3. The velocity and disk rules give 12 axial components, 15 rotated
   components and 48 derivatives. Two fifth velocity components are
   auxiliary. Adding the three central constants to the other 73 and
   the 17 base fields gives all 93 entries. `FifthEntries` and
   `FifthActual` identify the four products with $E,G,J,6C$ on shape
   four. The 22 grades per speed cover even unselected columns.
   [FifthSparse](../../lean-pressure/QS/Proofs/FifthSparse.lean) checks
   the nonnegative integral shift index before using it, and reduces
   $b^2$ by $(-1,2A,-1)$ at successive indices. The selected products
   come from the full expressions. [FifthProducts](../../lean-pressure/QS/Proofs/FifthProducts.lean)
   checks the signed clearing equation with divisor six only for C.
4. The slot scale is $6\cdot144^3=17\,915\,904$. In the 35-coordinate
   chart only $AA^{-1}=\omega\omega^{-1}=1$ is used in the contractions.
   For each test the dot product equals both $D$ times the transposed
   test and $r$ times the frozen integer polynomial.

| Test | Weights | $D$ | $r$ | $D/r$ | Frozen terms |
|---|---:|---:|---:|---:|---:|
| H | 42 | 268738560 | 995328 | 270 | 388 |
| L | 79 | 806215680 | 1492992 | 540 | 496 |
| B | 74 | 537477120 | 8957952 | 60 | 90 |

[check_ok](../../lean-pressure/QS/Proofs/FifthArithmetic.lean) restricts
the result to the frozen point using `below 22` on the right side.
The last thirteen coordinates are free throughout the identities.
Some disappear earlier by degree, e.g. the centered source kills the
$\mathrm{pp4}$ term. Others occur in selected slots, including $j_4$ and
quartic amplitudes. No lower pivot, $H=0$, or division by $I_2$ enters.

## Evidence checked

- I checked the [driver](cluster/build.sh) and the successful logs on
  `swarm` at `475d1c1` (33932251, shape at `de4a00a`) and `7006ec2`
  (33932252, proof at `3c65b53`). `FullShape.check`, `HalfShape.check`
  and both `lower_shape` results use only `propext`. `four_ok` and the final root
  use only `propext`, `Classical.choice`, `Quot.sound`. No module of
  either shape closure changed between runs. The large reductions
  stayed on the cluster. The largest individual peak was 73,103,240 KiB
  for `FifthShapeHalf`, 707 s in Lake.
- Locally `swarm/sw lean-pressure X333 lake build QS.Proofs.FifthApply`
  passed from cache. I checked the axioms of `from_shapes`, both
  `base_of_shape`, `quartics`, `part_eq`, `read3`, `full`, `half` and all
  three `conclude` lemmas, plus the reduced and shared versions described
  here. All used only the standard three.
- I replayed the four generators from a disposable copy of the committed
  inputs. All 18 outputs matched byte for byte. Their register hashes
  and those of the statement, D3/D4 and `ConicFifthValues` matched.
- As a separate exact check I implemented the [sources](../../lean-pressure/QS/Defs/PressureSources.lean)
  and [shape recursion](../../lean-pressure/QS/Defs/PressureShape.lean)
  in rational multivariate polynomials in scratch, without importing
  any lane generator. I inverted the strength by triangular convolution,
  formed the two covectors before taking their curl and solved
  the fifth free coefficient. I compared the unreduced fourth shapes
  with $z,B_{03}$ free modulo the two unit pairs, then used
  $z=-b/k$, $B_{03}=0$ and $b^2=2AK-K^2-1$. Both sets of 95 input
  lists including the auxiliaries and all four residuals agreed. I checked
  106 full-speed and 74 half-speed slots, including 5 and 29 zeros respectively.
  Both the literal
  weighted sums and the post-solve rows gave the table above. The
  smallest K exponent in $Q_5$ was $-8$ at full and $-10$ at half speed.

## Integration and simplifications

- **Use the shared half shape.** I typechecked `p5Rows` with
  `{t : TTab} (ht : RepT (vars d A w U V) J B (Pressure.shape d 4) t)`
  before `hc4`, using `t` in all three columns and `ht.mono` in
  `rep_terminal`. `repT_eqv (env h).guards (four_ok h) HalfShape.check`
  supplies exactly this, including the degree needed for differentiation.
  Import the table in the generated jets, keeping the library generic.
  My separate polynomial calculation verified all six fourth-order
  columns with the original conic quotients at `80b662a` and `5f15a65`
  using the literal displacements, retaining $B_{03}$.
  The comparable X330 profiles (33932246 and 33935684, logs at
  `dee2d0a`) took 880.73 vs 338.08 s wall, 843.73 vs 267.30 s CPU,
  and 82,247,676 vs 21,844,336 KiB peak on different nodes. The shape
  check remains a prerequisite. Whole-build wall time is unmeasured.
  Full speed admits the same interface. Pass `four_ok h` until separately
  timed. X328's private six-row proof can use this generic lemma too.
- **Retire the unused regular evaluators** with the corresponding
  register and replay entries once combined consumers are checked.
  These are `ConicFifthSlotsFull`, `ConicFifthSlotsHalf`, `ConicFifthSlotsEval`
  and `projected_eval.py` (also referenced by M330's historical diagnostic).
  Keep the arithmetic chains and pole proof. Join the two 19π sections
  in [CALCULATIONS](../../lean-pressure/CALCULATIONS.md) and remove the
  stale claim that identifying the specialized factors is still required.
  Keep X329's `tau` fix and X333's public `mono_remap`.
- **Share repeated numerators** in [fifth_projection.py](../../lean-pressure/gen/fifth_projection.py).
  Keep the current factor IDs keyed by denominator and coefficients.
  For each repeated coefficient tuple emit `⟨den, facFirst.p⟩`.
  This preserves the denominators and every occurrence definitionally.
  It reduces term literals from 34,234 to 23,304 and 51,443 to 34,943.
  I compared the full-speed originals and aliases in scratch with one
  requested Lean thread, cached `swarm/sw lean-pressure X333 lake lean`.
  Both passed. Wall time was 22.54 vs 18.99 s, user 38.14 vs 30.99 s,
  system 2.58 vs 2.54 s, peak 2,436,936 vs 2,254,032 KiB. These are
  single-file measurements. Half-speed and downstream timings remain
  untested. Only 142 literal terms are shared across the two banks at
  identical denominators, too few to justify another shared module.
- Minor cleanup can drop unused `Recode.Chart.pos` and `Affine.Tag.A`.
  With M330's split, `ConicFifth` needs the layout lemmas and
  `FifthArithmetic` needs `CertLayout` and `CertProducts`. Neither invokes
  `Step.sound`. These suggestions are optional and were left out of the
  reviewed sources.
