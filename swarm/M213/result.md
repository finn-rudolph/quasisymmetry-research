# M213 result

No GAP for the target. `QS.PressureInput.c43_input` (statement unchanged) is **proved**, and with it M205's
`inputIdentification` and `physical_reduced_identified`: their axioms are `propext`, `Classical.choice` and
`Quot.sound` (cluster job 33064148 and the workstation). The caveat is the build. Four kernel checks
(`a4_check`, `b4_check`, `pvWN_check`, `pvWL_check`) need 21-29 GB each, so their modules were built on the
cluster. A 4 GB workstation passes `check.sh` only with that build installed in `.lake` (ORCH installed it
here). Without it, rebuilding those four modules is killed for memory. They also keep their old docstrings,
which call them `sorry` stubs, because the sources stay byte-identical to the checked versions.

Runs:
- Cluster full project check: job 33064148 at 3a5e111 + `swarm/M213/cluster/proofs.patch`. `check.sh` PASS:
  6082 declarations, 7:31 wall, 27.5 GB max RSS, 128 GiB requested. The axiom audit `cert/M213/Axioms.lean` is
  as above. ORCH's log: `rounds/R24/cluster_out/M213_full_check/full_check_33064148.txt`.
- In the tree: the same proofs since 7e428fb.
- Workstation: `check.sh` PASS on 7e428fb, 3f7662e and the last commit, using the cluster's build of the four
  modules. 43 declarations use `sorry` (other lanes' frozen stubs) against 47 before; none of them is M213's.

## 1. Statements

| statement | status |
|---|---|
| `QS.PressureInput.c43_input` (`PressureInputIdentification.lean`; proof replaced, statement kept) | **proved** (axioms: propext, Classical.choice, Quot.sound), via `QS.PressureQuartic.c43_identified` |
| `QS.PressureInput.inputIdentification`, `physical_reduced_identified` (M205) | proved; now without `sorryAx` (axioms: propext, Classical.choice, Quot.sound; `physical_reduced_identified` added to `cert/M213/Axioms.lean`, workstation) |
| `QS.PressureQuartic.five_C43` (`5 C₄₃ = [u v³] Pv d F - 4 [v⁴] Pu d F` for every `d`) | proved |
| `c43_of_checksS` (all links: 44 variables, sources and pilot of degree 4, `rep_F`, `u`-truncation, the split of the two entries by components, the final step) | proved (axioms: propext, Classical.choice, Quot.sound) |
| `c43_final` (`jet_C43_0 = 72 (pv13 - 4 pu04)` modulo the guards), `puSum_check`, `pvSum_check` | proved by `decide +kernel` on the workstation (34 s together) |
| 8 piece checks `pu{N,L,T,D}_check`, `pv{N,L,T,D}_check` | proved by `decide +kernel` on the workstation (7-49 s each, under 4 GB) |
| `a4_check`, `b4_check`, `pvWN_check`, `pvWL_check` (`QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean`) | proved by `decide +kernel` (with `set_option maxRecDepth 1000000`, and `maxHeartbeats 4000000` for `b4_check`); the modules were built on the cluster (above 4 GB) |

What the four heavy kernel checks needed: each is exactly `eqvO <recomputation> <literal table> = true`, one closed Boolean
evaluation of the frozen table operations, with `set_option maxRecDepth 1000000` (the default 512 stops it with
"(kernel) deep recursion detected"). No lemma was missing. They needed only memory beyond the workstation's
4 GB (the import alone takes 3.2 GB) and, for `b4`, a higher `maxHeartbeats`. Measured on the cluster
(`/usr/bin/time -v`; replays on one core each):

| check | job | result | wall | user | max RSS |
|---|---|---|---|---|---|
| `a4_check` | 33061312 (ef7444c) | exit 0 | 2:55 | 127 s | 20.9 GB |
| `b4_check` (default `maxHeartbeats`) | 33061312 | `(kernel) deterministic timeout` | 4:00 | 184 s | 26.9 GB |
| `b4_check` (`maxHeartbeats` 4000000) | 33062416 | exit 0 | 3:52 | 165 s | 29.2 GB |
| whole truncated `Pu` entry `[v⁴]` (ef7444c, before the split) | 33061312 | exit 0 | 1:28 | 44 s | 9.5 GB |
| whole truncated `Pv` entry `[u v³]` (ef7444c, before the split) | 33061312 | exit 0 | 2:25 | 98 s | 16.6 GB |
| full project check (four proofs in place) | 33064148 (3a5e111 + patch) | `check.sh` PASS | 7:31 | 611 s | 27.5 GB |
| workstation `check.sh`, with the cluster's build of the four modules | (7e428fb, 3f7662e) | PASS | 1:34 | - | 3.2 GB |

`pvWN_check` and `pvWL_check` were not replayed alone; they ran within the full check. Locally (4 GB cap)
`a4_check` was killed after 57 s, and `pvWN_check`, `pvWL_check` after about 50 s; the component
`N` of `W` modulo `u²` alone (no comparison) peaks at 3.84 GB. The Python mirror
(`gen/pressure_quartic_tables.py --check`, 54 s) evaluates the same stages, pieces and the final identity and finds
them true (scale 72 true, 71 false; full terminal 360 true, 359 false); 8 corrupted inputs break the identity.

`cert/M213/Axioms.lean` (cluster and workstation, same output): `c43_of_checksS`, `five_C43`, `c43_identified`,
`c43_input` and `inputIdentification` (and, on the workstation, `physical_reduced_identified`) depend on
`[propext, Classical.choice, Quot.sound]`; `c43_final`,
`puN_check`, `pvT_check` and `pvSum_check` depend on `[propext]`.

## 2. Route and departures from the source

- **Shortcut (referee, M205/REVIEW).** `five_C43`: the last pivot adds only `free · u⁴` to the binormal, so `Pu`,
  `Pv` change by multiples of `u³` and `5 C₄₃ = [u v³] Pv(d,F) - 4 [v⁴] Pu(d,F)` with
  `F = beforeFree d 4 (shape d 3)`. Proved in Lean for every `d` (`UEq`: congruence modulo powers of `u`). The
  terminal polynomial of degree 4, its cubic transported modes and their rates never enter. Cross-checked in the
  mirror against the full terminal of `shape d 4` (360 C₄₃; 359 fails).
- **Truncation in `u` (certificate plan 5).** `Pu` is needed modulo `u`, `Pv` modulo `u²`, `F` modulo `u³`.
  `PressureQuarticTrunc`: `RepU` (represented modulo `u^(a+1)`), the sound filter `ufO` (`repU_uf`), `WOf`,
  `PuOfU`, `PvOfU` with every product filtered at `u`-degree `a` before reduction. Mirror: 804k, 497k monomial
  products for the full `Pu`, `Pv` of degree 4 become 36k, 132k; the truncated entries equal the full ones.
- **Split by components (`PressureQuarticSplit`).** Each needed entry is `Σ_c [coeff](W_c · ∂F_c)` minus the density
  term, `c ∈ {N, L, T}`. A piece `coeffO i j (mulO 4 …)` forms only the products that land in that entry, so each
  piece is a separate local check, and `pieceSum` checks add them (`rep_pu_split'`, `rep_pv_split'`, generic over the
  variable map). For `Pv` the `W` components `N`, `L` enter as literal tables (`wvNL`, `wvLL`), checked by
  `pvWN_check`, `pvWL_check`; `W` modulo `u²` filters `speed · R` too (`WOfU`, `repUT_WOfU`).
- **Variables.** 44: M201's 39 and `b 4 0` (39), `b₃₁` (40), `b₃₃` (41), `P7 = D P6` (42), `T7 = D T6` (43). Rates
  `rates4` (M190's with `(11, P7)`, `(18, T7)` inserted in increasing order: `compsOk` requires it); constants add
  the quartic strengths B31..B04, pp2 and B40. C₄₃ does not depend on B40, b31, b33, P7, T7 (mirror), consistent
  with `deltaC d 4 3 = (3c - a)/5` (cosines only).
- **Sources of degree 4** (`PressureQuarticSources`): proved against the frozen definitions with the referee's
  corrections (the quartic part `-(pp2 + pp mu2) q²/4` of `combined`, proved in `rep_combined4`; I6, pp4, mean4
  omitted where they cannot enter; cubic pairs indexed by degree and frequency, a31/b31 = 23/40, a33/b33 = 24/41;
  P6/T6 rates; quartic strengths and pp2 constant).
- **Data.** Nine generated files `QS/Data/PressureQuarticData{A1,A2,B1,B2,E,Su,Sv,WvN,WvL}.lean` (0.5-1.2 MB each;
  `S` and `Wv` split for the 2 MB limit), register rows `draft M213` with sha256; generator
  `lean-pressure/gen/pressure_quartic_tables.py` (imports M205's generator unchanged): `--check`, `--emit` (checks the
  jet and that the pieces sum to the entries), `--cost`, `--sizes`. lint64: no coefficient >= 2^64; codes in about
  800 low-64 classes per file (largest 65-110), as M205's data.
- **Controls.** `QS/Tests/PressureQuarticControls.lean`: `c43_final` with scale 71, and with both entries empty,
  evaluates to `false` (`#guard_msgs`). Mirror controls as above.

## 3. Proposed changes to frozen statements

None.

Proposed follow-ups (not frozen statements):
- At the next cluster build of the project, refresh the docstrings of
  `QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean`. They still say "open, named `sorry`" and were left
  unchanged on ORCH's instruction, to keep the cached build valid.
- The integrator who merges M213 needs either a cluster build of the four modules or the cached oleans; a
  plain 4 GB rebuild fails for memory. The rule that `check.sh` runs on the workstation may need an exception
  for these modules, or a project-wide build cache.

## 4. Observations

- "(kernel) deep recursion detected" in these checks is `maxRecDepth`, not the C stack: `lean -s 1000000` and
  `ulimit -s 2000000` change nothing, a 320k-deep non-tail fold passes at the default stack, and `set_option
  maxRecDepth 1000000 in` gets past it.
- The kernel also counts `maxHeartbeats`: `b4_check` stopped with "(kernel) deterministic timeout" at the default
  after 184 s user; `a4_check` (127 s) passed. Checks of a few minutes need a scoped limit (the patch puts
  `set_option maxHeartbeats 4000000 in`, with a comment, on `b4_check` only).
- The import of the pressure modules takes 3.2 GB RSS; a 4 GB lane can then evaluate under 1 GB in one `decide`.
  A lazy piece `coeffO i j (mulO …)` costs far less than a forced table (`mulR` forces every entry through the gcd
  of `divO`): splitting an entry by components brought both entries under 4 GB, while the `W` tables they consume,
  `a4` and `b4` stay forced and large.
- `compsOk` rejects (evaluates to `false`) a rate list that is not in increasing variable order: the first local
  run of `a4_check` was proved false in 3 s for this reason; the mirror now models `compsOk`.
- M205 generator: the test weakness (`not all(res)` -> `not any(res)`) is fixed in its own commit 831b58b.
- Lemmas worth reusing: `five_C43` (the last-pivot shortcut for `C₄₃`; the same argument gives other top
  coefficients from `beforeFree`), `repU_uf`/`RepU` (sound truncation in `u`), `rep_pu_split'`/`rep_pv_split'`
  (entry = sum of lazy pieces).
