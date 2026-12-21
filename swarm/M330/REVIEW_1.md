# M330 proof review

**ACCEPTED for the route-independent arithmetic** at
`668cc93168fdde3721b6a199d09a3b8778aa8058` (diff from launch `283e50b`).
I found no proof blocker, new or inherited `sorry`, named obligation, mathematical GAP or proposed
change to a frozen statement. No frozen statement is proved here. The data comments need a sign
correction (item 4). Keep the chain roots independent of the evaluators. Before optimizing those
tables, decide which contractions 19π will actually use. Item 2 works either way. In a scratch
trial it cut the two conversion tables from 3,077 integer terms to 1,109.

## What I checked

- I followed the pressure workflow. The following **cached** build passed (5,711 jobs including
  dependencies). The four roots cover the 15 new Lean modules.

  ```sh
  SW_MEM_GB=4 swarm/sw lean-pressure M330 lake build QS.Proofs.FullSpeedTestChain QS.Proofs.HalfSpeedTestChain QS.Proofs.ThirdSpeedExclusionChain QS.Proofs.ConicFifthSlotsEval
  ```

- I compared [the writer's roots](M330Axioms.lean) with [the reported axioms](axioms.txt) and
  ran `#print axioms` via `swarm/sw lean-pressure M330 lake lean` on a scratch module importing those
  four roots. I added `QS.Products.{mono_eq_prod_lt,mono_split,eval_liftP,eval_below}` and included
  **every** theorem in the nine new data files. The 13 chain and contraction theorems and nine
  public Lib theorems use only `propext`, `Classical.choice`, `Quot.sound`. All 149 data theorems
  use only `propext` (4 certificate sums, 22 steps, 14 bounds, 2 pole identities, 105 slots and
  2 contractions). The two contractions alone would miss the slot checks. I scanned the changed
  Lean sources for holes and trust escapes. No package audit or comparator here. ORCH checks
  the combined revision before merge.
- I checked the M279 source copy against git at `cabacb1`, ran [compare_m279.sh](compare_m279.sh)
  and compared the changes with [M279 review, item 8](m279/swarm/M279/REVIEW.md) and
  [X313's review](../X313/REVIEW.md). The certificate split, dropped unused factors, moved
  `Lreg` and `Breg` and updated references preserve the checked polynomials. No route (a) bridge
  entered the package.
- In a temporary copy, via `swarm/sw run M330`, I regenerated X313's JSON (97,336 bytes,
  SHA-256 `736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d`), ran
  [X313's integer replay](../X313/replay.py) (11,615 products passed), then ran all six generators
  in [replay order](replay.sh). All nine outputs matched the checkout byte for byte and their
  individual [register](../../lean-pressure/STATEMENTS.md) hashes. I checked the
  [calculation entry](../../lean-pressure/CALCULATIONS.md) against the generators and measurements.

## Proof scope and remaining work

**Checker.** The method is M279's with a new operand order. In [CertProducts](../../lean-pressure/QS/Lib/CertProducts.lean)
`mulO` tests `noCarry` on the two bitwise bounds in the order actually passed to `mulP`.
The reverse case uses `eval_mulP` and commutativity. Failure propagates through the product and
sum to `false`. `val_redP` needs exactly the two unit pairs. In [CertStep](../../lean-pressure/QS/Lib/CertStep.lean)
the zero hypotheses concern the raw input and second entries of the remainder pairs. Cancellation
requires the output coefficient and each listed factor to be nonzero. There is no division by the
raw multiplier. `below 5` justifies reusing index 5 and `eval_liftP` reads the shifted certificate.
No new oracle or trust assumption.

**Dictionary for the next proofs.** I decoded the packed inputs and compared coefficients with
the rational X312/X313 outputs before clearing denominators. Each number below multiplies the
source expression on **X312's representatives** to give the Lean array. Here $q=Q_4[-1]$,
$c=C_{42}[0]$, and $I=I_2$. The original rows need the additional comparisons below.

| Consumer | Lean arrays in order | Scaled source expressions in the same order |
|---|---|---|
| 23F | `rawF, rawD, rawJ, Lreg, Hreg, L83` | $6r_3, 30D, 12r_4, 172800L, 9H, 360L_{83}$ |
| 23H | `rawQ, rawM, rawP, Breg` | $Q_3[0], 10(3ωc-2Aq), 5j_2 q\vert_{V=0}, 1440B$ |
| 26C | `rawQ2, rawQ, rawR, rawS` | $243Q_2[-1], 3645Q_3[-1], 7873200Q_4[-1], 492075Q_4[0]$ |

- [Full speed](../../lean-pressure/QS/Proofs/FullSpeedTestChain.lean).
  For $A>1, ω≠0$, `rawF_I0` excludes $I=0$ given F vanishes. Thus `H_rel` forces
  $J=r_4=0$ when H vanishes, and `L_rel` gives regular L from restored $L_{83}$.
  This order matters. The branches $V=0$ and $4V=ω(1-2AI^2)$, including coincidence, map to
  $(A^2,ω/(AI),AI^2)$ and the two constant certificates. The only extra factors on the
  output sides are I or I². T2 must supply the branch disjunction and the tests from the
  lower equations and 19π, including justification for removing the third pole.
- [Half speed](../../lean-pressure/QS/Proofs/HalfSpeedTestChain.lean) and
  [4/3](../../lean-pressure/QS/Proofs/ThirdSpeedExclusionChain.lean).
  The respective relation inputs equal $-960ω^3\,\mathrm{relB}$ and
  $4ω^2\,\mathrm{relB}$ at $r=I/ω-A$ and $I/ω-A/3$. The six conversions have empty
  factor lists. The targets are nonzero multiples of $A^2(A^2-1)^2(36A^2+25)$
  and $A^7(A^2-1)^2$. T3 still needs the actual half-speed tests, in particular
  $j_2 q|_{V=0}=0$ from $q=0$ and $j_2V=0$. T1/X328 must still derive the four 26C
  inputs from P5 on the conic with its cubic wave.
- **B₀₃.** None of the Lean implications mentions it. I repeated the symbolic comparison
  in [c03_probe.py](c03_probe.py), also restoring the fourth pole for H and $L_{83}$,
  and leaving `j4` symbolic as well as `c03` in X313's `Third`. The inputs above were
  unchanged. At 4/3 the pivots gave $c_{21}=c_{03}$, $e_{13}=e_{31}=c_{03}/2$,
  $U=0,V=4ω^3/243$. This is an exact check in the same reconstruction, with no Lean
  identification of the physical inputs. The frozen 26C on `swarm` leaves B₀₃ free.
  It can stay free through the pivots. For full speed the five named slot values in
  [c03_probe.txt](c03_probe.txt) change (26 factor occurrences, nine distinct polynomials).
  The frozen 19π on `swarm` supplies `CompatibleOn`. M279's route (a) gap is outside this harvest.
- [19π](../../lean-pressure/QS/Proofs/ConicFifthSlotsEval.lean).
  The contraction theorems equate the weighted **stored** slots with the regular tests.
  The slot checks separately certify the supplied lists of products. X313 has 79/74
  universal weights for L/B, 47/58 slots reached by recorded products, and 41/44 nonzero
  slot values. The plan's 47/44 mixes two counts. To use these tables, P19π must justify the
  support (including the 32/16 unrecorded slots), erasures, lower factors, scales and weights,
  and connect the physical rows to those products. Even for a computed zero slot this needs proof.
  P5 gives no hypothesis H = 0 for 19π. Restoring the fourth pole there needs a proof of the
  actual functional's response. The literal `L_rel` identity alone cannot provide it.

### Fit with the concurrent work

I read the register, statements and relevant sources on `swarm` at `1ae6287` for integration
context only. This verdict covers M330 at the hash above. All four X325 names now match frozen
statements. Update “not frozen yet” in `CALCULATIONS.md` near line 404 at integration.

- `QS.Pressure.FifthValues.point` has the first six coordinates of full and half `pt1`, the
  first five of third, then further coordinates up to 22 in all. `value` unfolds to `Cert.eval`.
  The frozen H, L, B use `coeffH`, `coeffL`, `coeffB` divided by 270, 540, 60 **before** elimination. Substituting
  them directly for the local arrays as suggested in [result.md](result.md) would change the
  identities. Also 19π produces a representation, while 23F/H quantify over every `FifthSlots`.
  Transfer by uniqueness to the supplied representation. Use existence again in the application.
- `swarm/X324/NL1a.md` §4 and `chain_check.txt` give precise intermediate goals after 16 pivots.
  At full speed use $3ω^2F=Q_4[-1]-(A/2)Q_4[-2]$ before any division by I. Then `rawF` is
  $6F$. On the unstripped rows the comparisons of `rawD, rawJ, Hreg, L83` with
  $30D,12r_4,9H_*,360L_*$ hold **modulo F**, with quotients of 5, 3, 7, 18 terms.
  Keep the fourth pole through the comparison with `L83`. The half-speed scales are exact
  after the pivots and $q=q|_{V=0}-8ωV/5$ gives the needed P. These are handoffs for T2/T3.

## Ranked simplifications and organization

### 1. Give 19π one contraction proof and share the checker

Keep the present split for the harvest. `swarm/X324/NL1b.md` §§7–8 proposes going straight from
the **unpivoted** chart to all three frozen sums, retaining both poles and checking 180 slot
identities. If that path passes and leaves no consumers, retire the two `Data.ConicFifthSlots*` tables,
`Proofs.ConicFifthSlotsEval` and `gen/projected_eval.py` together with their register and index
entries. Keep the three independent chains, including `FullSpeedTestPole`. This removes a second
set of representative choices and scales from the live proof. Gross avoidable cost from the
[last Lake pass](build_times.txt) is 17 + 42 + 3.5 module seconds, about 72 CPU seconds, with a
largest sampled single-module peak of 2,165 MiB. The generic proof has its own cost. No net
package speedup or peak reduction follows from those numbers alone.

At that point the chains can also shed the stencil denominators. I get coefficient gcds of
480, 3,840 and 960 for `Lreg`, `qJ` and `Breg`. Dividing the L identity through by 480 puts
both L arrays on scale 360, and dividing `Breg` by 960 makes `eB` use just $-ω^3$
times `relB`. This would clarify the constants, with little time saving. Preserve the current
scales while the contractions or downstream pivots depend on them.

For either path, use `QS.Lib.CertProducts`. X324's scratch `emit_arithmetic.py` lines 24 and 202
copy M279's `ProjectedCheck` as `FifthCheck`. In `FifthArithmetic` and `FifthProducts` qualify
`QS.Products.checkProducts` and `checkProducts_sound` to avoid the local `Products` pair-list
alias. Recheck the data with M330's operand order. This avoids maintaining two versions of the
same soundness proof. `low`, `low_eval` and `mono_short` there also reduce to `below 22`,
`eval_below` and `RowLift.mono_eq_prod_lt`.

### 2. Make the bivariate raw multiplier a single monomial

Share the elimination loop in `gen/projected_{half,third}_convert.py`. Both already have
$\mathrm{relr}=e(I-v)$, $\mathrm{relB}=d(ω^2S-λ)$ with the following parameters.

| Family | $v$ | $e,d,λ$ | $S$ |
|---|---|---|---|
| 23H | $ω(r+A)$ | $1,1,2$ | $A(r^2+13)-10r$ |
| 26C | $ω(r+A/3)$ | $3,4,27/4$ | $9Ar^2+A-18r$ |

Use the existing Laurent shift $M=A^{-a}ω^{-b}$. Write $M\,\mathrm{raw}(v)=\sum_{i=0}^m c_i ω^{2i}$
and $\mathrm{raw}(I)-\mathrm{raw}(v)=(I-v)h$. Replace the expanded $MS^m$ by $N=MT^m$
where $T=λω^{-2}$ uses the existing inverse coordinate. Use the following signed multipliers
in `Step.rest`.

$$
 q_r=-Nh/e,\qquad
 q_B=\frac{1}{dω^2}\sum_{i<m} c_i λ^i
       \sum_{k=0}^{m-i-1} S^{m-i-1-k} T^k .
$$

Since $S-T=\mathrm{relB}/(dω^2)$, the sum $N\,\mathrm{raw}+q_r\mathrm{relr}+q_B\mathrm{relB}$
is the same $\sum_i c_i λ^i S^{m-i}$. Keep the A-copy term and output coefficient, clear
denominators and divide the common integer content. No extra guard. All six steps passed in
scratch, including the original chain bodies and standard axioms on both exclusions. Integer
literal terms fell **2,081 → 713** and **996 → 396** respectively (`qP_1` alone 972 → 225).
This reduces CPU and peak, with a single derivation to explain and maintain. See timings below.

### 3. If the specialized slot tables survive, share integer factors

- **Simple option.** `projected_eval.py` keys `fid` by the rational polynomial's string, then
  moves denominators into the row multiplier. The 264/348 identifiers denote only 175/235
  distinct integer lists. Emit `def facN := facFirst` for repeats. This preserves order, IDs,
  scales and provenance, and cuts factor literals from 4,889 to 3,454 and 7,262 to 5,114.
  Expect less elaboration. Just four one-term lists are common across speeds, too little to
  justify another shared data module.
- **Measured option.** Extract each factor's signed coefficient gcd so the first coefficient
  in increasing code order is positive. Fold it into the leading monomial. Drop factors equal
  to one. Within a slot group by the sorted list of remaining factors (lexicographic on
  code/coefficient lists, keeping repetitions), add the leading polynomials, drop zeros and
  number factors by first surviving use. This leaves 147/200 factors and **909/1,657 rows**
  from **1,557/2,864**. The unchanged checker passed all 105 new product checks against the
  original slots and both contractions against the original targets. No packing or new checker
  for products of sums is needed for this saving.
- **Cost of that option.** This trial certifies the regrouped lists. A Lean identification with
  the physical signed occurrences, including cancellations, is still needed. X324's `factors_L.txt`
  and `factors_B.txt` already track 409/541 named entries and scales for the original lists.
  Prefer the simple option if regrouping would complicate that proof.

### Measurements for 2 and 3

I ran each checked-in file and its scratch variant once, serially on cores 10–11 with cached
imports, using `SW_MEM_GB=4 /usr/bin/time -f '%e %U %S %M' swarm/sw lean-pressure M330 lake lean FILE`.
Times include the wrapper, with no olean output. CPU is user + system. RSS is the largest
individual process peak in the invocation. These are exploratory comparisons under varying load.

| Data module | Wall s, old → trial | CPU s | Max RSS KiB |
|---|---:|---:|---:|
| HalfSpeedTestConvert | 6.02 → 3.00 | 6.99 → 3.77 | 1,551,740 → 1,318,524 |
| ThirdSpeedExclusionConvert | 3.50 → 2.66 | 4.37 → 3.31 | 1,360,396 → 1,276,928 |
| ConicFifthSlotsFull | 60.54 → 39.67 | 24.16 → 16.99 | 1,745,084 → 1,648,340 |
| ConicFifthSlotsHalf | 56.06 → 43.38 | 46.93 → 33.57 | 2,200,120 → 1,882,980 |

In a separate trial I appended the chain bodies to the conversions. I initially enabled
`linter.all true` in the half-speed scratch file and an optional linter failed on a private
`pt2` matcher. Both chains passed with the generated section closed and the usual proof
settings restored. No production source changed.

### 4. Convert F once before splitting on V

`FullSpeedTestConvert` has `rawF = rawF0V = rawF1V` as lists, both `hVF` empty, the same
three `qF` multipliers twice and `in0F = in1F`. Prove `below 5 rawF` once and use a single
`Step.sound_below` for F before the split. Pass that result to both branches. Factor out the
shared `I ≠ 0` argument from `regular_L_excluded` and `regular_tests_excluded`. This takes
16 steps to 13, removes two vacuous substitutions and makes the pole argument easier to follow.
The affine D, J, L also have identical `hV` across branches, so can share those lists. Their
specializations and final certificates really do differ. Keep the I and I² cancellation guards.
Expect a small build saving.

**Correct the generated comments even if the steps stay.** `gen/projected_convert.py` line 357
stores `-h` as `hV`. Line 414 must print `s·raw - rawXV + hV·relV = 0`. All eight comments
use minus and six have a nonzero multiplier. For example `hVD0` is $-96A+288A^2 I^2$
and `vD0.rest` adds it times V. Regenerate and update the register hash. Also the positive
expression in the `rawF_I0` docstring is for `rawF`, six times the residue. Both fixes are
expository only.

### 5. Reuse existing polynomial lemmas and separate layout from elimination

- [RowLiftSound](../../lean-pressure/QS/Lib/RowLiftSound.lean) lines 83 and 118 already give
  `QS.RowLift.mono_eq_prod_lt` with the same statement and `eval_const` over any commutative
  ring. They are publicly imported through `PressureInputTable`. Qualify those calls in
  `CertStep` and `FullSpeedTestChain` and remove the duplicate proofs. Keep `mono_eq_prod8`
  for simplification. Immediate readability gain, negligible timing change.
- Put `below`, `eval_below`, `mono_split`, `liftP`, `eval_liftP` and the small-code corollaries
  with general `Cert` layout lemmas if reused. This avoids importing `Step` and the pressure
  reduction just for coordinates. `Lib/ClockDiskInputWide.within, extend_val`,
  `Lib/ClockDivergentJet.within`, `Proofs/PlaceZeroSignedQuarticVars.short, val_short` and
  `Proofs/HalfSpeedExample.triple, atPoint_eval` repeat the bound or specialize its evaluation
  lemma. `mono_lt_256` covers `Proofs/TransverseCenterRightModel.mono_small`. Prefer one
  public version going forward. Avoid rebuilding soon-to-retire families for cosmetic changes.
- Keep `CertProducts` for checked products of arbitrary length modulo two units. `CertSum`
  checks pairs, `RowLiftAltLaurent.checkLaurent` uses shifted pairs, and `ActiveClockFieldPacked`
  lacks that reduction. Try `List.length` in place of `lenP` as in `PressureInputTable.mulPair`,
  keeping the selected order's carry check (`val_mulPair` asks for both). Try returning a
  singleton product directly as `ActiveClock.Packed.prod` does. Currently `prodO` starts with
  one and multiplies the last factor by it even for the 4,421 slot rows. Potential small CPU
  gain, unmeasured because kernel caching can share those multiplications.
- For the narrower pivot implications, `Lib/QuarticRigidityCheck.vanishes_of_sum` and X328's
  `Lib/ConicSlots.consequence` share the `checkSum` argument with zero right factors. The
  latter allows a nonzero integer leading coefficient. A common `Cert` lemma could serve both.
  Keep `Step.sound` for its more general output factors. This saves proof duplication only.

### 6. Give the coordinates and the generator one source each

Share `pt1` up to six coordinates, retaining the public names and taking V = 0 for 26C.
Use `eval_below` to compare with `FifthValues.point`. X328's `Conic.base` agrees only through
index 4, sets 5 and 6 to one and has U,V at 7,8. Transport V explicitly where needed.
Half and third can share `pt2` parameterized by r and the `agree` and `eA` proofs. Keep their
relation and positivity proofs local. Retain the names and path of 26C's `raw*` lists, read
by X328's `gen/conic_pivots.py`. This reduces the risk of silent coordinate drift.

Use `swarm/X313/certificates.py`'s `lower(a)` and `project(p)` where repeated by the full,
half and evaluator generators. Share integer formatting and parsing. Move `projected_eval`'s
`sys.argv` selection inside `main` so importing it with a JSON argument works. In the common
bivariate loop, assert proportionality directly to the X313 input when no stripping occurs.
Keep the equality checks and the separate family-specific pivots. Less bookkeeping and easier
replay, with little expected effect on Lean time.

### 7. Use the overlap with 23 for cross-checks only

I decoded the older `Data/QuarticRigidity{Full,Half}Cert` at $(A,ω,I)$ and compared exact
Laurent coefficients with M330. In the older names I obtain

$$
 \mathrm{Q4a}=-AωI^2\,\mathrm{rawF},\qquad \mathrm{Q4b}-2A\,\mathrm{Q4a}=5Aω\,\mathrm{rawF},
$$

$$
 \mathrm{rawQ}=ω\,\mathrm{Q3},\quad \mathrm{Breg}=960ω^3 \mathrm{C52},\quad
 \mathrm{rawM}=ω\,\mathrm{C42}-8Aω^2 \mathrm{Q4},\quad \mathrm{rawP}=2ω^2 j_2 \mathrm{Q4}
$$

with the solved half-speed $j_2$. The latter pair does not by itself recover both zero
tests of `Proofs/QuarticRigidityHalfSummary` when $j_2=0$. Avoid importing the old chain.
This keeps the shorter ending independent and avoids rebuilding 23. A separate literal scan
over `QS/Lib`, `QS/Data` and `QS/Proofs` found no exact match between 561 distinct new lists
and 4,549 older lists. Scope was standalone `def … : CPoly` or `Cert.CPoly` lists of at least
three terms in decimal or `Int` constructor form, excluding runs of 160 or more digits. It
does not cover inline expressions, mixed syntax, changes of scale or variable recodings.

## Reading the writer's timings

The import saving is real. The reported 20.0/14.8 s against 41.5/63.9 s concern the 23F/H
chain builds. The evaluators still cost time elsewhere. The two lanes had different allocations,
and [M279's 26C figure](m279/swarm/M279/result_1.md) gives 5.2 + 2.7 s incrementally plus
about 1 s for the certificate. I would omit the 15 s comparison. The [alternating trials](ab_runs.txt)
support the direction of both changes. The 18% combines endpoints across sessions. Only the
evaluators have a separate linter comparison, so the upper end of “10–20%” for conversions in
the calculation index is an estimate. Use individual module CPU times and sampled peaks for
planning. The integrated build and package audit remain with ORCH.
