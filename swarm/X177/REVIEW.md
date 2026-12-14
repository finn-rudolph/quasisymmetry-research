# X177 statement referee report · careful review

2026-12-14 06:31:52 EST (from `date`). Reviewed commit `1ce13dae9e6282ae30f3e1c984f47bb0623a2315`. Since the launch
commit `3109ef4` the lane adds 40 files and modifies only `lean-pressure/STATEMENTS.md`. Referee: Fable 5.2,
cores 0–3, 4 GB.

## Important

**All five statements, all five witness statements and all six definition files are FAITHFUL. No edit is
required.** The Lean text says what companions 12–16, the graph entries [f5853066] and [59416ee3] (in the
companions' scope), X157 with its review, X162/geometry §§2–3, X164/audit §2 and the five English files say, with
the same hypotheses, quantifiers, signs, units and normalizations. I found no junk value that can satisfy a
hypothesis or a conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit, build and axiom audit included (see
[The check](#the-check)). The ten new proofs are whole `sorry` stubs, as the brief assigns, so **nonvacuity is not
yet proved in Lean**. I reran the lane's two exact replays; both outputs match the tracked transcripts byte for
byte (see [My own checks](#my-own-checks)).

Nothing here changes the graph or another lane's work. Five facts the user should have in view:

1. **13 and 14 are stated on formal scalar data and are stronger than 16 needs.** 13 has no spatial closure, 14
   has no period at all and holds on any open interval. The sources support both forms (companion 13 "for actual
   periodic coefficients"; X157/REVIEW §4 "rules out even one moving arc"). The proof lanes must prove these
   forms. 16 itself uses 14 only on the whole line with the data of an actual disk.
2. **15(1) deliberately stops at "constant or travelling wave".** Constancy is asserted only in 15(2), for an
   actual filling. This is the companion's "do not treat the finite rows alone as sufficient".
3. **16 is the circle only.** The global rotation of `B` and of each torus in [59416ee3] is in no statement of
   this lane (ambiguity 5).
4. **In Lean, `Covers` and `HasRows` are witnessed only with positive sign and unit scale.** The doubled controls
   test only the hypotheses at sign −1. I checked by hand that each doubled control is covered by the *same* disk
   as its unit control with `ε = −1`, `c = (2, 1/2)`. [Optional edit O1](#optional-edits) states this in Lean.
5. **One command of the rule was denied to me**: regenerating the blind packet with `check.sh blind`. I compared
   the packet with the originals by `diff` instead (see [The check](#the-check)).

Order of reading: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since, sha256 `1d28b49859ebc14e…`; its header time is the one the prompt supplied, since phase 1 had no
shell); then `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`, the [brief](BRIEF.md),
[notes](NOTES.md), [result](result.md), the five English files, the commented originals, the register, the
[interface tests](../../lean-pressure/QS/Tests/RankOneInterfaces.lean) and both lane scripts; and the sources:
graph [f5853066](../../knowledge/graph/f5853066.md) and [59416ee3](../../knowledge/graph/59416ee3.md),
[companions 12–16](../../rounds/R24/formalization/companions.md), X157
([disk](../X157/disk.md), [transverse](../X157/transverse.md), [bounded](../X157/bounded.md),
[lproject](../X157/lproject.md), [constant](../X157/constant.md), [result](../X157/result.md),
[REVIEW](../X157/REVIEW.md), the scripts `lflow.py`, `lpole.py`, `lrod.py` and the transcripts `controls.txt`,
`vcheck.txt`, `momcheck.txt`, `geometry.txt`), [X162/geometry](../X162/geometry.md),
[X164/audit](../X164/audit.md) and [X164/REVIEW](../X164/REVIEW.md), S6 lines 915–989, Q5 §§1–3 and 4c–4f, and the
English of 06. I did not reread the inner proofs of X157: this review is about what the statements say, not
whether [f5853066] and [59416ee3] are proved.

## Verdicts

### Statements

| Statement | Verdict | What it says, and the basis |
|---|---|---|
| `QS.RankOneDisk` | **FAITHFUL** | Companion 12, [f5853066], X157/disk (1)–(2), REVIEW §1. (1) For every filling of 41, every core data of 05 and every sign `ε` with primitive Hessian of rank one and sign `ε`: there are units `(b₀, d)` and one chart `(l, x, y)` on a full period times a small disk with `‖B‖ = 1 + x`, unit area density, `B/F = q∂_l − H_y∂_x + H_x∂_y`, the radial gauge with the actual multiplier `ρ = εA₀r_h/b₀`, branch V or L, periodic smooth `k, τ, s` obeying the tilt law, agreement of `q, Λ` and the shape with the recurrence through degrees 4, 3, 4, and all curl rows `(m,i)`, `2 ≤ m ≤ 4`, zero. (2) For all formal data, smooth with `k > 0` on an open set and obeying the tilt law: the change of the columns under a trial `f x^m`, and `R₂₁ = 4DE + K(d₃ − 2se + s²j) + j/K` when `b = 0`. |
| `QS.RankOneDisk_witness` | **FAITHFUL** | English witness, S6 972–980, X157/controls. For every `p₀` both controls of 06 have unit disks with `I = 1/2`, `P = −1`, `k = 1`, `τ = s = 0`, in V with `H₄₀ = 16`, in L with `e = 0`, `H₀₄ = 1`. Separately `b = 0, h = 1, k = 1, τ = 0, I = 1/2, s = 1, j = 1` gives `R₂₁ = 2`. |
| `QS.TransverseKernelRigidity` | **FAITHFUL** | Companion 13, X157/transverse steps 1–5, REVIEW §§1–2. Smooth real `L`-periodic V data with `k > 0`, the tilt law and the six rows `R₂₀, R₃₂, R₃₀, R₄₃, R₄₂, R₄₀` on the line have constant `k` and `τ`. The gauge `InV` is exactly bounded.md 150–161. |
| `QS.TransverseKernelRigidity_witness` | **FAITHFUL** | English witness. The vertical control satisfies all six rows with `G = 1/4`. A nonperiodic moving arc `k = √(1+l²)`, `s = l/(1+l²)`, `τ = −1/(1+l²)` with `G = 0` passes the tilt law and `R₂₀ = R₃₂ = 0` and has `R₃₀ = 2/K`. |
| `QS.BinormalMixedRigidity` | **FAITHFUL** | Companion 14, X157/lproject, lsurface, lcurve, REVIEW §4. L data with `e ≠ 0` (so `d₃ = 0`, `j = 0`, `H₀₄ ≥ e²/8`), smooth with `k > 0` on a nonempty open interval, with the tilt law and rows `R₂₀, R₂₁, R₃₀, R₃₁, R₃₂, R₄₂, R₄₃` there, have constant `k` and `τ` on it. |
| `QS.BinormalMixedRigidity_witness` | **FAITHFUL** | English witness. A new rotational control with radial Hessian, `e = −2`, `H₀₄ = 1/2 = e²/8`, `I = 1/2`, `P = −1`, `k = 1`, `τ = s = 0` and all rows of 14. |
| `QS.BinormalSliceRigidity` | **FAITHFUL** | Companion 15, X157/constant (1)–(4) and §3, REVIEW §3. (1) Periodic L data with `e = 0` and the rows through degree three have `d₃ = 0`, constant energy `E > 0`, `Dw = 2wx`, `Dm = 1 + 2y/w`, the two moment laws where `x² + y² > 0`, and, if `k` varies, one travelling wave `(v, c)` on the whole line. (2) For an actual filling, every disk with the conclusions of 12 in L at `e = 0` has constant `k` and `τ`. |
| `QS.BinormalSliceRigidity_witness` | **FAITHFUL** | English witness, X157/REVIEW §3. The radial control has the lower rows, `2y/w = −1` and `r > 0`. A local wave `v = 0, c = 1`, `I = 0`, `P = −9`, `k(0) = x(0) = 1`, `s(0) = 0`, `H = x²/2` through degree five satisfies the tilt law and the rows through degree three with `Dk > 0`. |
| `QS.RankOneCircle` | **FAITHFUL** | Companion 16, [59416ee3] (circle part), X157/result steps 1–4. For every filling, core data and sign as in 12: `Γ` is the whole round circle of radius `1/κ` in the original units, with a one-turn arclength parametrization along `B/‖B‖` of constant curvature `κ > 0` and zero torsion. Either sign, any pressure. |
| `QS.RankOneCircle_witness` | **FAITHFUL** | English witness. Both unit controls, and both controls transported by `x ↦ −2x` with field `−2B`, pressure `4(p₀ − Ψ)`, primitive `−8Ψ`, pairing 4, `F₀ = 4`, `Ψ₀ = 0`, sign −1. |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/RankOneSources.lean` | **FAITHFUL** | `h, b, a₃, d₃, e, j` are derivatives of `H`, `higher i j` ordinary coefficients in degrees 4 and 5, `P₁ = p″(0)`, `A₁ = a″(0)`. `InV` is the centring of bounded.md 150–161 (`d₃ = H₃₁ = 0`) with the consequences of the strict minimum (`a₃ = 0`, `H₄₀ ≥ 0`, `H₄₀ = 0 ⇒ H₅₀ = 0`). `InL` is lproject 1–10 (`j = 0`, `H₀₄ ≥ e²/8`, shear to `d₃ = 0` only if `e ≠ 0`). The tilt law is S6 930–970 with `c(0) = 2I`. `q` and `Λ` are the two source equations of disk.md with `a(H) = 1 + (−2I−P)H + A₁H²/2`, `p′(H) = P + P₁H`. |
| `QS/Defs/RankOneRows.lean` | **FAITHFUL** | Basis `(N/k, kL, T)` with metric `(1/K, K, 1)`, the velocity with the Frenet terms and `q(Ds)x∂_z`, the two pairings, the three solves `Δw = −[xE₁+zE₂]_m/m`, `Δn = [W·W − 1/F]_m/2`, `Δv = −∫[det − q/F]_{m−1}dz`, the V pivot and the L free function. `row m i` is the coefficient of `x^{m−1−i}z^i`, as in X157. The row sets are those the three sources use. |
| `QS/Defs/RankOneDisk.lean` | **FAITHFUL** | `IsStrengthDisk` is the chart of disk.md and S6 926–970. The clauses `normalized` and `force` follow from the three pairings and the Hamiltonian velocity (checked by hand, signs included). `Covers` is the signed similarity `S(u) = εdu`, `B_* = εB/b₀`, `p_* = p/b₀²`, `g = dA₀/b₀`, `gH = εd²(Ψ−Ψ₀)/b₀`, `ρ = εA₀r_h/b₀` (X157/REVIEW §1, X162/geometry §2). |
| `QS/Defs/PhysicalRankOneRows.lean` | **FAITHFUL** | Jets are taken in the unsheared chart, the tilt is `⟨X_x, L⟩/k`, the moving variable is `z = y + sx`. `central`, `transverse` and `binormal` are consequences of the other clauses, consistent with them. |
| `QS/Defs/BinormalMoments.lean` | **FAITHFUL** | constant.md (1)–(4): `w = K`, `x = Dk/k`, `y = τ − I`, `m = −s`, `g = 2E² − 2I²E`, `λ = 2I`, `C = 2I − P`, `(p₀..p₃) = (3H₃₁/4, H₂₂/2, 3H₁₃/4, 3H₀₄)`, the extra `−DS`, no mean subtraction, laws on `r > 0`. |
| `QS/Defs/RankOneExamples.lean` | **FAITHFUL** | The controls of 06 with their unit disks, the new mixed primitive, and the doubled reflected controls. The constants `4, −8, 4, 4, −1` are right (hand check). |

The other 27 definition files in the import closure are frozen. I read them blind and unfolded them in the
back-translation. The lane changed none of them (hashes verified by the check).

## Comparison

Lean and English agree clause by clause for all ten statements. I found no difference between them. The
differences between the sources and that common text are these.

| # | Where | Difference | Class | Flagged by the lane |
|---|---|---|---|---|
| 1 | 12, 15(2), 16 | X157's verdict assumed nonconstant pressure and a fixed marking. The statements allow every filling of 41 and any core data, constant pressure included. | Harmless. X164/audit §2 and X164/REVIEW line 52 give `a_H(0) = −2I − p_H(0)` with `p_H = 0` in both orientations. Companion 16: "any pressure slope". | Yes |
| 2 | 12 | The companion writes `H = (Ψ−Ψ₀)/A₀` in unit strength. Lean has `H = εd(Ψ−Ψ₀)/A₀` with explicit units. | Harmless. Equal at `b₀ = d = ε = 1`. I checked the scalings of field, pressure, generator, primitive and multiplier. | Yes |
| 3 | 12 | `InV` omits `H₄₁ = 0`, which the centring also gives. | Harmless. A weaker conclusion, not assumed in 13. bounded.md 150–161 sets only `d₃ = H₃₁ = 0`. | No |
| 4 | 12, 15 | `InL` leaves `d₃` free when `e = 0`. | Harmless. 15(1) concludes `d₃ = 0` from `R₂₁` and periodicity, as constant.md does. | Yes |
| 5 | 12 | The bounds on `ρ` are in chart derivatives and powers of `‖H_x‖ + ‖H_y‖`. 07 bounds spatial derivatives by powers of `‖dΨ‖`. | Harmless. Equivalent on a smaller disk, since the chart is a diffeomorphism near the axis. The radius and constant may depend on both orders. | Yes |
| 6 | 13 | Formal periodic data without closure. The conclusion is `k, τ` constant, not the tilt. | Harmless, see ambiguity 1. | Yes |
| 7 | 13 | Six raw rows. X157 argues with four corrected rows and two more. | Harmless. The reduction is proof work. The raw rows are X157's rows (replay below). | Yes |
| 8 | 14 | Local on an interval. | Harmless, see ambiguity 2. | Yes |
| 9 | 14 | `R₃₀` is assumed, though lflow.py lists only `R₂₀, R₂₁, R₃₁, R₃₂, R₄₂, R₄₃`. | Harmless and needed. X157's rows are reduced by the earlier `Df` solves. Lean's rows are raw and contain `Df₃`. | Yes |
| 10 | 14 | `J.Nonempty` is superfluous. | Harmless. | No |
| 11 | 15(1) | The moment laws only where `x² + y² > 0`. `E > 0` and `d₃ = 0` are conclusions. | Harmless, see ambiguity 3. | Yes |
| 12 | 15(2) | Every disk with the conclusions of 12, not only the one produced by 12. | Harmless. Stronger, and what the source argument proves. | Yes |
| 13 | 16 | [59416ee3] also asserts the global rotation. | Ambiguity 5. | Yes |
| 14 | 14 witness | The mixed control is new. It is not in S6 or X157. | Harmless. I rechecked it (below). | Yes |

### Ambiguities for the user

1. **13, formal or physical data.** Readings: (a) any smooth periodic V data, as written; (b) only the data of an
   actual disk. Recommendation: (a). It is the companion's wording and X157's proof uses only periodicity and
   reality.
2. **14, local or periodic.** Readings: (a) any nonempty open interval, as written; (b) the whole line with a
   period. Recommendation: (a). If the proof lane finds a use of periodicity, (b) still suffices for 16.
3. **15(1), where the moment laws hold.** Readings: (a) only where `x² + y² > 0`, as written and as in
   constant.md; (b) everywhere. Recommendation: (a). The derivation divides by `r`, and the source asserts nothing
   on the interior of `r = 0`.
4. **12, what the branch records.** Readings: (a) the gauge together with the consequences of the strict minimum,
   as written; (b) the gauge only. Recommendation: (a). 13–15 take exactly these clauses as hypotheses.
5. **16, circle or rotation.** Readings: (a) the circular axis only, as written and as companion 16; (b) also the
   rotation of `B` and of each torus from [59416ee3]. Recommendation: (a). The rotation belongs to the later
   continuation statements, which use the set equality returned here.
6. **Pressure.** Readings: (a) every filling of 41, constant pressure included, as written; (b) X157's original
   nonconstant pressure. Recommendation: (a), by X164.
7. **Witness of the signed units.** Readings: (a) accept the witnesses as stated; (b) add O1. Recommendation: (b)
   if a new freeze pass is cheap, else (a). Faithfulness does not depend on it.

## Witnesses

All five are stated. None is proved, which the brief allows ("State the required witnesses … keep mathematical
proofs for Opus"). Each really tests its hypotheses.

* **12.** Both branches of the conclusion occur with the full hypotheses. The free data test `R₂₁` with `j ≠ 0`,
  outside the gauge. It has `K = 1`, so in Lean it cannot separate `Ks²j` from `s²j/K`. The lane's replay checks
  the identity with symbolic `K`. Optional: `k = √2, I = 1, s = 2` gives `R₂₁ = 17/2` and separates them.
* **13.** The vertical control meets every hypothesis with `G = 1/4 > 0`. The moving arc shows that the tilt law,
  `R₂₀` and `R₃₂` alone admit a moving `G = 0` solution, so `R₃₀` is a needed hypothesis. I checked the tilt law,
  `G = 0`, `InV` and `H = ((1+x)y)²/2` by hand. No periodic moving example can exist if 13 is true.
* **14.** The control sits at the equality `H₀₄ = e²/8`, the boundary of `InL`. By hand: the Hessian on the
  circle is the radial projection (`Ψ_RR = 1`, `Ψ_zz = 0`), the leading weighted part of `H` is `(x − y²)²/2`,
  and evenness in `z` gives `d₃ = j = H_xy = 0`.
* **15.** The radial control meets all hypotheses of both parts. There the conclusion is consistent: `Dm = 0`,
  `E = 1/2`, and the first law requires `H₂₂/2 + 3H₀₄ = 0`, true since X157/controls has `H₂₂ = −6`, `H₀₄ = 1`.
  The local wave shows that the lower rows without periodicity do not force constancy. In the source the two laws
  are local consequences of the rows, so they must hold on it. They do: `S = c/4 + Ev` is constant, and
  `𝒯 = (g − C/2)/w` is constant with moving `w` exactly because `g = 9/2` and `C = 2I − P = 9`. This tests the
  constants `g` and `C` on a moving solution.
* **16.** The hypotheses are met in both orientations with both signs and with `F₀ = A₀ = 4`. The conclusion is
  true there (radius 1 and 2).

Gaps, none of them an error: `Covers` and `HasRows` are witnessed only at `ε = 1`, `c = (1, 1)` (O1); every
physical witness has constant `k, τ, s`, which 13–16 force.

## The check

`SW_CORES=0-3 SW_MEM_GB=4 swarm/sw lean-pressure X177 check.sh` at the reviewed commit, tree clean apart from
`swarm/X177/review/`. Output in [review/check.txt](review/check.txt). **PASS, exit 0.**

* Register and hashes: 104 rows, 70 frozen, 243 project files.
* Forbidden constructs: 0 hits.
* Build, tests included: exit 0. 40 declarations use `sorry`, all in `QS/Proofs/`, ten of them the new stubs.
* Axioms: 3234 declarations checked. Only `Classical.choice`, `Quot.sound`, `propext`, and `sorryAx` in
  `QS/Proofs/`.
* Status: the ten X177 proofs are `draft`, each `sorry`.

My output equals the lane's [check.txt](check.txt) except for the first line and the exit line I appended. This
lane has no generated data, so there is no sha256 to compare.

**Blind packet.** `check.sh blind` was denied in my session, so I could not regenerate the packet. By `diff`,
each of its 43 Lean files is its original with lines removed and none added. For the six new definition files
the removed lines are all comments. I did not confirm byte identity with a fresh packet.

## My own checks

**Reruns** (`swarm/sw run X177`, one thread, cores 0–3). [check_witness.py](check_witness.py) and
[compare.py](compare.py) both exit 0. The outputs, in [review/witness_rerun.txt](review/witness_rerun.txt) and
[review/compare_rerun.txt](review/compare_rerun.txt), equal `witness.txt` and `compare.txt` byte for byte. I read
`compare.py` against the Lean definitions line by line: sources, advection, velocity, metric, pairings, the three
solves, the pivot, the trial increment and the row indexing are the same. So the Lean recurrence reproduces every
row of X157's reviewed `disk.py` through degree four in V and L, with symbolic `K`. I did not rerun the six X157
transcripts.

**By hand.**

* `change`, for arbitrary `(h, b)`: adding `f x^m` to the binormal changes the curl by
  `mK(Df + (m+1)bsf)x^{m−1} − m(m−1)bKf x^{m−2}z`. The `h` terms cancel through the tilt law. This is `increment`.
* `recentered`, for `b = 0` and arbitrary `h, a₃, I, P` (in the blind phase).
* `IsStrengthDisk`: contracting `d(B♭)` with `B = F(q∂_l − H_y∂_x + H_x∂_y)` gives `force`. `B♭(B) = F` gives
  `normalized`. The signs of the velocity agree with `B × K = ∇Ψ` and positive area.
* `Covers` at `ε = −1`: the transformed field is an equilibrium with `p/b₀²`. On the doubled controls,
  `c = (2, 1/2)` gives `g = 1`, field, pressure and `H` of the unit control, and `r_h′ = −r_h/2`, so `ρ = r_h`.
* Both tilt laws from `RiccatiOn`, and the constants of the three unit controls (`I = 1/2` from `force` at the
  origin, `P = −1`, `central`).

## Graph and other lanes

Nothing changes the graph. No accepted fact needs a new scope. No frozen file and no file of another lane is
touched. For the orchestrator and the proof lanes:

* The 16 files can be frozen as they are.
* The proofs of 13 and 14 must be at the data level, without closure and (for 14) without a period (fact 1).
* 12, 15(2) and 16 need X164's supplement for constant pressure, not only X157.
* The rotation in [59416ee3] is still unstated after this lane.

## Optional edits

Neither is needed for the verdicts. I did not compile them, since this review makes no Lean edit.

**O1.** In `lean-pressure/QS/Defs/RankOneExamples.lean`, definition `DoubledControl`, replace the last line

```lean
    HasPrimitiveSignature axis (cross north) Ψ' 1 (-1)
```

by

```lean
    HasPrimitiveSignature axis (cross north) Ψ' 1 (-1) ∧
    ∃ d : RankOne.Disk,
      RankOne.Covers W axis B p (rotatePoint 0 north) (cross north) Ψ' 4 4 0 (-1) ⟨2, 1 / 2⟩ d ∧
      d.HasRows
```

In `lean-pressure/QS/Tests/RankOneInterfaces.lean` line 150 the pattern `⟨W, b, _, _, fill, core, sig⟩` becomes
`⟨W, b, _, _, fill, core, sig, _⟩`. Add to the witnesses of `statements/RankOneCircle.md`: "With field unit 2,
length unit 1/2 and sign −1 it is covered by the disk of the corresponding unit control." The clause is true by
the hand check above.

**O2.** In `RankOneDisk_witness` use `d.c.I = 1`, `d.k l = Real.sqrt 2`, `d.s l = 2`, `d.row 2 1 l = 17 / 2`,
with the matching change in the test at lines 107–113 and in the English witness.
