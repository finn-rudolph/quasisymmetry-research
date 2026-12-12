Last updated 2026-12-11 23:03 by the record agent of round 20 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 20: what we understand or formalized now

Round 20 runs from the merge ccdc9cb (9 Dec 21:17) to 944201d (11 Dec 22:31); its lanes ran from 10 Dec 14:01 to the
merge of X138 (17e5eca, 11 Dec 22:29). Aim (`rounds/R20/aim.md`, the user): "Prove QS.N in Lean", `Bridge` included
(`proof_plan.md` l. 3). Lanes X101-X139: 39 Codex lanes (gpt-6.2-astra xhigh), 13 of them with an Opus referee
(`rounds/R20/LANES.md`); cluster jobs: `rounds/R20/JOBS.md`. Grades come from the reviews (`swarm/<ID>/REVIEW.md`). A
proof lane whose check passed with no new `sorry` lemma and no GAP had no proof referee (`rules/ORCH.md` l. 101).
Lean counts are from the check at the merge 17e5eca (its commit message; the full output is
`rounds/R20/check_17e5eca.txt`).

**In one paragraph.** `QS.N` is proved in Lean: (N) for C^∞ pairs elliptic at one point of a closed embedded curve
(`lean/statements/N.md`). `QS.N.proof` (`lean/QS/Proofs/N.lean`), `Bridge` included, depends on `propext`,
`Classical.choice` and `Quot.sound` only. The check passed at 17e5eca: 2,492 register rows, 865 of them frozen; 105,992
declarations audited. `sorry` is left only in `GenuineRows`, `Multipoles` and `QuadrupoleIsC2`, all off `QS.N`'s tree
(`GenuineRows` had no lane, `proof_plan.md`; the user dropped the other two, LANES X102); the round began with 79
proof files holding `sorry`. So besides Lean, Mathlib and the build (Sec. 1.1), the only thing to trust is the frozen
statement `QS.N` with its definitions (careful review and three equivalent formalizations, `rounds/R19/RESULTS.md`
§1.2). Below it the kernel checks everything: the grades of intermediate statements no longer bear on (N), only on
the graph facts that cite them. Two research lanes gave ACCEPTED proofs by a new face method (X116, X128). The
formalization found one missing step in an accepted source proof (M152 §1, clause E). Not done: a build of the merged
tree from source in one run, and the comparator (Sec. 2).

## 1. What changed in the picture

### 1.1 What the Lean project checks and assumes

- **The check** (`lean/README.md`, The check, steps 1-4): the hashes of the 865 frozen rows, forbidden constructs, the
  build, and the axioms of every declaration. Frozen in the round: X105's `TCoreOfParts` (with a fifth hypothesis,
  `TConstCurv`, since both threefold parts assume t moving; X105 REVIEW), X114's ten rows (kinds 9, 13), and the 665
  D1 rows of X106 and X118 (250 acceptance statements, 410 data, 5 definitions).
- **The frozen layer is closed.** No frozen file imports a draft row or a `QS/Lib/` or `QS/Proofs/` module (checked for
  this record by reading the imports of the 865 frozen files at 944201d). The 1,627 draft rows are the proof lanes'
  generated data (1,625 files in `QS/Data/`, 1,428 of them X134's replays) and two definition files (X103's
  `QS/Defs/JetExpressions`, X125's `QS/Defs/CollisionHorner`); they feed only proofs, so the kernel checks every use
  (the pattern of X103 REVIEW §6).
- **Copied artifacts (option (a), the user, 10 Dec).** Modules too large for the workstation were compiled on the
  cluster at their lanes' commits and copied into its build: X103's `ChartRowH04Division`, X123's `Hierarchy`, X124's
  Frenet checks, X131's GermPole modules, X133's `MovingWallGChecks`, X134's D1 replays, modules of X135-X137, and 122
  modules of X138. Lake's trace hashes tie them to the current sources (the argument of X103 REVIEW §1). At 17e5eca
  the local check rebuilt only `N`, `TCore`, `TStar4` and `ThreefoldDimension` (JOBS 12-11 22:55); the cluster check
  32663958 ran at 637b618, X138's branch, without the merges of X135, X136, X137 and X139. So the merged tree has not
  been built from source in one run. On the cluster, Lake rewrote shared trace files of hard-linked caches in place;
  the orchestrator deleted the four affected traces in `lean_X134f`, replaced `lean_X138`'s 9,846 shared traces by
  private copies, and made the check job refuse to start on a shared trace (JOBS 12-11 14:35).
- **Not run: the comparator** (step 5, `--comparator --paranoid`): a sandboxed check that the proof proves exactly the
  frozen statement, and a replay through independent kernels. There is no `comparator.json`; the user deferred the
  step until `QS.N` was proved (8c4d9a7).
- **Outside Lean.** Weyl's lemma: `QS.N` is the C^∞ form, and the C^1, C^2 and C^6 forms follow by it
  (`lean/statements/N.md`). The translation from the Boozer form to (B, u) pairs is a written account to publish with
  the proof, not a Lean statement (the user, 11 Dec, 39a2ae9).
- **Size.** `QS/Proofs` and `QS/Lib` grew from 6.7k to 213k lines (generated check modules included), `QS/Data` from
  92k to 1.34M generated lines; S4 had estimated 65-156k Lean lines (`rounds/R19/RESULTS.md` §2).

| Layer | Proved by (lanes) | Reviews |
|---|---|---|
| Compositions above the core; `TCore` from its parts | X101, X110 (statement X105) | X105 |
| Top layer `TopInputs` | X107 | none |
| `Level2`, hierarchy, `Bridge`, `QZero` | X102; X103 and X123 (`Hierarchy`); X119 | X103 (two named lemmas, later proved by X123) |
| Theorem A (`CertA2`-`A4`, `EightRowsAreFour`) | X115 | none |
| Checker soundness, kinds 7-11 and 13 | X104, X108, X120 (formats X114) | X114 |
| Place lemma (ten statements, four witnesses) | X109 | X109 |
| Stored certificates (250 acceptances) | X106, X118, X134 | X106, X118 |
| Curves | X126; X131 (through X128); X135, X136, X137 (`CurveNoPoleI`-`III`) | X128 |
| Surfaces and germs | X111, X121, X127, X129, X130; X122 (through X116); regular leaves X113, X117, X124, X132, X133 | X111, X113, X116, X117, X127 |
| Threefolds, N = 0 | X112, X125, X139; X138 (`NineRowsGenericFibre`) | X112 |

What R19 §2 listed as missing: kinds 9 and 13 have formats and proved soundness; kinds 15 and 16 (judged unnecessary
by X114, `result.md`) and kind 10's mixed mode (not needed, X113 REVIEW §0) were never built, and the two fans were
formalized directly (X122, X131) with no generic kind-12 checker. All witnesses are proved. R19 §3 item 4 said that
`QZero`'s witness needs Bessel functions or Cauchy-Kovalevskaya; X119 proved it with an explicit helical vacuum field
in elementary functions (`swarm/X119/result.md`, Helical witness; kernel-checked, no referee).

### 1.2 Research: cell (ii) and the pole fan on formal germs (X116, X128)

- **`GermCellII`: ACCEPTED, exact** (X116 REVIEW §2, verdict 1). The seven field components alone force cell (ii):
  the proof uses δ ≠ 0, the derivation clause of `IsGerm` and ord t > 0, and not J, V ≠ 0 or h_F ≠ 0. With it,
  Theorem B_N is ACCEPTED at δ ≠ 0 and every h_F (verdict 7); the review proposes [29da3975](a) and [b400eeac]
  ACCEPTED (§4).
- **`GermPoleCells`: ACCEPTED** (X128 REVIEW V1): the germ form of `QS.CurvePoleCells`, which follows by the
  kernel-checked bridge `curvePoleCells_of_germ` (V2). Of J it uses only the order-0 generators R₁, R₂. The review
  proposes new evidence for [58f63063] (§3). `TCurve` then rested on certificate-backed inputs only (§5); they are now
  kernel-checked.
- **The method: lower-bound Euler-jet faces** (X116 REVIEW §7, X128 REVIEW §6). A bounded variable gets bound 0 with a
  possibly vanishing coefficient, which removes its exponents from the fan. X116 needs 16 exclusions over three
  charts, against about 125 over five in the brief's census; X128 reduces the polar fan to two exponents, against
  M158's 161 cells. Both were formalized within an hour (X122 48 min, X131 55 min).
- **The Dx-carried log pole: ACCEPTED** (X127 REVIEW §3.1). One root-free weighted minimum over the value group, in
  the frozen chart's rows R₀, R₁, R₃, replaces X84's trace-difference layers, tame extension and raw-row dictionary.
  X129 formalized it (`NoLogPoleTX`); [91338fc7].
- **Open** (X116 REVIEW §5 item 1): at δ = 0 the faces of S, F and G vanish on 11 of the 35 cells of the region
  q > b + 2. Whether a germ of another type exists there is unknown; (N) does not need it [bdd41e7f].

### 1.3 Wrong, overstated, or found by formalizing

- **M152 §1, clause E, had a missing step** (X109 REVIEW §4). The bound ν′(Dw/w) ≥ ek needs ν′(Dε) ≥ ek for an
  arbitrary unit ε, which is the claim itself; M152's referee did not see it. The statement is true: the kernel-checked
  `PlaceRamified` covers it, and X109's argument (no completion, no Hensel lemma) is accepted as a replacement. No graph
  fact uses the formulas left unstated (φ′, the Dw/w identity).
- **The Lean place lemma is not all of b3997828** (X109 REVIEW §5): clause P (first exponent outside a semigroup) has no
  Lean statement, and the certificate halves of C and T are checker soundness (kind 10). P's content was proved inside
  `CurveNoPoleI` and `CurveNoPoleIII` (X135 `result.md` step 3, X137 steps 2-3).
- **D1 as X106 wrote it** (X106 REVIEW, Verdicts). NOT FAITHFUL as written: C1 rows 0, 3, 6 (an encoder self-check) and
  the two vertex statements (7 of 20 identities hold for any data); M164 step 1 was vacuous for W31 and H44 and step
  4's ties were missing (FAITHFUL after E3, E5). X118 fixed all of them (X118 REVIEW, Verdicts) and found that 26
  weighted band checks were kernel-false: a FLINT integer compared with a `Fraction` left every band empty (X118
  REVIEW, "The weighted export fix"); they were regenerated from the unchanged M152 charts. No certificate was false;
  nothing changed the graph.
- **An unfrozen named lemma.** At w = 0 the hypotheses of X111's `scaledLogPole_rows` held trivially (ν 0 = ⊤ in Lean),
  while the source divides by w; X127 added w ≠ 0, which its only caller, `NoLogPoleTX.proof`, supplies
  (kernel-checked) (X127 REVIEW §3.3: "unsupported", not shown false).
- **Planning claims corrected by referees.** `RegularBoundedCentre` needed new data, not a new format, and
  `RegularSubwall` does not need `EightRowsAreFour` (X113 REVIEW §0); three of X112's named lemmas restated a conjunct
  (X112 REVIEW).

## 2. Against the aim

**The aim is met.** `QS.N.proof`, `Bridge` included, is proved with the three standard axioms (17e5eca, check PASS).
Two checks remain before the result is final:

1. A build of the merged tree from source in one run. It needs the cluster: the workstation's Lean share is about
   9 GB, and X123's `Hierarchy` alone needs 10.5 GB (`swarm/X123/result.md`).
2. The comparator with `--paranoid`; it needs `comparator.json` and a challenge module (Sec. 1.1).

For the graph and a written account:

3. `QS.N`'s Lean proof has no review that the graph merge can quote; its evidence is the check at 17e5eca. [a221f893]
   (= `QS.N`) is already proved analytically; the graph merge recorded the Lean proof as a note in its body, not as an
   evidence entry (no review grades it), and added Lean with Mathlib and `lean/check.sh` as an external tool
   [664491e9].
4. A written proof of (N) (S4-1, the blueprint; the user's write-up) has to choose between the Lean routes of Sec. 3
   item 1, whose texts (`result.md`) mostly have no referee, and the older sources, which are refereed but are not
   what the kernel checks.
5. Weyl's lemma, the Boozer translation and the three off-tree `sorry` files remain. R21's aim is the user's.

## 3. Observations across lanes

1. **The Lean proofs left their sources' routes, mostly for first-order algebra at a valuation ring.** Square-zero
   quotients, I², dual numbers and Nakayama do the work of Puiseux expansions, growth arguments and integrations: X138
   (M165's formal families and Puiseux series → a valuation ring and its finite quotients), X139 (M148's coupled
   system (5.1) and its Puiseux growth analysis → one scalar equation; M160 §3's nine-row step → a dual-number
   specialization), X132 (X75's growth arguments → a differential-square argument over ℂ[X]), X130 (bypasses X84's
   varying-ratio integration), X133 (a conormal matrix and Nakayama modulo I², with no square root of h_F and no
   valuation cutoff), X135 (the first-exponent extraction through a ring map to the dual numbers). Modular arithmetic
   decides exclusions: a specialization modulo a prime is carried to a transcendental parameter (X130 by an adjugate,
   X133 by X111's specialization lemma), and roots and coprimality are tested modulo primes (X126, X137). Other
   replacements: X119's jet argument for X73's conic split, X126's level-five test for X73's level-four resultant,
   X109's clause E without completion, X127 (X84's trace-difference layers and tame extension → one root-free
   weighted minimum, ACCEPTED, X127 REVIEW §3.1). Each is kernel-checked as a proof of its frozen statement; as
   written mathematics only X109's clause E and X127's weighted minimum have a referee (X109 REVIEW §4); the others
   have none, and the source texts no longer describe what is checked.
2. **The proofs use fewer hypotheses and rows than their statements give.** X116 uses none of J, V ≠ 0, h_F ≠ 0; X128
   uses R₁, R₂ of J; X126's `ConstCurvAlgebraic` uses R₀ and R₂; X129's `NoLogPoleTX` uses rows 0, 1 and 3, so R₃ =
   H04 too (`result.md`, Scope; `LogPoleRowChecks.lean`); X133's exceptional wall needs no nonzero constant but δ; X123
   leaves the lower H vanishings of `Satisfies` unused; X136 needs only the restricted M152 certificate; X138 uses no
   independence of the profile parameters; X103 proposes `ChartIdentities` without its unused hypotheses (X103 REVIEW
   §5). In both germ fans δ enters only through the slope face δP/2 (X116 REVIEW §2 verdict 6, X128 REVIEW V8), the
   region that opens at δ = 0 (Sec. 1.2). The rows each leaf uses can now be read off the Lean proofs: that is S4-4's
   question, and it would show how far (T*_3) [bb93df15] (rows 0-8, without R₃) is. X129's proof uses R₃, so at least
   one leaf would need another proof.
3. **The kernel's cost lay in the representation, not the mathematics.** X134: De took 60.9 GB and R3H04 more than
   256 GiB; afterwards every row took at most 16 GB per process. X125: one row alone took 156 GB on the cluster (row
   23; the parallel build exhausted 256 GB); sparse and Horner certificates replaced that route with local checks
   within 6 GB (`swarm/X125/result.md`). Still, the final tree needs cluster builds (Sec. 1.1), as R19 §3 item 5
   found for memory; the user's rule of 10 Dec: memory is not a design constraint (cabecdd).
4. **Kernel-true can still be empty.** X106's vacuous identities (1·0 = 0) passed the kernel, and X111's named lemma,
   whose hypotheses held trivially at w = 0, passed its referee; X106's referee and the lane X127 found them, not the
   check. For `QS.N` this cannot matter; it matters for intermediate statements cited as graph facts, such as the
   place lemma for b3997828.
5. **Recurring process failures** (for the orchestrator). Codex lanes in worktrees could not run `swarm/sw sync`
   (read-only Git index: X102, X104, X105, X108, X111, X115, X116, X120, X126, X127, X128, X129, X132). Clashes between
   lanes surfaced only on swarm: a module path at X130's merge (X129/X130, 00e2bff) and declaration names in the
   axioms step (X130/X131, X130/X132). Lake rewrote shared traces of hard-linked caches in place. The cluster scratch
   quota filled three times (JOBS 12-11 04:25, 12:15 and 19:25; only 19:25 names the file count, 04:25 the 1 TB
   quota).

## 4. Also in this round

- **Agents.** 39 Codex lanes, 13 Opus referees, Opus brief writers for X116 and X128. The Codex usage limit stopped
  X135, X136, X138 and X139 on 11 Dec from 09:30 to 10:46, until the user reset it. Usage per lane: LANES. Codex lanes
  run on gpt-6.3-astra from 11 Dec 23:00 (the user; 01f6b0d, 22:29).
- **Rules and decisions.** `lean/README.md`: memory is not a design constraint (cabecdd); LANE.md's end line
  (1a3c88e); Codex prompts trimmed; at most six lanes (the user, 10 Dec); cluster-built modules copied in (option
  (a)); `Multipoles` and `QuadrupoleIsC2` dropped; X106 continued with its referee's four recommendations (X118);
  `check.py`'s axioms-list fix (ea32b8d).
- **Candidates.** M176-a became X116; the user added X128 (the pole fan).
- **For the graph merge**, the reviews' graph proposals:
  - X116 REVIEW §4 ([29da3975](a), [b400eeac]) and open question 1 ([bdd41e7f]);
  - X128 REVIEW §3 ([58f63063]) and open question 2 ([9650e2df]);
  - X127 REVIEW §6 (0e11e0c0 (i), entered as the new fact [91338fc7]);
  - X109 REVIEW §4-5 ([b3997828], M152 §1);
  - the evidence lines of X103, X109, X111, X112 and X127 (notes in [a221f893], [4900edb6], [beca9ab9],
    [0d40f6e8], [b400eeac], [29da3975]).

  X105, X106, X114 and X118 propose no graph change. X106's and X118's 'For other lanes and the graph' sections are
  notes for the users of [fa81b4a3], [0e11e0c0] and [5d4db2d5]. Merged: the graph merge's table; checked and
  corrected in `rounds/R20/RESULTS_REVIEW.md`; snapshot `rounds/R20/STATUS.md`.
