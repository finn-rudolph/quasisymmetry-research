# Proof review of X109: the place lemma (R20, K2a)

Proof referee, 10 Dec 2026, about 16:05 to 16:30. Worktree `~/Code/mhd_wt/X109`, branch X109, commit `96a7560`, clean
before the review (only `swarm/X109/review/` added). Cores 4-7, `SW_MEM_GB=5`.

## 1. The check

`SW_MEM_GB=5 swarm/sw lean X109 lean/check.sh`: **PASS**, exit 0. Log: `review/check_log.txt`.

- Register and hashes: 190 rows, 189 frozen, all hashes match. The lane touched no file in `QS/Defs/`,
  `QS/Statements/`, `QS/Data/`, no register row and no English text (diff against the merge base `65349c5`: 25 new
  files in `QS/Lib/`, the 14 proof files, `swarm/X109/`).
- Forbidden constructs: 0 hits.
- Build: exit 0. The 49 declarations with `sorry` are all whole proofs of other lanes' statements. None is in a file of
  this lane.
- Axioms: 5035 declarations checked, only `propext`, `Quot.sound`, `Classical.choice` (and `sorryAx` in other lanes'
  open proofs).

## 2. Status table (the fourteen statements of the brief)

| Statement | Status |
|---|---|
| `QS.PlaceInduced`, `QS.PlaceShift`, `QS.PlaceGraded`, `QS.PlaceRamified`, `QS.PlaceStatic`, `QS.PlaceLeading`, `QS.PlaceCurve`, `QS.PlaceRegular`, `QS.PlaceTaylor`, `QS.PlaceTwisted` | proved |
| `QS.PlaceLemma_witness`, `QS.PlaceLemma_witness_regular`, `QS.PlaceLemma_witness_transversal`, `QS.PlaceCurve_witness` | proved |

The proofs depend on no `sorry` lemma. `PlaceRamified.proof` uses `PlaceShift.proof`, which is proved without the
other place statements, so the dependency is not circular.

## 3. `sorry` lemmas, GAPs, proposed changes

- New `sorry` lemmas: none.
- GAPs: one, in the source's proof of clause E (§4). It does not change a statement.
- Proposed changes to frozen statements: none. NOTES' "URGENT" at 15:12 was about M152's proof, not about a frozen
  statement.

## 4. Question 1: clause E

**Is the gap in M152 §1 real? Yes. A step is missing, but the statement is true.** The proof works in the completion
and writes $\hat{\mathcal O}'=\hat{\mathcal O}[\beta][w]$ with $w^e=z\varepsilon$, $\varepsilon$ a unit of
$\hat{\mathcal O}'$. It then gets $\nu'(Dw/w)\ge ek$ "by the displayed formula"
$Dw/w=\frac1e(Dz/z+D\varepsilon/\varepsilon)$. That needs $\nu'(D\varepsilon)\ge ek$. For an arbitrary unit of
$\hat{\mathcal O}'$, that bound is the claim being proved. So the argument is circular unless $\varepsilon$ lies in
the unramified part $\hat{\mathcal O}[\beta]$, where the bound follows from $\nu'(D\beta)\ge ek$. The text never makes
that choice.

The gap can be closed in either of two standard ways:
- X109's NOTES (15:12): choose $w$ by Hensel so that $w^e=zb$ with $b\in\hat{\mathcal O}[\beta]^\times$. This works
  because $e$ is a unit in the residue field. I checked it and it is correct.
- Differentiate the Eisenstein equation of $w$ over $\hat{\mathcal O}[\beta]$. The coefficient of $Dw$ has valuation
  exactly $e-1$.

M152's referee accepted E ("The completion argument is right", `swarm/M152/REVIEW.md` l. 200) without seeing the
missing step.

**Does the Lean proof close it? Yes.** Checked clause by clause, `QS.PlaceRamified` states clause E:

| Clause E (M152 §1) | `QS.PlaceRamified` |
|---|---|
| ν a place of F = ℂ(S); ν′ a place of a finite extension F′, normalized, over ν with index e ≥ 1, ν′ = eν on F | `IsPlace ν` on `FunctionField I`, `IsPlace ν'`, `Module.Finite`, `LiesOver ν' ν e` (e > 0, ν′ = e·ν on F) |
| D on F and its unique extension to F′ | any δ₀ on F and any δ on F′ that induce D. The proof shows δ restricts to δ₀ (`IsInduced.restrict_functionField`) |
| shift ≥ k at ν ⇒ shift ≥ ek at ν′ | first conjunct, for every s |
| exact shift k ⇒ exact shift ek | second conjunct |
| transversal of order k+1 ⇒ transversal of order ek+1 | third conjunct (`IsTransversal ν δ₀ s` is order s+1) |
| D-regular stays D-regular | last conjunct |
| (the rows in I(S)) | dropped: stronger, harmless (A1) |

Not stated: the two formulas (see below). So the kernel-checked proof covers every conclusion of E that the source
asserts as a property of places.

**Is result.md's natural-language argument sound and complete? Sound. It is complete once a few one-line steps are
added.** I re-derived it. The full argument:

0. Facts used:
   - (a) D has some shift at ν′. This is M152 §0's "every derivation has some shift", proved here in Lean
     (`PlaceShift`, via the essential finite type of the valuation ring, `exists_hasShift_of_essFiniteType`, for any
     derivation).
   - (b) Lemma 0 (a)-(c) at ν′.
   - (c) κ′/κ is algebraic. Take f ∈ O_ν′ and a polynomial relation for f over F. Divide it by the coefficient of
     least ν and reduce: this gives a nonzero polynomial over κ that kills f̄.
   - (d) In characteristic 0, a derivation of κ′ that vanishes on κ vanishes on κ′.

   Together these give the **key step**: suppose D has shift ≥ t at ν′, and ν′(Dg) > t for every unit g of O_ν.
   Then the residue derivation at (ν′, t) kills κ, so it is 0.
1. **Shift ≥ es.** If D = 0 there is nothing to prove. Otherwise (a) gives an exact shift t at ν′. Suppose t < es.
   Every downstairs unit g has ν′(Dg) = eν(Dg) ≥ es > t, so the key step gives ∂̄′ = 0. Since t is exact, φ′ ≠ 0
   (otherwise Lemma 0 (b) gives shift ≥ t+1). So ν′ is transversal of order t+1 (Lemma 0 (c)). A downstairs
   uniformizer z has ν′(z) = e, so ν′(Dz) = e+t < e(1+s) ≤ eν(Dz) = ν′(Dz), a contradiction.
2. **Exact.** An f ∈ F with ν(Df) = ν(f)+s has ν′(Df) = ν′(f)+es.
3. **Transversal.** Transversal of order s+1 gives exact shift s (take f = z), hence exact shift es at ν′. Downstairs
   units have ν(Dg) ≥ s+1, so ν′(Dg) ≥ es+e > es. The key step gives ∂̄′ = 0, exactness gives φ′ ≠ 0, so ν′ is
   transversal of order es+1.
4. **Regular.** Lemma 0 (d) at both places, and step 1 with s = 0.

result.md says step 1 and step 2 in prose. It leaves implicit:
- the case D = 0;
- where the upstairs shift comes from: (a), which rests on M152 §0's sketch, now proved in Lean;
- steps 3 and 4 ("gives all four conclusions").

The argument uses no completion, no structure theorem for tame extensions and no Hensel lemma. It is shorter than
M152's proof, and as a replacement for it I accept it.

**What of M152 §1 is not covered.**
- The formula φ′ = φ ε̄^{−k}/e. It is true for a transversal place: M152's referee checked it, and with the shift now
  proved, §1's derivation of it is valid. The term ε^{−k}z^{−k}Dε/ε has positive ν′ because ∂̄′ = 0 upstairs. It is
  three lines from `PlaceRamified` and Lemma 0 (b).
- The identity Dw/w = (Dz/z + Dε/ε)/e. This is a trivial logarithmic derivative; only its use as a bound was the gap.
- The remarks "for k = 0 the order does not change" (immediate) and "for type (ii) the chart is already on the
  curve".
- The paragraph "In use" (the Hensel normalization of a uniformizer on a curve). That is a hand step of each leaf, not
  part of E.

No graph fact uses φ′ or the Dw/w formula (searched `knowledge/graph/`, M155, M158, M176). The curve certificates
use E only as "pass to a finite extension and take a uniformizer there". `PlaceCurve` covers that directly, because
it holds for every finite F′, every place and every uniformizer. **Nothing the consumers need is left out.**

## 5. Question 2: are the Lean statements the graph statement b3997828?

Checked clause by clause against `knowledge/graph/b3997828.md`, `swarm/M152/lemma.md` §§0-6 and
`swarm/M155/lemma_addendum.md`. I read the ten frozen statements and `QS/Defs/Places.lean` and agree with M174's
FAITHFUL verdicts for what they state. Graph consumers of b3997828:
- `depends_on`: 4900edb6 (clause L, Lemma T), b400eeac (Theorem B_N), c398917b ((R5) for algebraic orbits: M152's
  `curve_ii_full`, M155's twelve certificates).
- Referenced: the checkers 225e0b22 and e1fcfded.
- Users through M152 §8's table, which is CLAIM and not part of the statement: 0d12eb98, 1acb4528, a5f03b8f, 0e11e0c0,
  58f63063, 5d4db2d5, 866bc8b6.

| Graph content | Lean | Difference | Do consumers need what is missing? |
|---|---|---|---|
| Setting: S on X88's chart **with the eight rows**; F′ finite over ℂ(S); D extends uniquely | `PlaceInduced`; every statement takes any D-stable prime | without the rows: stronger (A1) | No. Every consumer has the rows (or the four rows `J k`), so the stronger form applies. |
| Lemma 0: every derivation has a shift; at the exact shift the graded derivation is not zero; (a)-(e) | `PlaceShift`, `PlaceGraded` | "every derivation" stated for D only (A3); D ≠ 0 added for the exact shift (needed); the graded-ring form of (b), the remark in (c) and "both kinds combine only on surfaces" not stated | No. 4900edb6 and b400eeac use Lemma 0 (a), (b), (d), the shift of D and transversal/tangent, all stated. X109's `exists_hasShift_of_essFiniteType` proves the shift for any derivation anyway. |
| E | `PlaceRamified` | the formulas φ′ and Dw/w not stated (§4) | No (§4). |
| S | `PlaceStatic` | η as representatives in F′ (equivalent); the sentence on Laurent variables not stated (S applied to the family with y_i⁻¹ added) | No. |
| G | `PlaceLeading` | "G ∈ I(S)" read as G(y) = 0: more general | No. |
| C: F̂′ = ℂ((p)), D = V d/dp, ν(V) = k+1, injective differential embedding; **the full recursion of Laurent coefficients, Lemma C1** | `PlaceCurve`: first sentence only | coefficient recursion, "unit ideal excludes the place" and Lemma C1 not in the place statements | c398917b's certificates need them. In Lean they are checker soundness, `CertCurveCoeffSound` (kind 10; frozen, light, not proved). Not a gap in the place statements. |
| R (i)-(iii) | `PlaceRegular` | (iv) (a certificate rule, "the definition") and the end of (iii) ("1 ∈ (…) excludes the place", a two-line corollary) not stated | No direct consumer. The D-regular leaves use R through the congruence charts, in Lean `CertRegularCoeffSound`. |
| F on the completion Ô, and the identification with X78's map | `PlaceTaylor` on O_ν | weaker (A2) | No for (N). The users of F (0d12eb98 5(a), 5(b) below the square-root wall, C8) are off (N)'s route (b3997828 note; 0d12eb98 note; M176 REVIEW verdicts 8-9). An off-route user would extend D to Ô by continuity (`PlaceRegular` (i)), with the same binomial proof. |
| T: the graph's text is the clearing ("every row a Laurent polynomial in t, c, d with no c⁻¹, d⁻¹ after clearing") | `PlaceTwisted`: part (i) only, as identities in the chart ring | (ii) (rows at the true jets vanish, which uses the rows) and (iii) (the clearing) not in the place statements. So the Lean has the identity behind the graph's T, not the graph's T | c398917b's M155 certificates need (ii) and (iii). In Lean they are `CertTwistClearSound` (kind 10; frozen, light, not proved). |
| **P**: first exponent outside a semigroup | **nothing** | not stated anywhere in Lean (`PlaceLemma.md` "Not stated"; `CertPlaceSound.md`: kind 12 out of scope) | **Yes.** c398917b's M155 first-exponent certificates (alternative 1 at h_F ≠ 0, alternative 3) use P. On (N)'s route they enter through `CurveNoPoleI` and `CurveNoPoleIII`. By M174's decision (result §7, reading 5), P's content has to come from those proofs, and today Lean has nothing to cite for it. |

**Verdict.** The ten Lean statements are b3997828's Lemma 0 and clauses E, S, G, R (i)-(iii), F (on O_ν), the first
sentence of C and part (i) of T. Up to the differences the register lists, they are the graph statement, and those
differences are harmless:
- without the rows;
- F on the valuation ring;
- R (i)-(iii);
- T (i).

**They are not the whole graph statement.** Missing:
- **Clause P**, which has no Lean form at all.
- The certificate-facing halves of C (the recursion, Lemma C1) and of T ((ii), (iii); the graph's own one-line T is
  (iii)). These are stated elsewhere in Lean as checker soundness, not as place statements, and they are not proved.

4900edb6 and b400eeac need nothing the Lean omits. c398917b needs all three, and needs P on (N)'s route.

## 6. Minor

- result.md's remark is right: `PlaceRegular`'s hypothesis ν(τ) ≤ ν(Dτ) is redundant, because regularity gives
  shift ≥ 0.
- The M174 ambiguity A3 ("some shift" for D only) is moot in practice: the Lib lemma holds for any derivation over a
  base over which the valuation ring is essentially of finite type.

## Evidence line

Lean: QS.PlaceInduced, QS.PlaceShift, QS.PlaceGraded, QS.PlaceRamified, QS.PlaceStatic, QS.PlaceLeading,
QS.PlaceCurve, QS.PlaceRegular, QS.PlaceTaylor, QS.PlaceTwisted, QS.PlaceLemma_witness,
QS.PlaceLemma_witness_regular, QS.PlaceLemma_witness_transversal, QS.PlaceCurve_witness, commit 96a7560, check passed
