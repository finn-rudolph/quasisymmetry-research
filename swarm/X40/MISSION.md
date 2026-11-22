Last updated 2026-11-21 20:03 by the brief writer of X40 (Claude Opus 5.5)

# X40: transport of the stage-10 obstruction from the regular line chart onto the crossing cover (I20, U11, U10, U9)

You are lane X40 (Codex). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Model: Astra (`gpt-6-astra`, effort ultra). Cores 4-7 (`swarm/.state/X40.cores`), 3 GB (`SW_MEM_GB` up to 6 for one
run; free memory on the workstation is short, about 8 GB for all lanes: prefer 3 GB). Kind: **exploration lane**.
There is no required result. `result.md` records what you tried, what you observed and what you suggest, with
evidence words, and has a section **"What this says about the structure"**.

The aim, in the user's words: "not to forcefully prove some rigorous statement, but to understand the structure of
the problem". The user ranks exploring ideas above further mod-p or plane computations, which do not settle a
statement in full strength. Small exact computations at one parameter point that test a structural claim are welcome;
campaigns are not.

Read `PRIOR_ART.md` first. Its first test changed the question, and this brief is built on what it measured.

## Working style

- Think as long as the problem needs; there is no fixed time limit. Do not stop at a first pass.
- Create `NOTES.md` at once and keep a status line at its top. Write ideas and results into it as they come, each
  idea with your reasons for and against, each computation with its file. A successor must be able to continue from
  `MISSION.md` and `NOTES.md` alone.
- Run `swarm/sw sync X40 <TAG> "<one line>"` after each notable idea or result.
- Leave room for your own structural ideas. The sub-questions below are a map, not a checklist. Follow a better lead
  when you see one and say why in `NOTES.md`.

## The question

As agreed by the orchestrator and the user (I20 with U11, U10, U9): along the symmetry line (and the axis) through
an invariant crossing jet, how does the stage-10 obstruction propagate on the actual nonlinear stage-9 cover, not
on the frozen tower? Does the vanishing of the five stage-10 functions at the crossing force further conditions
along the line, or does a solution extend consistently? What does the zero-strain limit (U11) say, and why do h = s
(U10) and 5h + 4s (U9) appear? If transport gives an argument for (AX)(i) (fact 73f54d5f: no invariant stage-10 jet
with s0 != 0) or reduces it to something smaller (a statement on the line system, a Fuchsian indicial condition, a
finite set), say exactly what; if it only restates the common-zero problem of K71, say where and why.

How the prior-art check re-posed it (`PRIOR_ART.md`, "What is wrong with the question as posed"):
- Stage 10 has no new level: every invariant stage-10 row is an x-derivative of a stage-9 row, and in the line frame
  the five stage-10 functions are the first X-derivatives of the five level-5 functions (X39 `structure.md` Sec. 6;
  M64 `result.md` Sec. 6.1, 6.3). "Transport along the line to first order" IS stage 10; "extends consistently" is
  about stages >= 11, where level 7 enters.
- For s0 != 0 the common zero set is empty off a non-explicit proper closed set (fact fc3ae9bc) and expected empty
  everywhere (margin 2). So work with the obstruction as a function (a section), not with its zero set; use s0 = 0
  (where the symmetric jets and M52's 338 jets live) as the stratum where zero sets exist.
- The undefined object "the actual stage-9 cover off the crossing" is now defined: the pointwise invariant stage-L
  variety V_L(a0) of M25's line system at a point of the symmetry line with a = a0 != 0, at fixed (h0, g0, s0) (or
  varying), and its degeneration as a0 -> 0. Along an actual analytic line solution through the crossing the
  re-centred jets at x0 + X lie in these varieties (a(X) = a1 X + ..., 2 a1 = g - 4h + 4s) and tend to the crossing
  jet.
- What Theorem 1 needs (check this): M27 Theorem A applies (AX) only to the 10-jet of a real-analytic solution, so the
  analytic version "(AX)(i)^an: no real-analytic invariant solution germ at a crossing with g s0 != 0" suffices for
  Theorem 1 (fact 80cae07b). It is weaker than the finite (AX)(i). A transport or closure argument can aim at (AX)(i)^an;
  keep the two statements apart in every claim.

**What the first test measured** (`PRIOR_ART.md`, "Cheapest decisive first test"; scripts and logs in `prior/`):

At stage 9, p = 65521, k0 = 1, (h0, g0, s0) fixed, a0 symbolic, with M25's pointwise engine (all CLAIM: one prime,
single parameter points, one engine):
- The crossing cover in M25's coordinates (k1, h1, k2, g1, g2) has degree 536 at (3, 5, 7), as in M31 and M43.
- On the regular chart the only parameter pivots are a0 and a0^2 + 1; the stage-9 system is 8 conditions (about
  3000-4400 terms) of rank 5 in the 7 regular free coordinates (k1, h1, k2, h2, k3, g1, g2).
- Exchange: at the crossing h2 = h'' and k3 = k''' are determined by the five crossing coordinates, and two more top
  coordinates (g5, k6) stay free. Two low directions of the regular fibre become two top directions at the crossing.
- Collapse: at a0 = 0 all eight regular conditions are scalar multiples of ONE polynomial, exactly the crossing's
  h2-relation. Same at (2, -3, 5) and on h = s, 5h + 4s = 0 and g - 4h + 4s = 0.
- Fuchsian division: after removing it, the next leads are the crossing's k3-relation (order 1); iterating, five of the
  eight conditions gave leads at a0-orders 0, 2, 1, 3, 3, every one in the crossing ideal (run stopped after 43 min).
- Global saturation, a sliced variant and a local-ordering standard basis did not fit in 3 GB or in 12 min.
So the degeneration of the actual regular varieties onto the cover is an explicit a0-adic (Fuchsian) division, and the
stage-10 transport can be computed on it at one point. Caveat: the closure of the low-coordinate projection at a0 = 0
has dimension >= 2 where non-empty, while the cover is finite in these coordinates; keep the top coordinates when you
ask which sheets are limits.

## Sub-questions (a map)

1. **The degeneration at stage 9 (start here).**
   - Describe the a0-adic structure of the regular stage-9 conditions at fixed (h0, g0, s0): the order-by-order leads
     of the Fuchsian division (`prior/t8_division_loop.py`), with the S-pairs between pivots processed (the prior test
     skipped them, so it gives only an upper bound of the limit). At which a0-orders do the crossing's determinations
     (h2, k3, h3, a2, a3: `prior/t5_crossing_vals.py`) and its five stage-9 conditions appear? Is there a hand reason
     (M25 Prop. 5's pivots s a, h a, h a^2; M27 (E0); the Fuchsian indicial factors of M27 Lemma F)?
   - The jet closure, not only the low projection: keep the top coordinates (the engine eliminates them with pivots
     a0, a0^2 + 1; write their defining equations back) and find which sheets of the 536-sheet cover are limits of
     regular stage-9 jets with all coordinates bounded, and how the regular fibre's two low directions (k3, h2 on the
     regular chart) become the crossing's two extra free top directions (g5, k6). Work at one point (3, 5, 7) mod 65521
     first, one sheet or one Galois orbit at a time if the global computation is too large (the global saturation
     did not fit in 3 GB).
   - The same on the special planes: h = s (M31's degree drop, M46 Prop. 5's escape to the cusp z5: does a sheet
     leave the closure there?), 5h + 4s = 0 (U9), g - 4h + 4s = 0 (a1 = 0: the line is tangent to a = 0), s = 0,
     2h + s = 0, h = 0.
2. **Transport of the stage-10 obstruction (the core of I20).**
   - On the regular varieties near a0 = 0, the stage-10 obstruction is five functions (the X-derivatives of M25's
     level-5 constraints; the a0-symbolic export at L = 10 gives them). Expand them in a0 on the degenerating family
     and compare the leading and next orders with M63's F1..F5 on the cover (the line-to-jet dictionary is M64's,
     fact 892a2711; M63's functionals: fact f306189d). Predictions to test: the a0^0 part gives F1..F4 and one
     coordinate functional (X39's zero-strain limit, U11), and F5 (with Omega) appears at the next order as an
     a0-derivative or residue. Include the affine source, which X39 never had.
   - Does X39's jump (REVIEW verdict 13: limit image = zero-strain image on arbitrary 4-jets) survive on actual
     stage-9 jets? Is it an artefact of the jet frame's filtration (fixed levels <= L-4) that disappears in the line
     frame, where e(X) is analytic along a line solution? A clean explanation of U11 is a good outcome even if it
     decides nothing.
   - Does M25's strain pivot s a (and X39 `moving_audit.md` (11): the tilted transfer is proportional to a s) explain
     why the limit is strain-blind?
3. **Along actual line solutions (line frame).** The levels 1, 3 form a determined Fuchsian system at a = 0 (M27
   Lemma F handles only the symmetric family). Write its formal solutions with s0 != 0: indicial structure, the five
   free low data of M64 plus the dependent direction F, and the level-5 functions e(X) along them. Relate e'(X), X != 0,
   to the regular stage-10 obstruction of item 2, and say what "the five vanish at a = 0" forces at stages 11, 12
   (e''(0), level 7 at X^0; compare M64's counts 12, 12, 21).
4. **What (AX)(i) becomes.** Candidates (evaluate them, or find a better one; give each its case table and implication
   directions, K33):
   - closure form: "for some L, no sheet of the crossing cover with s0 != 0 lies in the jet closure of the regular
     invariant stage-L varieties" (implies (AX)(i)^an when a1 != 0; the case a1 = 0 and the case a = 0 along the line
     need their own argument). Is the stage-L closure condition a local leading-order system, in the spirit of M46's
     Lemma E at infinity, that is smaller than K63's elimination, or is it the same elimination?
   - indicial form: a condition on the Fuchsian data of item 3.
   - or the honest answer: it restates the common-zero problem of K71, and the exact place where it does.
5. **U9, U10, U11 (and U12 if it falls out).** What the degeneration says about 5h + 4s = 0, h = s and the zero-strain
   limit. Record unexplained observations for the ledger.
6. **The axis (optional).** Along the axis a = 0 persists and the invariant sector is left (M63 fact d23b8cb5: stage
   10 is the axis re-centring condition; M37 Lemma C). Only if items 1-4 suggest something new there.

Not in this lane: I24 (census of triples and quadruples of the five functions) and real-sign questions (lane M65
works on them); cluster runs; plane or line campaigns.

## What is known (pointers; read the files, this is a map)

- **Stage 10 at invariant crossing jets** (M63; facts d23b8cb5, 584ee5f0, f306189d; K28, K45, K71): rank 7, cokernel
  5, five explicit functionals (l5 with Omega / (2240 h s), Omega affine in the 3-jet: M63 `result.md` Sec. 5); no
  single one is a unit on the cover (census, CLAIM).
- **The frozen tower and the moving connection** (X39; facts eaaacfba, 7ba570a5, 97381efd; `moving_audit.md`):
  [Vb + (VA) t] is the intrinsic first prolongation; the regular symbol frame through a = 0; the jump at a = 0 on
  arbitrary 4-jets with the limit = the zero-strain image (CLAIM, U11); H(a) = H0 + u(a) ell on one family;
  `moving_audit.md` Sec. 8 lists the tests nobody ran (pool levels with the lower block, the affine source, an actual
  stage-9 solution). The regular-chart finite closure (Noetherian, non-effective; X39 REVIEW verdict 8).
- **The line frame** (M64; facts d3987f71, 892a2711; `result.md` Sec. 1, 6): gauge u = N/W, the T-D syzygy, the
  dictionary between line unknowns (a_n, ni_n, nr_n, s_n) and M63's fibre columns, the count model, the dependent
  direction F (remnant of the free function a(X) of the symmetric family).
- **The line system** (M25 `theorem.md` Sec. 2-6, fact 7a77245e): regular chart, 12-dimensional phase space, pivots
  s a, h a, h a^2; level 5 = five constraints; (P_G) at a generic line point (four parameters) at stage 11.
- **The Fuchsian point** (M27 `theorem.md` Sec. 1-3; K6): (E0), (1.1), Lemma F (j >= 2, universal indicial factors,
  the scripts `fx1`-`fx7`), Theorem A (uses (AX) on jets of analytic solutions).
- **The closure of the cover at infinity** (M46 `theorem.md` Lemma E, Prop. 5; fact 322e3b60): leading systems and
  embedded lengths; on h0 = s0 a sheet escapes to the cusp z5. The method is the closest model for item 1.
- **Engines.** M25's pointwise engine (`swarm/M25/pjet.py`, `pjet2.py`; a0 symbolic via `Eng2` with automatic guards:
  `prior/t1_export.py`, 77 s at stage 9, 8 conditions of about 3000-4400 terms); the crossing engine
  (`swarm/M25/slice.py` `setup` with a0 = 0); M31's qexp exports at the crossing and M64's `m64lib.py`, `dict.py`
  (line-to-jet dictionary); the M63 referee's jet engine (`swarm/M63/review/ref_engine.py`, `ref_stages.py`) and X39's
  `moving_triangular.py` (jet frame over Q(a)). Singular for local orderings (`ds`), `sat`, `lift`.

## What is wanted

- Answers to the question and sub-questions, at whatever depth they allow, with evidence words, in `NOTES.md` as you
  go and in `result.md` at the end.
- In `result.md`, the section "What this says about the structure", graded (proved / exact / CLAIM / heuristic). It
  answers: how the regular stage-9 and stage-10 varieties degenerate onto the crossing; whether the obstruction
  transports regularly and where F5 comes from; what U11, U10, U9 mean; what (AX)(i) (or (AX)(i)^an) becomes, and
  whether that form is smaller than K63's elimination.
- Suggestions: next routes, new ideas and unexplained regularities (candidates for the round's `IDEAS.md` and its
  ledger), other uses of your tools.

## What we learn

- **If it works.** A description of how the crossing cover sits in the closure of the regular line-chart varieties,
  and of the stage-10 obstruction as a regular (or explicitly singular) transport through a = 0: an explanation of U11
  (and perhaps U9, U10), and a re-statement of (AX)(i)^an as a local closure or indicial condition. If that condition
  is a leading-order system smaller than the common-zero elimination, it is a new route to Theorem 1.
- **If it fails.** Either the closure form is the same elimination (then say exactly why, as M63 and X39 did for their
  forms), or the transport is singular in a way that carries no information beyond F1..F5. Both are useful: they close
  I20 and say where the information that decides (i) sits.

## Standards

- Evidence words of `rules/COMMON.md`. One parameter point mod p is a CLAIM about that point; parameter samples never
  speak for all parameters (K20). Exact identities over Q with parameters symbolic where you claim them in general.
- A claim that would change a fact of the graph needs a second, independently written engine (for example the M63
  referee's jet engine against M25's line engine through M64's dictionary) or a hand proof a referee can follow (K57).
- Keep "explains" and "decides" apart, and "finite" and "analytic" apart. Give every reduction its case table and
  implication directions (K33).
- Tool pitfalls: `knowledge/INDEX.md` (msolve input forms: lint every input, `python -m qslib.msolve lint`; Singular
  reading errors; `pkill -f` / `pgrep -f` match their own command line; do not `from <module> import *` from another
  lane's file, K31). M25's engine writes into `swarm/M25/runs/` when run through its own drivers: use the copies in
  `prior/` (output into your directory or the session scratch).

## Limits and stop criterion

- **No cluster.** No plane or line campaigns, no F4 runs on CORE10 (K63, K70). A small elimination at one parameter
  point (a0 symbolic, (h0, g0, s0) fixed) is fine when it tests a structural claim; global saturations with a0
  symbolic did not fit in 3 GB: use leading-order systems and the Fuchsian division instead.
- Write only inside `swarm/X40/`. Logs `.txt`, nothing over 2 MB (big `.ms` exports go to the session scratch, not to
  git). One heavy process at a time on cores 4-7.
- **Stop** when the sub-questions are explored as far as you can take them, or when your context is nearly used. Then
  write `result.md` and sync with a final line.

## Required reading

- `PRIOR_ART.md` (this lane) and the scripts and logs in `prior/`.
- `knowledge/INDEX.md` and the entries K71, K28, K45, K7, K9, K27, K57, K63 in full; `knowledge/attempts.md`, section
  (AX)(i).
- Facts (`swarm/sw facts show <id>`): f306189d, d23b8cb5, 584ee5f0, eaaacfba, 7ba570a5, 97381efd, 892a2711, d3987f71,
  7a77245e, 73f54d5f, fc3ae9bc, 322e3b60, 80cae07b.
- `swarm/X39/moving_audit.md` (in full), `structure.md` Sec. 6-9, `result.md`, `REVIEW.md` verdicts 8-15.
- `swarm/M64/result.md` Sec. 0, 1, 6, 8-10.
- `swarm/M25/theorem.md` Sec. 2-6; `swarm/M27/theorem.md` Sec. 1-3; `swarm/M46/theorem.md` Sec. 2 (Lemma E) and 7
  (Prop. 5); `swarm/M63/result.md` Sec. 4-5.
- `rounds/R9/IDEAS.md` I20, U9-U12, U2.
