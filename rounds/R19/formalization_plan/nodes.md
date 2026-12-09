Last updated 2026-12-09 by S5 (Claude Opus 5.5)

# The closure of (N) in its C^∞ one-point form

**Root:** the proposed node a221f893 (`new_node.md`) = the frozen `QS.N`. Its `depends_on` are those of M156's entry
on [2f15dd88] plus [d25aee00] (M156's (C3)(ii)): a282cf5c, c398917b, 8af2d63b, 90f798f4, 9229f3d5, d25aee00 and the
tools 64f35a61, c0286807.

**How computed** (rerun: graph at its last change, 7 Dec 22:59; HEAD 86c1afd):

    R="a282cf5c c398917b 8af2d63b 90f798f4 9229f3d5 d25aee00 64f35a61 c0286807"
    swarm/sw run S5 rounds/R19/formalization_plan/closure.py --mode all $R    > closure_all.txt    # 36 facts
    swarm/sw run S5 rounds/R19/formalization_plan/closure.py --mode first $R  > closure_first.txt  # 23 facts

`closure.py` (standard library) follows `assumes` and the `depends_on` of evidence entries, breadth first; tools are
expanded too; `checked_by`, `part_of` and text references are not followed. `--mode all` follows every evidence
entry (alternative proofs included); `--mode first` only each fact's first entry (the graph's main evidence);
`--mode status` (32) the whole-statement entries at proved/exact with a referee grade. sha256: `closure_all.txt`
39da3e65…cb14f, `closure_first.txt` 172c4a24…3681. Once a221f893 is in the graph, `closure.py --mode all a221f893`
gives the same 36 plus the root (checked on a scratch copy of the graph with the node added: 37; `--mode first`: 24).

**Size.** 37 nodes = the new node + 36 graph facts (`--mode all`). Of these: 13 group (a), 22 group (b), 2 external
tools with no statement. 27 of the 37 are on the Lean route; 10 are not formalized (column "formalize": no). The
route with M156's lemmas and M163's links adds the last table: 13 statements (none a graph node in the closure;
Theorem 1 is f27f23fa, outside it) and the classical inputs.

**Columns.** Kind: S statement (hand proof), S+C statement whose proof includes certificates, C certificate (data and
a checked computation), T tool (engine, exporter, checker), D definition only in Lean. Group: (a) careful, (b) light.
Criterion: (a) if the statement is interesting beyond the proof of (N), physically or mathematically, or if it will
stay an explicit hypothesis for some time (then nothing but the review checks it; `rounds/R19/lean_rules/ASSESSMENT.md`,
trust base). Writer: (a) and beyond (N): Fable; otherwise Codex. NPN = `statements/N_proof_nodes.md`. Formalize:
**now** = statement in R19 (today's lanes, `plan.md`); **later** = from tomorrow, with its track; **restate** = the
source must be restated before Lean (S4 §4.6, "surfaces as written"); **no** = not at all.

## Group (a): careful (13)

| id | title | kind | why careful | writer | source; NPN | formalize |
|---|---|---|---|---|---|---|
| a221f893 | (N) for C^∞ pairs elliptic at one point (= `QS.N`) | S | the theorem | done (M168, Fable) | M156 `composition.tex` §0 Cor. 2, §2-7; `lean/statements/N.md`; NPN §1 (C^2, every point) | done: frozen 9 Dec |
| a282cf5c | (T) at h_F ≠ 0 | S | the central algebraic theorem (no transcendental level-5 orbit closure); the user named it | Fable | M142 REVIEW Link 6; X89 REVIEW v6; X84 REVIEW_3 add. 4; route note in the fact; M156 (C4); NPN §5 (T*), (P1)-(P3) | now: ideal form with the four rows (J frozen); proof later (K3, K4) |
| c398917b | (R5) for algebraic orbits (X75) | S+C | physical: a level-5 near-axis solution with an algebraic orbit is Killing; part of (R5) | Fable | X75 `result.md`, `arclength.md`, `alt1-3.md`; M152 `cert/curve_ii_full.json` (alt. 2); M155 `cert/` (alt. 1 at h_F≠0, alt. 3); M156 (C5); NPN §5 (P4) | now: chart form (P4) at δh_F ≠ 0 "a moving D-stable prime ⊇ J of transcendence degree 1 has t constant mod I"; proof later (K2) |
| 90f798f4 | (R5) for constant curvature (X73) | S+C | physical: constant-curvature axes are Killing at level 5 | Fable | X73 `constant_curvature.md`, `constant_curvature_certificate.py`; M156 (C5); NPN §5 (P5) | now: chart form (P5) at δ ≠ 0 "a D-stable prime ⊇ J with t constant mod I is not moving"; proof later (K2) |
| 8af2d63b | Quadrupole-free axes are Killing (X73) | S | physical; stays a hypothesis (S4 §4.5 item 3; it lives off U, at c = d = 0) | Fable | X73 `zero_quadrupole.md` (30 lines); M156 (C6); NPN §3 (L6) | now: hypothesis `QZero` in field form (Q ≡ 0 on an arc ⇒ t, a constant); proof later (H4 with H3) |
| 9229f3d5 | Genuine rows, levels 3-5 (M145 Theorem (H')) | S+C | physical: level n adds n−2 real conditions (the Garren–Boozer count) | Fable | M145 `hierarchy.md` §5; M149 `check_identities.py`; M160 §2, §5; M156 (C3)(i); NPN §3 (L2)-(L4) | later (H2) |
| 64f35a61 | M126's near-axis hierarchy, levels ≤ 4 | T→D,C | its content is the hierarchy bridge, an explicit hypothesis | Fable (as the bridge) | M126 `lane/code/{dalg,nearaxis,level4}.py`, `review/lanepolys/`; M145 `hierarchy.md`; X60 `check_levels.py`; M156 (C1), (C2); NPN §3 (L1)-(L3) | now: as hypotheses `Level2`, `Bridge`; discharge later (H) |
| c0286807 | Level-5 rows (X73's export `res_L45.json`) | T→D,C | as 64f35a61, level 5 | Fable (as the bridge) | X73 `brief/export_L5.py`, `res_L45.json` (940 KB); M145; M156 (C3); NPN §3 (L4) | now: inside `Bridge`; discharge later (H) |
| b3997828 | The place lemma (M152, M155) | S | mathematical: leading forms of a derivation at a place of a differential function field; general | Fable | M152 `lemma.md`; M155 `lemma_addendum.md`; not in NPN (uses §§4-5 notation) | later (K2), statement first; the largest algebraic library item (7-15k lines, S4) |
| d5aef20e | Level 5 as rational first integrals (X73) | S+C | mathematical: level 5 = fibres of a profile map (M163 Thm B.1); the blueprint's story | Fable | X73 `fibers.md` Lemma 1, `one_slope.md`, `compatibility_check.py`; NPN §4 (R4) | later, in M163 B.1's chart form, only if the restated surfaces need Φ |
| 7f4c1a9f | Levels ≤ 4: a 9-dim flow with one conserved function | S | physical: fourth-order near-axis QS is an ODE with one first integral | Fable | M126 `lane/result.md` l. 665-708, `code/reduce4.py`; NPN §3 (L5) | no: X88's chart and D replace M126's field X (off the Lean route) |
| eb941ee0 | M152's checker (format M152/1) | T | trust base: every certificate rests on a checker | Opus (M169, the user's choice) | M152 `check.py`, `FORMAT.md` | now: the Lean format, the checker and its soundness (M169, running); the Python checker itself no |
| dc6ef8d6 | M155's checker (format M155/1) | T | as eb941ee0 (twisted jets, first-exponent charts) | Codex (C4) | M155 `check.py`, `FORMAT_M155.md` | as eb941ee0 (its step kinds join the format in C4) |

## Group (b): light (22)

| id | title | kind | reason light | source; NPN | formalize |
|---|---|---|---|---|---|
| d25aee00 | X88's field D and the rows are Laurent in t, c, d | C | a property of data | X88 `raw.py`; M147 `brief/first_test.py`; M156 (C3)(ii); NPN §4 (chart, derivation, rows), (R1) | D now: the frozen `TStarChart`, `TStarSystem` define D and the rows in the Laurent ring; the identity "solved field = data" goes into the bridge's discharge (H3) |
| bd5c8b3e | dim S ≤ 3, degree ≤ 23 (X88) | S+C | internal to (T) | X88 `proof.md`, `surface.md`, `raw/top/boundary/hilbert.py`; NPN §5 (P1) | later (K3): with trdeg, no Hilbert polynomials (M153 §5 items 5-6) |
| beca9ab9 | The velocity boundary (X88) | S+C | internal | X88 `proof.md` §3, `boundary.py`; M160 `n0/boundary9.py` (rows 0-8); NPN §4 (R5) | later (K3), rows-0-8 form |
| 5d4db2d5 | Threefolds dominate the positions (X78) | S+C | internal | X78 `proj6_surfaces.md`, `irregular_position.md`; M148 `lane/result.md` (2nd proof); M160 §3; NPN §5 (P2), (P2.0) | later (K3): first sentence only (dominance), M160's rows-0-8 form |
| fa81b4a3 | N = 0 with rows 0-8 (M160, M165) | S+C | internal | M165 `n0.tex`, `verify.py`; M160 `n0/verify9.py`, `lifts9.json`; not in NPN | later (K3): the canonical text n0.tex; in J (rows 0-8 ⊂ J) |
| 80f59c90 | X89's three cases at q are three z-orders (M165 L. 12) | S+C | internal to N = 0 | M165 `n0.tex` Lemma 12, `verify.py`; not in NPN | later (K3) |
| 0d40f6e8 | Radial depths of X89's rows (M159, M162) | C | internal to N = 0 | M159 `review/ref_check.py`; M162 `review/depth_rows.py`; not in NPN | later (K3) |
| 1955b97f | The first layer at q sees only k (M162 Q1) | S+C | internal to N = 0 | M162 `q.md` §6, `q/axis_k.py`, `q/allpos.py`; not in NPN | later (K3) |
| 866bc8b6 | N = 0, 24 generators (X88, X89) | S+C | internal | X89 `proof.md`, `verify.py`; M165 `n0.tex`; not in NPN | no: implied by fa81b4a3 |
| 0e11e0c0 | No invariant surface at h_F ≠ 0 (X84) | S+C | internal | X84 `slope_projection.md`, `algebraic_centre.md`, `spin_certificate.txt`, `position_constant.txt`; M164 `G_proof.md`, `cert/G_cert.txt`; NPN §5 (P3) | restate, then later (K4) |
| 1acb4528 | No log-regular polar prime at h_F ≠ 0 (X83) | S | internal (surfaces) | X83 `wall.md`, `brief/vwall_faces.txt`; NPN §5 (P3.2) | restate (with 0d12eb98) |
| b400eeac | Polar divisors of a level-5 closure are invariant (X75) | S | internal; needs smooth proper models with foliations | X75 `orbit_closure.md` (last section), `arclength.md`; NPN §5 (P3.1) | restate (S4 §4.6: design away) |
| 0d12eb98 | Log-regular polar primes lie on the square-root wall (X78) | S | internal; Fuchs theory (5(b3)) | X78 `bounded_speed_divisor.md`, `logarithmic_unbounded.md`, `stationary_wall.md`, `wall_exceptional.md`; NPN §5 (P3.2) | restate |
| a5f03b8f | Constant centre at a log-regular polar prime (X78) | S | internal | X78 `regular_center.md`; NPN §5 (P3.2), last clause | later (K4), with the restated surfaces |
| 5dc10038 | A stationary metric slope forces constant data (X73) | S+C | internal | X73 `one_slope.md`, `one_slope_certificate.py` | later (K4), only if the surfaces keep it |
| 58f63063 | Zeros and poles of the curvature on an algebraic orbit (X73) | S+C | a table of balances, the input of (P4) | X73 `curvature_ends.md` (in outline); M137 `a_proof.md`, `c_proof.md`; M158 `result.md`, `fan/` (the case split at h_F ≠ 0); NPN §5 (P4) (i)-(iii) | later (K2): M158's fan form at h_F ≠ 0; M137's 210 strata no |
| 1ca70906 | Lemma H'' (M160) | C | identities | M160 `result.md` §2, `dom/h2_membership.sing` | no: M163's Theorem A replaces it on the route |
| 28d6e278 | No bounded-centre critical prime at p = 1 (X78 C7) | S | off route since R18 (tag off-route-N) | X78 `critical_*.md`; NPN (P2.1) | no |
| 669e3fa2 | No prime with m = p = 1 (X84) | S | off route | X84 `maximal.md`; NPN (P2.2) | no |
| 5e09f856 | No prime with p = 1, 0 < m < 1 (X84, X86) | S | off route | X84 `fast.md`, `intermediate.md`; X86 `lower/equal/finite/ordinary.md`; NPN (P2.3) | no |
| 935284c5 | No prime with p > 1 (X84) | S | off route | X84 `tie.md`, `fast.md`, `balanced_affine.md`, `region_I.md`, `outer_faces.md`, `speed_faces.md`; NPN (P2.4) | no |
| 6ef55225 | X64's export of M126's field X | T | an exporter | X64 `lane/export_r4.py`, `r4_exact.json` | no: Lean data come from `lean/gen/` |

Writer of every (b) entry: Codex.

## External tools (2): no statement

| id | title | formalize |
|---|---|---|
| 8940ea6a | Singular | no: its outputs enter as stored certificates (`certificates.md`) |
| e6534b44 | python-flint | no: as Singular |

## On the route but not graph nodes

Statements the Lean proof needs that the graph does not hold (M156's lemmas, M163's links), and classical inputs.

| statement | kind | group, writer | source | formalize |
|---|---|---|---|---|
| (T*_4), `QS.TStar4` | S | (a), done (X91) | NPN §§4-5 (T*)(b) with M163 Thm A; `lean/statements/TStar4.md` | done: frozen; a graph fact at R19's merge (LANES, open items) |
| (T*_4) from (T), (P4), (P5): minimal primes of the D-stable J are D-stable (char 0), trdeg 0 ⇒ stationary | S | (b), Codex | M163 `result.md` §3.3 Lemma 1(a), (b); S4 §2.2 (a) | now (statement, T1); proof tomorrow (K1) |
| M163 Theorem A: (R_0..R_7) = (R_0, R_1, R_2, R_3, DR_1, DR_2) | C | (b), Codex | M163 `result.md` §1, §3.1; `work/syzygy_explicit.py` | later (C2): needed where a source proof uses R_4..R_7 |
| Theorem 1 (M156): W ≠ 0 at a point and h_F ≠ 0 ⇒ circle, h_F > 0 | S | (a), Fable | M156 §0 Thm 1, §7; graph f27f23fa entry 3 (outside the closure: M156's entry on 2f15dd88 cites its inputs, not it) | later (M1, first day) |
| Field step (M156 Prop. 6): u(F) = u(G) = u(H) = 0; W u = ∇F × ∇G; W constant on Γ; κ > 0; W(p) = −β_p(Z_p, Z_p) | S | (b), Codex | M156 §2 Prop. 6; NPN §2 (F1); graph 9307579c (the everywhere-elliptic form) | later (M1) |
| Flow box (M156 Prop. 7): H = h(F, G), W = w(F, G); β_p = (h_F dF⊗dF − dG⊗dG)/w_0; elliptic at p ⇔ h_F < 0 | S | (b), Codex | M156 §3 Prop. 7; NPN §2 (F2) | later (M1) |
| Level 2 (C2): g' = h_F K − 2ḡQ, 4 Im(K̄g) = w_0, h(1,0) = 0 | S | (a), Fable (hypothesis) | M156 (C2); M126 Thm 3(a) = M145 (11); NPN §3 (L1) | now: hypothesis `Level2` (T2) |
| The bridge (R1): on an arc with Q ≠ 0 the frame quotient P solves P' = D(P), R_0..R_3 = 0 at the pair's constants | S | (a), Fable (hypothesis) | M156 (C1), (C3), Lemma 10(a); NPN §4 (R1); S4 §4.5 item 2 | now: hypothesis `Bridge` (T2) |
| Riccati identity (M156 Lemma 9) | S | (b), Codex | M156 §4 | later (M1) |
| Constancy on Γ (M156 Prop. 11), Steps 1-2 replaced by evaluating (T*_4)(b) along P | S | (b), Codex | M156 §5; Step 3 then needs only local constancy and the continuity of \|Q\| (`plan.md`) | later (M1) |
| Endgame (M156 Prop. 12); a closed curve with constant κ > 0 and τ is a circle | S | (b), Codex | M156 §6; NPN §2 (F3)(a) | later (M1; curve library) |
| Composition: `Level2 → Bridge → QZero → TStar4 → N` | S | (b), Codex | M156 §7 with the above | now (statement, T2); proof later (M1) |
| Weyl's lemma for fields: a C^1 field with curl B = div B = 0 is C^∞; with it, (N) for C^1 pairs | S | (a), Codex (classical; stays a hypothesis) | M156 Cor. 3; `lean/STATEMENTS.md` (the user, 8 Dec) | later (W); not needed for `QS.N` |
| Classical: Nullstellensatz, Noetherian rings, minimal primes, trdeg, ODE uniqueness, inverse function theorem, Schwarz, Taylor | Mathlib | – | `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`, `Ideal.minimalPrimes`, `Algebra.trdeg`, `ODE_solution_unique`, `isSymmSndFDerivAt` | use |
| Classical, missing in Mathlib: Bishop and Frenet frames, Poincaré lemma (closed ⇒ exact; Mathlib has d∘d = 0 only), tube coordinates, places of function fields with expansions, Puiseux and Newton polygons, Weyl's lemma | lib | (b), Codex | S4 §4.2; M153 §2 | later, as each track needs it (`definitions.md`) |

**Not needed for `QS.N`** (scope notes): the Killing clause (M156 Remark 4, (C7), NPN (F3)(b)); everything at h_F = 0
([30ee138c], X75's `alt1_zero`, `alt1_half`, `alt1_rone`, M137 `b_proof.md`; R18 strategy §0 item 2); M156's Lemma 5
and the bootstrap of Lemma 10, because B is C^∞ in `QS.N` (h, w, K, Q, g are then C^∞ and P' = D(P) needs no
bootstrap); M126's 9-dim flow (7f4c1a9f).

**Stale in NPN** (for its next edit): l. 184 "(T*) is open at h_F = 0" (S4 §0); (F1)(b), (F2) say "real-analytic"
(M156 needs none); §5 states (P2) through the prime tree, which the route replaces by dominance and N = 0
([5d4db2d5], [fa81b4a3]); N = 0 is not stated there.
