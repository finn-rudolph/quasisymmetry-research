Last updated 2026-12-06 by the brief writer of M150 (Claude Opus 5.5)

# M150: brief notes

Problem as agreed (R17 `FOLLOWUPS.md` S2-8; `rounds/R17/N_proof_map/proof_map.tex`, Follow-ups item 8 and
"Possibly in the literature"): a literature reading lane for the nodes of (N) [2f15dd88] that S2 flags as possibly
known. Statement: `statements/N_proof_nodes.md` (new), dictionary next to it; the brief contains it verbatim.

**Closest earlier work.** No literature lane so far (briefs, graph and R17 reviews searched for Painlevé,
Kovalevskaya, Yoshida, Darboux, Brunella, Nagloo, Garren). What exists:
- S2's list of suspicions (proof_map.tex Sec. 5, "not searched").
- M126 REVIEW (verdicts on "The loop identity"): (L1) contains the sigma equation of Garren-Boozer and
  Landreman-Sengupta; the plain mean is in Landreman-Sengupta 2018 at tau = 0; (S4.1) not found in print. C3 was
  never compared with the literature; levels <= 4 are confirmed term by term by an independent in-project derivation.
- [5b666e97] (M23, X28): the third order as a 7-number flow in Garren-Boozer form (in-project).

**What is new.** Nothing mathematical. The statement file gathers the node statements in one self-contained text
(reusable for S2-6, formalization scoping). One precision found while checking it: [d5aef20e]'s "the seven level-5
rows are consistent where Da Db != 0" holds on the 7-dimensional chart only together with R_0 = 0
(h_FFF = Xi_4(P)); at random h_FFF the augmented rank is 6 (`brief/consistency_check.txt`). Not an error (in the
9-dimensional setting level 4 gives Xi_4 = h_FFF), but the fact's wording could say so.

**First test.**
1. What the lane gets, exact (transcripts in `brief/`): the printed sextupole relation and C3 = Y + Ybar + Z equal
   the source files (`check_printed`); C3 vanishes identically on the chart with the attached A, all constants
   symbolic (`check_c3`), so Sections 3 and 4 agree; the weights (R2) hold for D and all eight rows (`weights`);
   (R4)'s rank 3 + [Da != 0] + [Db != 0] and consistency at R_0 = 0 (`rank_check`, `consistency_check`); both
   loaders self-check after staging (`stage.sh` into the scratchpad).
2. Literature probe (three web searches, about 10 minutes): material exists in each direction. Landreman-Sengupta
   2019 (attached source) writes the O(r^2) system with B20 relaxed (eq. `X20` gives B20) and says exact constancy of
   B20 is not proved possible: so C3 has a concrete published counterpart to compare with. Llibre-Valls (Regul.
   Chaotic Dyn. 2017; from the search summary, not read) relate Darboux polynomials of weight-homogeneous systems
   to Kovalevskaya exponents;
   Freitag-Jaoui-Moosa (nmdeg <= 2, J. Math. Log.) and Jaoui (density of strongly minimal vector fields, 2023) treat
   absence of invariant subvarieties. Whether any applies is the lane's question; the probe does not decide it.

**Likely failure point.** Groups 1-2 (the core). The general criteria are stated for generic parameters, for
weight-homogeneous systems at fixed parameters, or for the whole D-variety (strong minimality: no proper invariant
subvarieties at all), while (T*) concerns invariant subvarieties inside a non-invariant subvariety Z, at every
parameter value, with weight-homogeneity only when the constants are weighted. Expect RELATED or PART verdicts for
the core and concrete CITE verdicts mainly in groups 4-5 (classical endgame, the field step, the second-order
near-axis system). The C3 comparison needs a dictionary between Boozer-coordinate expansions with prescribed |B| and
the Bishop-frame potential expansion; it may end with the dictionary and no completed check.

**Recommendation: launch** (Fable, xhigh, 3 h, cores 14-15 shared, 1 GB; low priority, cheap: reading only, no
heavy runs). What the brief changed against the problem as given, and why:
- It includes, besides the four groups of the setup, the field step and the endgame (group 5, 10 minutes): S2's
  literature section lists them.
- "Withhold the proofs": kept, except one-line shapes of the existing proofs where S2's flag is itself about the
  method ((P2.1)-(P2.3), (P3), (P4): Euler operator with the irrational cubic, rational first integral, local
  analysis by places). Without them the lane cannot judge Yoshida- or Darboux-type theorems. Likewise the type-(ii)
  Kovalevskaya exponents and the weights (R2) are given as facts about the system.
- It adds equivalent forms of (T*) ((a) analytic solutions, (b) radical of the prolonged ideal) and the
  rational-functions form (R4), so that criteria phrased in those terms can be matched.
- The threefold leaves (P2.1)-(P2.4) are stated but may become moot if X89's referee accepts it; the orchestrator
  can then tell the lane through `INBOX.md` to skip them.

**At launch.** Create the lane directory as usual, then run `swarm/M150/brief/stage.sh ~/Code/lanes/M150` from the
repository root (copies `rows/` from M146 without the provenance comments, `source_rows/`, three references into
`refs/`; runs both loaders' self-checks). The lane needs web search and web fetch.

**Rule.** `rules/INDEPENDENT_LANE.md` ("Prove rigorously. Write result.md: what you proved") has no variant for a
reading lane; the brief overrides it in one sentence. If reading lanes recur, a line in that rule would help.
