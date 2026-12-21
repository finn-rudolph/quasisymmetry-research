2026-12-21 16:36:15 EST

# X336 · careful statement review of `QS.PressureP5Rigidity_witness`

**Reviewed revision.** `870e69c25feaffc89d801da963924df135f607bb`, branch X336.

**Procedure.** `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, using the paths in `lean-pressure/README.md`.
- The blind reconstruction is [review/back_translation.md](review/back_translation.md). It was written before any
  source was read and is left unchanged.
- I checked that its packet is the head's ten files with comments removed: all ten agree.

**Sources compared.**
- The English witness: [29′, Witnesses](../../lean-pressure/statements/PressureP5Rigidity.md#witnesses).
- The lane's [result.md](result.md) and [BRIEF.md](BRIEF.md).
- The cited controls: [X87 helix](../X87/helix.txt), [X164 §1](../X164/controls.md#the-two-tests-on-one-conic)
  and [29's witnesses](../../lean-pressure/statements/PressureP6Rigidity.md#witnesses).
- The definitions' sources: [19's reconstruction](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations),
  [D1/D2](../../lean-pressure/statements/ThirdSpeedExclusion.md#conics-and-lower-waves-d1-and-d2),
  [19π](../../lean-pressure/statements/ConicFifthSlots.md), [23F](../../lean-pressure/statements/FullSpeedTest.md),
  the 29′ source in [X313](../X313/statements/DefiniteReduction.md) and the 29′ witness note in
  [X325's review](../X325/REVIEW.md).

## Verdicts

| File | Declaration | Verdict |
|---|---|---|
| `QS/Statements/PressureP5Rigidity_witness.lean` (sha256 `9ca64434dcac7a78d16c9d8e15550dc74fb9a9ce1dff374f03f6ea0dcea8b784`) | `QS.PressureP5Rigidity_witness` | **FAITHFUL** (no edits) |
| `QS/Defs/{TransportPairs, PressureProfiles, DiskPolynomial, PressureSources, PressureShape, PressureRows, PressureArc, PressureConic, PressureFifthSlots}.lean` | every definition the witness uses | **FAITHFUL**, unchanged |

**About the definitions.** All nine files are frozen. Their sha256 equal the register's, and X336 did not touch them.

My blind reading of every notion the witness reaches agrees with its source:
- the profiles, jets, B₀₃ = 0 and the selection rule (29);
- the shape recursion, the pivot and the rows of P4, P5 and P6 (19);
- the conic and lower wave (D1, D2);
- the expansion K¹⁰F = p(K) − b·q(K), the test numbers H, L, B and Π (19π, 29′).

I did not re-referee the order-five reconstruction coefficient by coefficient. X175, X178 and X325 reviewed it.

**Recommendation.** Freeze `QS/Statements/PressureP5Rigidity_witness.lean` at the sha256 above. Its proof is complete;
see the mechanical section.

## What the statement says, against what it should say

29′ (`QS.PressureP5Rigidity`, frozen) states: for all d and J, if J is nonempty and preconnected, d.RegularOn J,
d.CompatibleOn J, and P5 ∧ Π hold, then ConstantOn J.

The brief asks the witness to show two things:
1. all hypotheses can hold together;
2. Π cannot be dropped.

**W₁, the hypotheses hold together.** The witness gives d with:
- RegularOn ℝ, CompatibleOn ℝ and P6 ℝ;
- (P5 ℝ ∧ Π ℝ), in 29′'s exact hypothesis form;
- ParticularThrough ℝ 4;
- g = n = 1, I₂ = 2, pp = 1, j₂j₄ ≠ 0;
- k ≡ τ ≡ 1, σ ≡ 0.

With J = ℝ (nonempty, preconnected), this is every hypothesis of 29′. It matches X87: κ = τ = ν = 1, σ = 0, I₂ = 2,
pp = 1, j₂ = 1/4, j₄ = −4235/32, no transported modes, and no B₀₃ term.

**W₂, Π cannot be dropped.** The witness gives d with:
- RegularOn ℝ, CompatibleOn ℝ and P5 ℝ;
- ¬Π ℝ, MovesOn ℝ and ¬ConstantOn ℝ;
- n > 0, gn = ½, pp = 0, pp2 ≠ 0;
- quadratic squared amplitude > 0 everywhere, and both quartic squared amplitudes ≡ 1;
- a type 1 conic on ℝ with its allowed lower wave, and a fifth-row representation on ℝ for the same ω.

So it has every hypothesis of 29′ except Π, and the conclusion fails. Every clause is in the English bullet, in the
same terms.

## Differences between the blind reading, the English and result.md

| # | Point | Blind reading | English | result.md | Classification | Flagged by the lane? |
|---|---|---|---|---|---|---|
| 1 | Π in W₁ | Vacuous: k ≡ 1 is the A = 1 endpoint of the type 1 conic family, which `1 < A` excludes, so no subinterval is tested | "constant curvature precludes a tested subinterval" | same remark; the proof uses `P6.pi` (P6 ⇒ Π in general) | harmless. It also cannot be improved: by 29′ any datum meeting its hypotheses has constant k, so Π is vacuous on every such datum. Π is not vacuous as a predicate, since W₂ refutes it. X325 read the page the same way. | yes |
| 2 | P5 in W₁ | Redundant beside P6 (P6 := P5 ∧ …) | "P6, hence P5 and Π" | "The witness states both explicitly" | harmless. Writing `(P5 ∧ Pi)` in 29′'s exact form lets the interface test apply 29′ directly. | yes |
| 3 | "particular" | `ParticularThrough ℝ 4`: all six slots j ≤ 4 vanish, so ψ is the particular source | "the particular X87 helix" | read as absence of all six pairs through degree four | harmless (X87 has no transported modes) | yes |
| 4 | Gauge and g > 0 in W₁ | Inside `CompatibleOn` (b₀,₃ = 0, g > 0), through branch (i) | "stated smoothness, profile and transport conditions, including the selection rule"; 29: "in the gauge B₀₃ = 0" | same | harmless | yes |
| 5 | Extra properties of W₂'s datum | It does not satisfy ParticularThrough 4, and nothing is said about P6 | P5 only | P5 only | harmless: 29′ has neither hypothesis, so W₂ is exactly 29′ minus Π | n/a |
| 6 | ¬Π, MovesOn, ¬ConstantOn in W₂ | ¬Π stated directly; the other two follow from the conic | "fails Π by 23F"; "curvature varies, so the constancy conclusion fails" | "This proves ¬Π directly without using 29′"; "The two consequences are stated explicitly" | harmless. Proving ¬Π without 29′ matters, because 29′'s proof is still a stub (see below). | yes |
| 7 | Conic parameters in W₂ | `∃ A ω l₀ U V`, not tied by syntax to the ¬Π instance, but forced to coincide with it (§3 of the blind file) | "on the whole line it is a type 1 conic with its allowed lower wave" | concrete values: A(t), ω = n = t, l₀ = 0, U = 0, V = V(t) | harmless. The statement is the English's existential, weaker than result.md's values. X164's pair V(Kσ, K−A) is Lean's wave with U = 0, since η = −b and b = Kσ. | yes |
| 8 | Representation in W₂ | `Nonempty (FifthSlots d ℝ ω)` with the conic's ω; it follows from ¬Π up to continuation | "admits a fifth-row representation there by 19π" | "the universal test has an instance" | harmless | yes |
| 9 | Speed and modes forced in W₂ | `CompatibleOn` forces j₂ = j₄ = 0 and h = 2, so (1,1), (3,1), (3,3) vanish | "selection rule"; X164: "zero shear … no first or cubic transport" | same | harmless (implied, not stated) | n/a |
| 10 | Which test fails in W₂ | a = 2 is impossible on any subinterval, so ¬Π means H ≠ 0 or L ≠ 0 on the global conic | "fails Π by 23F" (the type 1 test) | `FullSpeedTest.proof` rules out H = L = 0 | harmless, consistent | n/a |
| 11 | pp2 | `pp2 ≠ 0` | pp2 ≠ 0 | the proof's `Parameters` has pp2 < 0 (X164's table is negative) | harmless: the statement keeps the English's weaker form | n/a |
| 12 | Pivot column (blind point 3) | P4–P6 never require C_{m,1} = 0 | 19: "the pivot equation is c₁ = 0", solved by the free term f = (m+1)c₁/(m(m−1)nk); the P-levels list only the other columns | — | harmless, by design of the frozen 19 | n/a |
| 13 | Normalisations (blind points 4, 5 and 7) | 1 + u + Σ B_ij uⁱvʲ; K¹⁰F = p(K) + η q(K) with η = −kk′/ω; H = [K⁸]p_{Q₅}; +4Aω[K¹⁰]q_{C₅₃} in L; conic as in D1 | 29, 19π and D1 identical. In 19π C₅₃[0,1] = −[K¹⁰]q, so −4Aω C₅₃[0,1] = +4Aω[K¹⁰]q. 19π also states uniqueness, which I derived blind. | — | harmless (frozen definitions) | n/a |
| 14 | Edit of the English | — | The lane rewrote the "Witnesses" section of `statements/PressureP5Rigidity.md`. The diff touches only that section, so the Theorem section that X325 reviewed is unchanged. The claims are the same as before, with amplitudes, signs, the conic, the representation and the selection rule made explicit. | "I expanded the reference to 29's two controls …" | harmless; allowed by the brief ("sharpen it and say so") | yes |
| 15 | Docstring | — | — | — | harmless: it gives the source and a plain reading, with no graph id, like 29's witness | n/a |

**Junk values.** None are open. My blind audit (§4 of the blind file) and result.md ("Checks" preamble) agree:
- every `deriv` is taken at interior points of an open set where the functions are smooth;
- every division has k > 0, n ≠ 0, ω ≠ 0, m ≥ 2;
- the natural subtractions never saturate;
- √(A² − 1) has A > 1.

**Ambiguities for the user.** None changes the claim.
- "Particular" (row 3): the only reading consistent with X87 is all six pairs zero. The lane chose it.
- "Fails Π" (row 6): the statement takes ¬Π on ℝ. That is the negation 29′ needs for J = ℝ. The proof refutes it
  on S = ℝ itself.

## Mechanical check

**Worktree.** At the head, the worktree is clean for `QS/`, `STATEMENTS.md` and the lake files. The only untracked
item is `swarm/X336/review/`.

**`SW_MEM_GB=4 swarm/sw lean-pressure X336 check.sh` (exit 3, UNFINISHED).**
- Step 1, register and hashes: 453 rows, 205 frozen, 4,875 project files. An unfinished run never prints step 1's
  failures, so I checked separately with `sha256sum -c`: all 205 frozen rows match, and every file in `QS/Defs`,
  `QS/Statements` and `QS/Data` has a row.
- Step 2, forbidden constructs: 0 hits.
- Step 3, build: stopped by the 900 s timeout.
  - 1,124 modules had no local `.olean`.
  - Four `QS/Data` modules were killed at the 4 GB cap (exit 137): `PressureInputRow3DataX`, `ClockDiskInputShape`,
    `FifthShapeHalf` and `FifthShapeFull`.
  - There were no other errors in what was built.
- Step 4, axioms: not reached.

A full local check cannot finish under a 4 GB share: the package README records 673 GiB for 25's `FiveCompare`,
`ClockQuadraticExampleChecks` takes about 16 GB, and the two `FifthShape*` modules need more than 4 GB. The README
assigns the full audit to ORCH.

**Witness proof.**
- `QS.PressureP5Rigidity_witness.proof` exists, without `sorry`.
- [Cluster job 33964391](../../rounds/R25/cluster_out/X336_witness/witness_33964391.txt) (on `swarm`, `f5058ab`) ran
  at `0936ddd`, with the archive's commit id checked by [the driver](cluster/build.sh).
- It printed "Build completed successfully (7283 jobs)" and `'QS.PressureP5Rigidity_witness.proof' depends on axioms:
  [propext, Classical.choice, Quot.sound]`.
- Between `0936ddd` and `870e69c` only `QS/Tests/PressureP5Interfaces.lean` changed under `lean-pressure/`, so the
  result holds at the reviewed head.
- The proof uses `QuarticExample.helical`, `P6.pi`, 19π (`ConicFifthSlots.proof`) and 23F (`FullSpeedTest.proof`)
  on the X164 datum `ClockQuadraticExample.exampleData t`. It does not use 29′.

**The witnesses test the hypotheses.** I re-elaborated `QS/Tests/PressureP5Interfaces.lean` myself:
`swarm/sw lean-pressure X336 lake lean QS/Tests/PressureP5Interfaces.lean`, exit 0, no messages. It shows two things:
- 29′ applies to W₁'s datum on J = ℝ, i.e. W₁ supplies exactly 29′'s hypotheses;
- W₂ refutes 29′ with only Π deleted.

**Data.** The lane added no generated data and changed no file in `QS/Data` or `gen/` (`258c293..870e69c`), so
there is no generator to rerun.

**Retirement constraint.** I checked it independently, by a read-only import walk rather than the lane's script:
- The statement's closure is the ten packet files.
- The proof's closure is 149 modules, identical to the lane's [imports.txt](imports.txt).
- It meets 0 of the 101, which I recomputed at `258c293` with `static.py`'s exact rule (closure of
  `QS.Proofs.PressureRigidity` minus its closure after the eleven cut edges, which gives 101 modules).
- It meets none of the 16 statement, proof and witness roots of 23, 25, 26 and 29.
- The four reachable `QuarticRigidity*` names (`Lib.QuarticRigidityProject`, `Lib.QuarticRigidityTables`,
  `Proofs.QuarticRigidityLower`, `Proofs.QuarticRigidityPhases`) survive the deletion.

## For the graph and other lanes

- **M332 overlap.** The witness proof's closure contains modules that M332 changed and that are not yet on `swarm`:
  `QS.Proofs.FullSpeedTest`, `FifthChart`, `FifthAffine`, `FifthArithmetic`, `FifthRecode`, `QS.Lib.ConicFifth`,
  `ConicSlots`, `PressureInputShape`, and `QS.Data.FifthInputs1/2`.
  - Trial merges (`git merge-tree`) of X336 with M332, and of X336 with `swarm`, are clean except
    `rounds/R25/JOBS.md`, which is bookkeeping.
  - The cluster PASS at `0936ddd` does not cover the combined revision. ORCH's combined check must rebuild
    `QS.Proofs.PressureP5Rigidity_witness`, on the cluster: it needs `ClockQuadraticExampleChecks` (~16 GB) and the
    `FifthShape*` modules (> 4 GB).
- **29′'s own proof.** `QS.PressureP5Rigidity.proof` is still `:= sorry` on X336 and on `swarm`. X337 (running)
  proves it from the companions. The brief's "frozen and proved" therefore holds only after X337. The witness does
  not depend on it.
- **Witnesses 20–22.** They still reach 17–19 of the 101 (result.md, "Remaining witnesses"), which is outside this
  review. The 101 cannot be deleted until they are freed.
