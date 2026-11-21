Last updated 2026-11-21 14:00 by the brief writer of X39 (Claude Opus 5.5)

# X39: the obstruction tower at the crossing: derivatives along the axis and the symmetry line, and whether it closes (I1, I15)

You are lane X39 (Codex). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Model: Astra (`gpt-6-astra`, effort ultra). Cores 4-7 (`swarm/.state/X39.cores`), 3 GB (`SW_MEM_GB` up to 6 for one
run). Kind: **exploration lane**. There is no required result. `result.md` records what you tried, what you observed
and what you suggest, with evidence words, and has a section **"What this says about the structure"**.

The aim, in the user's words: "not to forcefully prove some rigorous statement, but to understand the structure of
the problem". The user has said that exploring the ideas of `rounds/R9/IDEAS.md` is worth more now than further mod-p
or plane computations, which do not settle a statement in full strength.

Read `PRIOR_ART.md` first. Its first test changed the question, and this brief is built on its numbers.

## Working style

- Think as long as the problem needs; there is no fixed time limit.
- Create `NOTES.md` at once and keep a status line at its top. Write your ideas and results into it as they come,
  each idea with your reasons for and against it, each computation with its file. A successor must be able to continue
  from `MISSION.md` and `NOTES.md` alone.
- Run `swarm/sw sync X39 <TAG> "<one line>"` after each notable idea or result.
- Leave room for your own structural ideas. The sub-questions below are a map, not a checklist. Follow a better lead
  when you see one, and say why in `NOTES.md`.

## The question

The question as agreed by the orchestrator and the user:
- Is the stage-10 obstruction at invariant crossing jets (and the obstruction at each stage) a derivative of
  lower-stage conditions, along the axis or along the symmetry line?
- Do the essential conditions close up as a finite system of ODEs, along the axis or along the line, in finitely many
  functions? Or does each stage add new functions, and why?
- If they close, (AX)(i) (fact 73f54d5f, the finite input of Theorem 1) becomes a statement about that system, which
  might be provable for all parameters at once, possibly over R. Say what that statement would be.
- Side question, if it comes naturally: I3, the tangent cone along the symmetric family.

The prior-art check sharpened the question as follows (`PRIOR_ART.md`, "Cheapest decisive first test").
- **Closure of the unknowns is known.**
  - Along the line the unknowns close. M25 (fact 7a77245e): four line functions (k, h, a, g); levels 1 and 3 are
    evolution equations; each level n >= 5 adds n constraints.
  - Along the axis they do not. M37 Remark C.2 counts n + 2 new functions at order n (heuristic count), and M25's
    pivot vanishes when B0 is tangent to the curve.
  - So the live question is closure of the OBSTRUCTIONS.
- **What the first test measured** (exact over Q at random rational points; identities over Q for l1-l4):
  - Notation: K^(L) is M63's stage-L obstruction space at an invariant crossing jet, the left kernel of the five
    fibre columns on the z-type rows of Phi_(L-4).
  - (a) Along the symmetry line, 4 of the 5 stage-10 functionals are exactly the stage-9 ones composed with d_x
    (l_i^(10) = l_i^(9) o d_x). The fifth, the one with the jet-dependent coefficient Omega, is not: its pull-back
    fails on the column of X0. At s = 0 all five transfer.
  - (b) At h g s != 0 there is no invariant obstruction at stages 6-8. So I15's low-order reading (a'(0), a'''(0) as
    stage-6 and stage-8 functions; "C_1 = 0 is the axis lemma") is false.
  - (c) Through stage 15, every obstruction functional of stages 11-15 lies in the span of lifts of lower ones by d_x,
    d_xx, d_yy, d_yz and d_zz. The only new generators are the 5 of stage 9 and 1 of stage 10 (at s = 0: 5 at stage 9
    and 1 at stage 11).
  - (d) At every step the axis lifts (d_zz, d_yz) transfer everything. The line lift (d_x) and d_yy lose exactly one
    dimension.

Sub-questions (a map; your own ideas take precedence):
1. **Generation.**
   - Prove or refute, for all stages L >= 11 and all invariant crossing jets with h g s != 0: K^(L) is spanned by
     translation-derivative lifts of K^(9) and of one new stage-10 functional. Do the same for the s = 0 stratum, with
     its new generator at stage 11.
   - Find a minimal generating set, a hand reason, and the meaning of the generators.
   - Possible hand reasons: M63's leading terms, which are constant-coefficient operators on harmonic data and the
     same at every stage (fact 584ee5f0); a finitely generated annihilator of a constant-coefficient image; formal
     integrability in the sense of Cartan-Kuranishi. Possible meanings: the level-5 line constraints of M25; the
     z-free conditions of the odd sector (M63's H2).
   - If generation fails at some stage, say where and why: that is the answer to "each stage adds new functions".
2. **Line against axis.**
   - Explain why exactly one functional is lost along d_x at each step and none along d_zz and d_yz. Why it is the
     Omega functional, tied to the persistent direction X0 (F8 of U7). Why it is not lost at s = 0.
   - Relate the d_x-lifts to M32 Lemma 5 with d = e_x (the re-centring along the line) and to M25's line flow. Relate
     the d_z-lifts to M63's H2, where the axis re-centring meets the odd linearised system.
   - Answer the orchestrator's question plainly: which stage-10 conditions are derivatives along which direction, of
     what.
3. **What (AX)(i) becomes, and whether that helps.** Two candidate forms (evaluate them, or find a better one):
   - (T, tangency) At no point of the stage-9 cover with s != 0 is the x-translation tangent to {f_1 = ... = f_4 = 0},
     with the new stage-10 function also vanishing. The f_i are the stage-9 obstruction functions.
   - (F, Fuchsian) Every formal solution of M25's evolution system (L13) at the Fuchsian point a = 0 (M27 Lemma F)
     that satisfies the level-5 constraints to the order that stage 10 sees has s(0) = 0. This is Lemma F at j = 0, 1
     with level 5, the nonlinear form of I3.
   - For each form: is it equivalent to (AX)(i) (directions, case table, exceptional strata; K33)? Is it provable for
     all parameters at once, and over R? For example by first integrals (M37 Lemma C, Prop. F), by an invariant-set
     iteration (M37 T.4), by indicial or resonance structure, or by a sign or Lyapunov argument. Or does it only
     restate the elimination of K63/K71? If it only restates it, say exactly why, as M63 did for the functionals.
4. **Why stage 10 decides** (U2, K7, `rounds/R10/IDEAS.md` I8), if (1)-(2) bear on it.
   - Does "no new generator after stage 10 (11 at s = 0)" explain why stage-9 failures at exceptional parameters are
     repaired at stage 10 and never later?
   - What happens to the generators on the exceptional strata: h = 0, Omega_0 = 0, 2h + s = 0, and the Fuchsian
     coefficients 16h + g, 8h + g of M27 Lemma F?
   - Lane M64 (Fable, in parallel) builds a count model for U2 and a dictionary between M31's line unknowns and M63's
     jet directions (`swarm/M64/NOTES.md`): read it now and then; do not duplicate it.
5. **Side question (I3).** The tangent cone at s0 = 0 (`rounds/R8/panel/answer_opus.md` Sec. 5), only if it falls out
   of (3).

## What is known (pointers; read the files, this is a map)

- **Stage 10 at invariant crossing jets** (M63; facts d23b8cb5, 584ee5f0, f306189d; K28, K45, K71).
  - Twelve invariant conditions. The three z-free ones are met by the level-9 kernel. The nine z-type ones are
    M(y) xi(y), the odd linearised stage-9 system applied to the axis re-centring vector.
  - The five fibre directions G, SH, SB, K (level 8) and X0 (level 7) reach only z^1-z^3, with pivots 2688 s,
    2688 (2h+s), -336 g, 1680 h, 2240 h s. (2h+s) G - s SH is invisible. Rank 4, cokernel 5.
  - The five functionals l1..l5 are explicit (l5 carries Omega/(2240 h s)), and so are the four stage-9 functionals
    (M63 `NOTES.md` item 12). The same pattern holds at stages 9 and 11.
  - No single functional is a unit on the 536-sheet cover (census, CLAIM). Naming them does not decide (i) (K71).
- **The line system** (M25 `theorem.md` Prop. 2, Count, Prop. 4-5, Sec. 6).
  - Four real line functions, determined higher coefficients (Lemma S'). The principal ODE (E1); level 3 = (E2)-(E4)
    with pivots s a, h a. Constraints at levels 5, 7, ... .
  - The crossing is a = 0, where those pivots vanish to first order. M27 Lemma F handles the induction j >= 2 with
    universal indicial factors; (AX) is j = 0, 1 at stage 10 (M27 Theorem A, Remarks 2-3; K6).
  - M31's (AX) exports are the Cartesian Taylor coefficients T[a,b,c], D[a,b,c] at the crossing
    (`swarm/M31/runs/i3_L10.json`). CORE10's rows core[8], core[5], core[9], core[6], core[17] correspond to M63's
    functionals (fact c6e4bc52, CLAIM).
- **Re-centring.** M32 `theorem.md` Lemma 5: any direction d, proved. M37 Prop. T and T.4, and Prop. F (first
  integrals). M40 Theorem 2 (v in Pi), with (R_A) failing at (1, 3, 39) mod 53 (K28).
- **The axis.** M37 Lemma H (the curve z(l) and the constants W, d), Lemma C (all (F, G)-derivatives of H, W and psi
  are constant along an axis; the constant-coefficient hierarchy and the count of Remark C.2).
  Garren-Boozer: `refs/near_axis_quasisymmetry.tex` l. 111, 129, 1595.
- **M18 Lemma 1** (K27). Stage-L solvability on Z_(L-1) is Phi_(L-4) = 0, where Phi_k = [Delta(u.grad|grad chi|^2)]_k.
  Remark 2 gives the transfer from the 2-jet.
- **The first test** of this brief: `prior/p1_line_derivative.py` (7 s; usage in its docstring), logs
  `prior/p1_line_derivative.txt` and `prior/p1_stages6to9.txt`. It is built on the M63 referee's engine
  `swarm/M63/review/ref_stages.py` (python-flint over Q; 3-jet and 4-jet symbolic; 2-5 s per stage). Extending it
  (other operators, symbolic left kernels, the odd sector of I16, more strata) costs seconds.

## What is wanted

- Answers to the question and sub-questions, at whatever depth they allow, with the evidence for each, in `NOTES.md`
  as you go and in `result.md` at the end.
- In `result.md`, the section "What this says about the structure", graded (proved / exact / CLAIM / heuristic). It
  answers:
  - which obstructions are derivatives of which, along which motion;
  - whether the tower closes, and with how many generators;
  - what (AX)(i) becomes, and whether that form is provable for all parameters;
  - what remains.
- Suggestions: next routes, new ideas and unexplained regularities (candidates for `rounds/R9/IDEAS.md` and its
  ledger), and other uses of your tools.

## What we learn

- **If it works.** A description of the whole obstruction tower at the crossing by a few generators and two natural
  motions, the line and the axis: an answer to I1 and I15 and possibly to U2 (R10 I8). (AX)(i) would be restated as a
  tangency or Fuchsian statement. If that statement admits a dynamical, first-integral or indicial argument, it is a
  route to (i) in full strength, the bottleneck of Theorem 1.
- **If it fails.** Two ways:
  - Generation breaks at a higher stage. Then each stage adds genuinely new obstructions, and the reason says why
    (AX) needs stage 10 and no finite ODE closure exists.
  - Generation holds but the reformulated statement is as hard as the elimination. Then that is the structural reason
    why naming the structure does not decide (i) (as K71), recorded with its scope.
  Both are useful outcomes.

## Standards

- Evidence words of `rules/COMMON.md`.
  - Random-point exact linear algebra is CLAIM ("exact at k random rational points"); it is not an identity.
  - Identities: over Q with the parameters and the jet symbolic (python-flint, as in the referee's engines).
  - Hand proofs: written in `NOTES.md` / `result.md`.
- A claim that would change a fact of the graph, for example a statement about all stages or all jets, needs a second,
  independently written engine (M63's `e7_indep.py` / `e8_indep3.py` sympy engine, or M40's engine), or a hand proof
  that a referee can follow (K57).
- Keep "explains" and "decides" apart. Give every reduction its case table and implication directions (K33).
- Tool pitfalls: `knowledge/INDEX.md`. Do not `from <module> import *` from another lane's file (K31). Do not
  `pkill -f`.

## Limits and stop criterion

- **No cluster.** No mod-p eliminations on planes or lines, no F4 campaigns. They are not what the user wants now
  (K63, K70). A small elimination is fine if it tests a structural claim.
- Write only inside `swarm/X39/`. Logs `.txt`, nothing over 2 MB. One heavy process at a time on cores 4-7.
- **Stop** when the sub-questions are explored as far as you can take them, or when your context is nearly used.
  Then write `result.md` and sync with a final line.
