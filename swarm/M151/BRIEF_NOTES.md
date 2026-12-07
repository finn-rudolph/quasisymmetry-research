Last updated 2026-12-06 23:15 by the brief writer of M151 (Claude Opus 5.5)

# M151: brief notes

**The problem as agreed.** R17 `FOLLOWUPS.md` S2-8: a literature lane for the nodes of (N) [2f15dd88] that S2 flags
as possibly known. It replaces the independent M150, which the user stopped at 22:52 because the lane needs the
proofs' methods. The statement is `statements/N_proof_nodes.md`, written by M150's brief writer and reused unchanged.

**Closest earlier work.**
- **M150** (stopped after about 7 minutes; its status line had reached only "reading brief"). Its brief and notes
  are `swarm/M150/BRIEF.md` and `swarm/M150/BRIEF_NOTES.md`. Its partial notes go into `swarm/M150/lane/`, which
  did not exist yet at 23:15.
- **M126 REVIEW** (l. 311-329): level 2 is the $\sigma$ equation (Landreman-Sengupta 2018, (5.68)-(5.71)).
- **Round 3, M23 and X28:** the hierarchy in Garren-Boozer form. M23 Theorem 2 gives $Q_2$.
- **M126 REVIEW** (l. 399-408): only a structural correspondence between $\mathcal C_3$ and $Q_2$. No identity
  check exists. This brief names it as the in-project route for group 4.
- Graph and R17 reviews: no other literature work.

**What is new.** Nothing mathematical. Against M150, the lane now checks hypotheses against the proofs themselves.

**First test.** None was needed beyond checking the pointers. The script is `brief/check_pointers.sh` and its
transcript is `brief/check_pointers.txt`.
- Every path, graph id and line range named in the brief exists.
- `swarm/M150/lane/` is not yet collected. The brief says "once they are collected".

M150's brief writer had already checked the statement against the files (`swarm/M150/brief/*.txt`).

**Likely failure point.** Groups 1-3, the core, the curves and the surfaces. The general criteria are stated in
three forms that do not fit:
- for generic parameters;
- for weight-homogeneous systems at fixed parameters;
- for a whole D-variety (strong minimality).

(T\*) concerns invariant subvarieties inside a subvariety $Z$ that is not invariant, at every value of the
constants, and the system is weight-homogeneous only when the constants carry weights too. Expect RELATED or PART
verdicts there.

Effective prolongation bounds would give a REPLACE in principle. At 14 symbolic constants and rows of 990-2417 terms,
the computation is probably out of reach.

Concrete CITE verdicts are likely only in groups 4-5. $\mathcal C_3$ against the published second order may end
with a dictionary but no completed check: the dictionary between the two formulations (Boozer coordinates with
$|\mathbf B|$ prescribed; the Bishop-frame potential with the profile $h,w$) is the real work.

**Recommendation: launch** (Claude Opus, xhigh, 3 h, cores 14-15 shared, 1 GB). It is cheap: reading only, with no
heavy runs. What the brief changed against M150's brief, and why:
1. **In the repository; the proofs are read, not summarized.** The brief points to the statement and to the node
   table of `proof_map.tex` (files and lines per node) instead of restating them. Each verdict must name the step of
   our proof against which a hypothesis was checked, and which lines a REPLACE would remove. M150's one-line proof
   shapes are dropped.
2. **Priorities follow the current shape of the proof.**
   - Curves and surfaces are promoted to groups 2-3: X89 does not touch them, and they are now the heaviest part.
   - The threefold leaves and X88's (IV) are demoted to "only if time remains": X89 would make them moot.
   - The $\mathcal C_3$ comparison is now an outside check, not a repair, because M145 is ACCEPTED with two engines.
   - The field step is a short item, because M147 proves it in ten lines.
3. **Group 0 is new: is (N) itself in print** (2019-2026)? M150's brief did not ask. It is the cheapest search and
   the most decisive for the round.
4. **Group 4 gets the in-project bridge:** $\mathcal C_3$, then M23's $Q_2$ (X28's Garren-Boozer recurrence), then
   the published equations. M126 REVIEW recorded only a correspondence between them.
5. **Group 1 names effective prolongation bounds** (differential Nullstellensatz, bounds for elimination) as the
   concrete form of "finitely many prolongations".
6. **Two links to running lanes.** A status line for M146 if a theorem closes a curve or surface case. A note that
   (P3.2) is the only use of $h_F\neq0$: a criterion that does not need it bears on (T) at $h_F=0$ [30ee138c].
7. **Model:** Claude Opus (the user's change; the setup had said Fable).

**Also changed.** `statements/N_proof_nodes.dictionary.md`, two stale words:
- M147 "CLAIM, referee running" is now "ACCEPTED";
- the lane is now "M150, then M151".

**At launch.** Nothing to stage. The lane needs web search and web fetch.
