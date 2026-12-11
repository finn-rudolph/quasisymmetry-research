# X118 · light statement re-review

Referee for lane X118, which continued X106 (R20 D1, the stored certificates). I read
`rules/lean/STATEMENT_REFEREE_LIGHT.md`, the brief, `result.md`, `NOTES.md`, `statement_changes.tsv`,
`data_changes.tsv`, `kernel_status.tsv`, `controls.lean` and X106's `REVIEW.md`. I then read the diff `c617ed7..f7b5bf5`
of the nine generators, the two new `QS/Defs` modules, `QS/Lib/CertWeightedReplay.lean` and every changed or new
statement. Worktree at f7b5bf5. The families that X106's review found FAITHFUL and X118 left alone are not reviewed
again. These are the 232 propositions whose change is docstring-only, except the ones listed below whose imported data
changed.

**Method.** Each changed statement was read beside its source: `G_cert.py` steps 1–5, `census8.txt`, `lifts.py` /
`state_ranks9.py` (`corrected`), M165 `verify.txt`, the M152 chart JSONs and the frozen checkers they call
(`Branch.check`, `checkSum`, `checkBlocks`/`checkBand`, `coprimeCheck`, `TStar.rowTable`). Two probes are in `review/`:

- `checks.py` (`checks.txt`): 99 PASS, 0 FAIL. It decodes the Lean data itself and does not use `lean/gen/`:
  - it audits the statement diffs against the inventory;
  - it compares old and new weighted data band by band;
  - it recomputes the Prop 3 targets with sympy and the M164 objects with flint from `census8.txt`, as `G_cert.py`
    does;
  - it scans every `checkSum` module for identities that hold for any data.
- `probe.lean` (`probe.txt`): four kernel negative controls, exit 0, 2.5 GB, 4 s. A sanity file checked that the probe
  really evaluates: the positive form of the first control fails.

## Verdicts

| statement(s) | change | verdict |
|---|---|---|
| `NZeroC1Row{0,3,6}Accept` (E1) | `den·(TStar.rowTable g).scale = 1 ∧ checkTableAtOne x91Alph bias 1 (TStar.rowTable g) 7 row` | **FAITHFUL** |
| `NZeroVertex{123,135}Accept` (E2) | 13 `checkSum` conjuncts, the 7 vacuous ones removed | **FAITHFUL** (see note 1) |
| `M152StaticM148Prop3Side{1,2}W{1,2,3}ReductionAccept` (decision 3) | `Branch.check cert = true ∧ Branch.atOne 1 rootTarget = target` | **FAITHFUL** |
| `M164ConicRowsAccept` (E3) | text unchanged; the data now put each census row in `(w, z−Z, u−rv)` | **FAITHFUL** |
| `M164LineDivisionAccept` (E4) | text unchanged; the data import the step-3 norms and expose `q30`, `q41` | **FAITHFUL** |
| `M164RowDivisionAccept` | text unchanged; A30 moved to the second slot (same identity) | **FAITHFUL** |
| `M164A30RemainderAccept` (E5, new) | identity plus `remainder ≠ []`, `inScope 4`, v-degree < 2, u- and z-degree 0 | **FAITHFUL** |
| `M164Q30AtFiveAccept`, `M164Q41AtFiveAccept` (E5, new) | `lineAtFive q d content operand` | **FAITHFUL** |
| `M164LineGCDAccept` (E5, E6) | gcd check ∧ G1 = G2 = [1] ∧ the three propositions above | **FAITHFUL** |
| `M164EliminantGCDAccept` (E6) | gcd check ∧ G1 = G2 = [1] | **FAITHFUL** |
| `NZeroC2Corrections{123,135}Accept` (E7, new) | five `checkSum`s: c·h·P(9+r) = Σ z_j·lift_{r,j}\|_{g=0}·P_j | **FAITHFUL** |
| the 8 `M152Static…Weights` and `…{Prop2,M14664Scaling}ReductionAccept` | text unchanged; 27 data modules regenerated | **FAITHFUL**; the export fix changed only the top bands (below) |
| docstrings of all 250 (E8) | graph id of the consumer | **FAITHFUL** (ids checked against `knowledge/graph/`) |
| `QS.Defs.CertTableAtOne`, `QS.Defs.CertLineSpecialize` | new definitions | **FAITHFUL** |
| `QS.Lib.CertWeightedReplay` | two proved lemmas used by two proofs | proof helper, no statement content |

### Per item

**E1.** In the frozen alphabet, variable 7 is letter 10, `C k.dl` (`TStar.symbols`, `Constants.dl` first).
`checkTableAtOne` removes digit 7 from each decoded code before summing, and the bias touches only digits 0–2. So it
states exactly "the frozen seed numerator at dl = 1 equals `row`". With `den·scale = 1` this gives
`row/den = (rowTable g).eval` at dl = 1, which is the consumer's `universalSeed g`. It is the referee's E1, with the
generator assertion `den·scale = 1` moved into the statement, which is better. My probe: index 8 (hF) instead of 7 fails,
and row 3's denominator against seed 0's scale fails. `noncomputable` on the def does not matter for `decide +kernel`.

**E2.** The seven claims (the s0 layer, the A1/A2/A4/A7 layers, and r0 and rU at order 6 on k = 0) are now Python
asserts in `stored_vertex.py`. The docstring states 13 relations among the layers the generator extracts, as decided.
`write_sums.reject_vacuous` refuses an identity with fewer than two products whose factors are both nonempty, or whose
signed products cancel. My stronger scan finds no vacuous identity in any `checkSum` module of the lane.

**Decision 3 (M148 Prop 3).** All six charts have a homogeneous lift, so the fallback (a soundness lemma for "target
installed after normalization") is never needed.
- `cert := ⟨26, roots, nonzero, some rootTarget, pivot → keep → normalize → identity⟩` is checked by the frozen
  `Branch.check`. So its soundness applies with the target at the root, and the roots are the numerators of the
  weighted top forms, as before.
- Independently, with sympy:
  - `rootTarget` is weighted-homogeneous for the JSON's normalize weights (degrees 15, 22, 30);
  - `rootTarget` at a = 1 equals `target`;
  - `target` equals the printed JSON target exactly (λ = 1);
  - a is coordinate 1 in the JSON ring, and `atOne 1` and `.normalize 1` agree.
- Every other definition in the six data modules is unchanged.
- My probe: `atOne 3` (v) does not give the target. The lane's control: the printed target at the root fails
  `Branch.check`.

**E3.** For each of the eight sums, the decoded products are (c·P_k, −q·w, −cz·(z−Z), −cu·(u−rv)), where P_k is a
positive multiple of the `census8.txt` row k (sha pinned). The identity re-holds in flint, so W31 and H44 are no longer
vacuous. This is the source's step-1 claim, "the conic lies on every row", in ideal form.

**E4.** Each first factor is `QS.Cert.Data.M164Norms.p1` or `p7`, imported and not copied. These are the subjects of
`M164NormsAccept`'s N30 and N41 identities, and positive multiples of N(A30,B30) and N(A41,B41) as recomputed. The
other products are (−w)·q and cofactor·(u−rv). `q30` and `q41` are positive multiples of n30/w and n41/w.

**E5.**
- `M164A30Remainder` imports `M164RowDivision.p5`, which is a positive multiple of A30, the z-coefficient of W30's
  pseudo-remainder by H30.
- `remainder` is a positive multiple of rem(A30(rv,v), w). Being nonzero and canonical (`inScope` requires nonzero
  coefficients), in v and r only, of v-degree < 2, and w monic of degree 2 in v, it gives w ∤ A30(rv, v), the source's
  claim.
- `lineAtFive` requires that every term of q involve only v and r, with v-degree ≤ d, and that the last coefficient at
  r = 5 be nonzero. It also requires that the dense list equal `content`·operand, with content > 0. So q30(5,·) and
  q41(5,·) are positive rational multiples (via the cleared numerators) of the gcd operands P1, P2, and they keep their
  generic v-degrees 6 and 8. The source checks the degree for q30 only; Lean checks both.
- My probe: degree 7 for q41 fails.

**E6.** `G1 = [1] ∧ G2 = [1]` appears in both gcd statements, proved by `rfl`.

**E7.** Products (P(9+r), [(c, 256⁴)]) and (P_j, shiftP (−z_j) 0 (atGZero lift_{r,j})) for the state rows j of the
lift, with c, z_j > 0.
- The C3 ring is (a,u,v,e,h) and the C2 ring is (a,u,v,e,g) (`stored_c3.R/RG`). So 256⁴ is h on the C3 side, and
  `atGZero` (code < 256⁴) is exactly g = 0 on the lift side, with digits 0–3 shared.
- The lift factors are the very a-factors of `NZeroC2Lifts.sum_r`. I matched the rows one by one: p0, p2, …, p16;
  p19–p25 on rows 0–4, 6, 7; p27–p35; p37–p44; p46–p53.
- P0–P13 are the imported `QS.Cert.Data.C3.full{pos}P*`, ordered as `state_ranks9.py`'s `allrows` (rows 0–8, then
  `corrected(r)` in `lifts9.json` order).
- This is `corrected` (s = Σ lift|_{g=0}·state, corrected = s/h) after the primitive row scalings.
- One lift factor (lift 2, row 8) vanishes at g = 0. This is legitimate, and each sum keeps ≥ 7 live terms.

**E8.** The prefix map in `stored_io.graph_doc` is fa81b4a3 (NZero), 0e11e0c0 (M164), 5d4db2d5 (M148 static),
58f63063 (M146 §6.4), a5f03b8f with 0d12eb98 (the regular place: pilot and consumer), and c398917b (M152/M155 curves).
Each node's text cites the corresponding source.

### The weighted export fix changed only what it says

The fault is confirmed in the generator diff: `weight(ws,m) == degree` compared a FLINT integer with a `Fraction`, so
every band was empty. The fix compares integers and asserts that the assembled bands equal the source's top form.
`checks.py` compared c617ed7 with HEAD:
- in the 27 changed `Part` modules, only the second component of a `bandN` pair changed: 56 bands, all empty before,
  all nonempty now, with the same denominators. The block sources, headers (the source sha256s, so the same M152
  charts) and every other definition are identical;
- the 13 untouched `Part` modules of the same charts still have empty bands. `checkBand` forces each band to be the
  exact top-weight part of its block, so this is kernel-checked, not assumed;
- the 26 row modules (weights, degree, inverses, form) are byte-identical, and each of the 26 rows has a filled band.
  The generator's former `form = expect` became an assertion, and the forms did not change;
- the statements of the eight `Weights` and of the Prop 2 and M146 §6.4 reductions changed only their docstrings;
- the only Lean changes after the cluster commit 64004e6 are the two multi-part proof bodies, which split the block
  list into four portions with `List.take_append_drop` and conclude through `checkBlocks_of_bands`, the proved lemma
  in `QS/Lib`. Statements and data are identical between 64004e6 and f7b5bf5.

### Inventory

`checks.py` classified every statement changed since c617ed7: 232 docstring-only, 13 changed, 5 new. This agrees
row by row with `statement_changes.tsv`, which has 250 rows. None of the changed files contains `sorry`, `axiom`,
`native_decide`, `implemented_by` or `extern`. `changed_axioms.txt` lists only `propext`, `Classical.choice` and
`Quot.sound`.

## Notes (no edit required)

1. **Vertex, 13 conjuncts, 12 distinct identities.** `sum2` ("r0 through order 5") and `sum3` ("rU through order 5")
   are the same text `[(p0, p12), (p13, p14)]`. The two layers coincide, so `named()` stores one polynomial. This is
   not vacuous, and it was already so at X106 (sum3/sum4). An optional docstring edit in `stored_vertex.py`: "13
   relations (12 distinct: the r0 and rU layers agree through order 5)".
2. E1 is a statement on the dl = 1 slice. The passage to every dl with dl·h_F ≠ 0 remains the proof lane's scaling
   lemma (X106 ambiguity 5), and the optional E1b (the derivative rows against the frozen field) is not done. Both
   are listed in `result.md` as open.
3. `M164ConicRows`, `M164LineDivision` and `M164RowDivision` are "docstring" in the inventory, although their data
   changed materially. The third column and `data_changes.tsv` say so, so this is transparent.

## Ambiguities for the user

1. Vertex claim wording: (a) "13 relations" as decided; (b) "13 relations, 12 distinct". I recommend (b) at the
   next regeneration. It is cosmetic.
2. E1b (the field tie for C1 rows of orders 1 and 2): (a) leave it optional; (b) do it before [fa81b4a3]'s proof uses
   the derivative rows. I recommend (b), cheaply, in the lane that writes that proof.

## The check

Per the orchestrator, I did not run `lean/check.sh` locally. The whole-project check is cluster job **32568606** at
64004e6, pending and owned by the orchestrator. A follow-up at f7b5bf5 needs only the two changed proof modules and
`QS.Lib.CertWeightedReplay`.

Locally:
- `lake build --no-build` on the 29 revised proof modules reported "All targets up-to-date";
- the lane's `kernel_status.tsv` records PASS for all of them;
- `probe.lean` exited 0, and `checks.py` gave 0 failures.

## For other lanes and the graph

- Nothing changes the graph, and no certificate was found false.
- [fa81b4a3]:
  - E1 and E7 are now Lean ties: the order-0 rows equal the frozen seeds at dl = 1, and C2 gives h·corrected on the
    imported C3 generators.
  - Still needed before C3 is used: the `Macaulay.rows` meaning lemma, the dl scaling, and optionally E1b.
  - The vertex statements are 13 relations among generator-extracted layers. Their extraction in Lean is later
    work, so they do not cover V/C8.
- [0e11e0c0] (M164): steps 1–5 are now chained in Lean (census rows → conic ideal; step-3 norms → step-4 quotients →
  r = 5 operands → unit gcds; w ∤ A30(rv,v)). X106's two findings for this node (the vacuous W31/H44 and the missing
  step-4 ties) are resolved.
- [5d4db2d5] (M148 Prop 3): the frozen `Branch.check` soundness applies directly. No bespoke-replay lemma is needed.
- The 26 weighted rows were kernel-false at X106 and are now kernel-true. Nothing had consumed them in between.

## Files (`swarm/X118/review/`)

| file | what |
|---|---|
| `checks.py`, `checks.txt` | inventory audit; weighted band diff; Prop 3 targets (sympy); M164 E3–E5 against `census8.txt`/`G_cert.py` (flint); vacuity scan; E7 structure |
| `probe.lean`, `probe.txt` | four kernel negative controls (E1 index and scale, Prop 3 variable, E5 degree) |
