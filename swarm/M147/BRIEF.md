# M147: the composition (N) <= (T) at h_F != 0, as a short self-contained text

S2's follow-up 4 (`rounds/R17/N_proof_map/proof_map.pdf`, Sec. "Follow-ups", item 4, and Sec. 5, "Simplifications",
item 2; `rounds/R17/N_proof_map/FOLLOWUPS.md`, S2-4). The round's aim, agreed with the user, is a proof of (N)
[2f15dd88] that is understandable, simpler and ready to formalize. Today the top layer of that proof is M142's nine
steps ([aaa52484], `swarm/M142/`). It is a pointer argument spread over an audit and its review. Nobody has written
it as a text a mathematician could read from start to end.

## The problem

**1. Write the proof of (N) from (T) at h_F != 0 [a282cf5c] as one self-contained text of about 5 pages.** It has
three parts:
- the **field step**: from a pair (B, u) to a real solution of every level on an arc;
- the **trichotomy**: on an arc with Q != 0, the Zariski closure S of the orbit in the fixed-w_0 quotient chart;
- the **endgame**: constant data on a closed axis.

The text proves everything except a short list of cited results. Each cited result is quoted with its exact
hypotheses, and the text checks them where it uses it. The citations the problem names are:
- M24 Lemma N (a), (b);
- M126 Theorem 3 (a), (b), Lemmas 4.1, 4.2 and 6.1;
- (T) at h_F != 0 in the graph's rows form;
- [c398917b], [90f798f4], and [5c076437] or [8af2d63b];
- the hierarchy rows [64f35a61], [c0286807].

You may change this list if the proof gets shorter or uses less. Say why.

**2. Decide the three prunings S2 proposes,** each with a reason that a referee can check:
- (a) Is step s6 needed (M142 step 6: the slope guard and the profile recovery of [d5aef20e])?
- (b) Is [c398917b] needed only at h_F != 0?
- (c) Should X73's one-slope theorem (`swarm/X73/one_slope.md`, filed today as evidence of [d5aef20e]) become its
  own graph fact?

**3. The stronger form, if it costs nothing.** M143 and M144 found that M142's chain uses definiteness only twice:
for W != 0 (step 1) and for the sign of h_F (step 2). Their result:
- A real QS vacuum pair along a closed axis with W != 0 and h_F != 0 has u Killing.
- Its axis is a circle, and h_F > 0.
- (N) follows, because an elliptic axis has W != 0 (Lemma N (a)) and h_F < 0.

State the theorem in this form if it adds no more than a few lines, and name what it leaves open.

## What is known

**The composition and its corrections.**
- M142's nine steps are in `swarm/M142/result.md` ("The composed argument") and in `swarm/M142/REVIEW.md` ("The
  hypotheses and the nine steps"). The review grades every step ACCEPTED and re-derives steps 1, 2 and 9 in more
  detail.
- The same review lists corrections to the audit's text in "Errors, grades and implications" (first two items):
  - W is constant on Gamma because div u = 0. This is not in Lemma N (a), (b).
  - M24 and M126 use opposite flux signs.
  - Write "real A and Im z > 0", not "real z".
  - There are thirteen profile constants plus w_0, not twelve.

**The chart, the field and the eight rows** (X88 `proof.md` Sec. 1 and the table in Sec. 2).
- Positions are t = 1/(K Kb), c = Q Kb/K, d = Qb K/Kb. Velocities are a = g/K, u = Q'/Q, v = Qb'/Qb, and
  eta = (r_2 - s_2)/2 with r_j = Q^(j)/Q, s_j = Qb^(j)/Qb. Put delta = w_0/(2i).
- The field D comes from level 2 and two raw rows, C3 and W11. Its pivots are 16cd/t and 32cd, which are units on
  t c d != 0.
- The eight fixed-profile rows are 6 H_03 = Xi_4 - h_FFF and the seven level-5 rows.
- X88 REVIEW verdict 7 grades this derivation exact: it agrees coefficientwise with M126/X64's flow
  (`swarm/X88/crosscheck.txt`). So the composition can define D directly from the raw rows. M126 Prop. 7.1
  [7f4c1a9f] would then be needed only as an equivalent statement. Your choice.

**(T) at h_F != 0** ([a282cf5c], graph statement):
- **Statement.** Fix all complex profile values with w_0 h_F != 0. Then no irreducible D-invariant S with
  dim S >= 2 lies in t c d != 0 such that the eight rows hold in C(S) and D != 0 on C(S).
- **No dilation in the composition.** The statement uses the unnormalized constants. The dilation to delta = 1
  happens inside (T)'s proofs (M142 REVIEW, Link 4), so the composition needs no sign discussion.
- **Where s6 sits today.** The fact's "Uses" include [d5aef20e] and [90f798f4]. Some nodes are phrased with "Phi
  constant": the root of X83 (`swarm/X83/tree.md`, "Root and grades") and the statement of [0e11e0c0]. M142 REVIEW
  ("The sign and the precise statement of (T)") passes from the rows to the Phi form by two results:
  - the one-slope theorem, which puts S on the guard Da Db != 0 generically;
  - the recovery of [d5aef20e].
- **Where the proofs work.** The proofs of the surface half work on rows: X84 `slope_projection.md`,
  `algebraic_centre.md` ("The limiting field" uses the one-slope theorem), X83 `wall.md`.

**The first test** (this brief, internally checked). Script and transcript: `swarm/M147/brief/first_test.py`,
`first_test.txt`; run with `SW_MEM_GB=1 swarm/sw run M147 swarm/M147/brief/first_test.py`, under 2 s.
- It reruns X88's raw-row engine. The output is identical to `swarm/X88/raw.txt`.
- It asserts that the field D and all eight rows are Laurent polynomials, with only t, c, d inverted. So the closure
  of a germ orbit with K Kb Q Qb != 0 satisfies the eight rows with no slope guard. **The composition needs neither
  the guard nor the recovery of s6.** Whether (T) needs them internally is the open part of pruning (a).
- It runs M142's interface check, which never ran before (the runner rejected its agent ID). The flux convention
  holds. The level-2 identity omega a' + 2 omega tau/kappa^2 = omega^2 |z|^2 - h_F holds, with Im z = 1/kappa^2.
  With a' = 0 and tau = 0 (a closed curve of constant curvature and torsion) this gives
  h_F = omega^2 |z|^2 > 0. That is the stronger form's last line; M126 Cor. 3.1 states it in its non-elliptic
  clause.

**The stronger form.** These are the sources for its extra steps:
- **Closed form:** M144 REVIEW verdict 3. Steps 1-3 run without definiteness when W != 0 is assumed.
- **Local form (arcs, a screw motion, both signs):** M143 REVIEW verdict 2, through [38754102] and Lemma 6.1 (ii).
- **Q = Qb = 0 at every sign:** [8af2d63b]. [5c076437] covers only elliptic axes.
- **A Killing witness with a closed orbit is a rotation:** M24 `theorem.md` Lemma K.
- **What stays open for closed axes:**
  - W != 0 with h_F = 0. This is (D), M144 REVIEW verdict 5; it would follow from (T) at h_F = 0 [30ee138c].
  - W = 0 on the axis.

**Pruning (b).**
- **What the text needs.** X75 `alt1.md` opens with "first suppose h_F != 0". The proofs `alt2.md` and `alt3.md`
  keep h_F free. The h_F = 0 branch is X75 `alt1_zero.md`, `alt1_half.md`, `alt1_rone.md` and M137 `b_proof.md`.
  S2 estimates it at about 300 lines.
- **What the graph keeps.** M144 REVIEW verdict 5 uses [c398917b] at h_F = 0 to derive (D). So the branch may be
  dropped from the text, not from the graph.

## What is wanted

Files in `swarm/M147/`:
- `composition.tex` and its `composition.pdf`. Commit no build files.
- `result.md`:
  - the decisions (a)-(c), each with its evidence;
  - the list of cited results, each with its exact hypotheses and where the text checks them;
  - the dependency set of (N) after the prunings, compared with M142's;
  - proposed graph changes, in graph style;
  - anything in M142, its review or the graph that the text corrects.
- `NOTES.md`, as `rules/LANE.md` asks.

**If it works.** (N) has a short readable top layer whose inputs are exactly listed. This is the first piece of
S2-6 (formalization scoping), and it fixes which facts the composition really uses. The mathematics does not
change. If the text is right, a counterexample to (N) could still live only in an error inside (T)'s case tree or
in the level-5 rows. M146, M145 and X89 work on those. In the stronger form, the closed axes still open are those
with W != 0 and h_F = 0 ((D)) and those with W = 0.

**If it fails.** A failed step means the ACCEPTED composition has a gap. That would be an important result: report
it first, with its exact place. A pruning that fails tells us which input carries more than S2 thought.

The route and the structure of the text are yours. A shorter route is welcome. For example, if t is nonconstant on
the orbit, it may be enough to split dim S = 1 against dim S >= 2, with no separate point case. Do not re-referee
the nodes of (T) or the rows. Decide pruning (a) inside (T) from the statements and the roots of the nodes it
names. If that does not decide it, state the exact question that remains.

## Setup

- In the repository. Claude Opus, effort xhigh. A reading and writing lane.
- Time limit 2 h, from 2026-12-06 21:48 (orchestrator, at launch).
- Cores 14-15 (`swarm/.state/M147.cores`), shared with other reading agents; memory 1 GB.
- Run anything through `swarm/sw run M147 ...`. LaTeX: `latexmk -pdf`.
- The cluster is available. It is not expected to be needed.

## Reading

- `rules/LANE.md`, `rules/COMMON.md`.
- `swarm/M142/result.md`, "The composed argument"; `swarm/M142/REVIEW.md`, "The hypotheses and the nine steps",
  "The sign and the precise statement of (T)", and the first two items of "Errors, grades and implications".
- `swarm/M24/theorem.md` Sec. 3b (Lemma N, Lemma K).
- `swarm/M126/lane/result.md`:
  - Sec. 1 (l. 126-151);
  - Sec. 4.1-4.2 with Lemmas 4.1, 4.2, Theorem 3 and Corollary 3.1 (l. 284-411);
  - Lemma 6.1 (l. 519-550).
- `swarm/X88/proof.md` Sec. 1 and the table in Sec. 2.
- Graph: [2f15dd88], [aaa52484], [a282cf5c], [38754102], [c398917b], [90f798f4], [5c076437], [8af2d63b],
  [d5aef20e], [9a2c8571] (`swarm/sw facts show <id>`).
- `swarm/M144/REVIEW.md` verdicts 3 and 5; `swarm/M143/REVIEW.md` verdict 2.
- For pruning (a): `swarm/X73/one_slope.md` (head), `swarm/X83/tree.md` ("Root and grades"), X84
  `slope_projection.md` and `algebraic_centre.md` (heads).
