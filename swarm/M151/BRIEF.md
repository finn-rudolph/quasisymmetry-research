# M151: what the literature has for the nodes of the proof of (N)

This is S2's follow-up 8 (`rounds/R17/N_proof_map/proof_map.tex`: Sec. 6 item 8, and Sec. 5 "Possibly in the
literature", l. 355-377; `rounds/R17/N_proof_map/FOLLOWUPS.md`, S2-8). The round's aim, agreed with the user, is a
proof of (N) [2f15dd88] that is understandable, simpler and ready to formalize. M150 ran this as an independent lane.
The user stopped it because a literature lane has to read the proofs' methods to check a theorem's hypotheses.
M151 does the same job in the repository.

## The problem

This is a reading and search lane. You are not asked for new proofs. For the nodes of the proof of (N), find what
the published literature has: journals, books, arXiv. Give one verdict per node or group of nodes:
- **CITE**: a published theorem implies the node as stated. Give the theorem and check each of its hypotheses here.
- **PART**: a published theorem implies a part or a special case. Say which part.
- **REPLACE**: a general theorem would replace the existing proof of a node, or of a group of nodes (for example a
  whole case distinction), if some conditions hold. State the conditions exactly. For each one, say whether it holds,
  fails, or which check would decide it. Name the files and lines of our proof that the theorem would replace.
- **RELATED**: close, but it does not apply. Say which hypothesis fails, and at which step of our proof.
- **NONE**: nothing found. Give the search terms and the sources you looked at.

**What is new against M150.** Check every hypothesis of a candidate theorem against the node's real statement (its
graph fact) and against its proof (the files below), not against a summary.

**Exceptional sets.** (T) must hold at every complex value of the constants with $w_0h_F\neq0$. The dilation that
sets $\delta=1$ sends the physical $h_F<0$ to positive or non-real values (M142 REVIEW, Link 4). So a theorem for
generic constants helps only if its exceptional set is explicit.

**References.** For every reference give:
- authors, title, journal or book, year, arXiv number or DOI;
- the number of the theorem or equation you use;
- how you read it: the full text, a part of it, or only the abstract or a secondary source.

Do not attribute a result to a paper whose statement you have not seen.

**Checks and urgent findings.** Short computations that check a hypothesis are welcome. Mark them as yours and run
them through `swarm/sw run M151`. If a node looks false, or contradicts a published result, put `URGENT:` and one
line on it into your status line at once.

## What is known

**The statements.**
- `statements/N_proof_nodes.md` states every node, self-contained: (N), the field step (F1)-(F3), the levels
  (L1)-(L6), the reduced system (R1)-(R5), the core (T\*) and its parts (P1)-(P5).
- Its dictionary, `statements/N_proof_nodes.dictionary.md`, maps each statement to its graph fact and its source.
- The files it calls "attached" are in the repository:
  - `rows/` is `swarm/M146/attach/rows/`;
  - `source_rows/` is `swarm/M150/attach/source_rows/`.

**Where each proof is.** `proof_map.tex` Sec. 3, "The nodes" (l. 235-273), column "Where" gives, for each node:
- the files and line ranges of its proof;
- the review verdicts;
- its size and kind (hand or computer).

For a graph fact, run `swarm/sw facts show <id>`.

**The current shape of the proof.** It decides what to search first.
- **Composition:** `swarm/M147/composition.tex`, ACCEPTED.
  - It proves the field step in about ten lines.
  - Its endgame uses only (L1) and one classical fact: a closed curve with constant curvature and torsion has
    $\tau=0$.
  - Its cited results are (C1)-(C7), in Sec. 1.
- **Hierarchy:** `swarm/M145/hierarchy.md`, ACCEPTED. It derives levels 2-5 from the PDE, and the rows now have two
  symbolic derivations. A comparison with the literature would therefore be the first check from outside the
  project. It would not repair anything.
- **Threefolds:** X89 (`swarm/X89/result.md`, `proof.md`) proves $N=0$ at every profile, ACCEPTED (exact) by its
  referee (`swarm/X89/REVIEW.md`; orchestrator, at launch).
  - Together with dominance [5d4db2d5], this replaces the threefold leaves (P2.1)-(P2.4) and the degree bound
    of (P1).
  - M148 (running) looks for a geometric proof of dominance.
- **Curves and surfaces:** unchanged, and now the heaviest part, about 1450 lines (`proof_map.tex` Sec. 5,
  "Simplifications", item 3).
  M146 (independent, running) looks for one argument for both (`statements/invariant_curves_surfaces.md`).

**Comparisons already made; do not redo them.**
- Level 2 is the vacuum $\sigma$ equation of Garren-Boozer and of Landreman-Sengupta 2018 (arXiv:1809.10233,
  (5.68)-(5.69)). Its plain mean at $\tau=0$ is their (5.71). Source: `swarm/M126/REVIEW.md` l. 311-329.
- Round 3 derived the hierarchy in Garren-Boozer form, with $|\mathbf B|$ prescribed:
  - X28 Theorem A (`swarm/X28/theorem.md`);
  - M23 Theorem 2 (`swarm/M23/theorem.md` Sec. 2): second order is one scalar ODE $Q_2$, with constants
    $b_{20},b_{11},b_{02}$.

  `swarm/M126/REVIEW.md` l. 399-408 records only a correspondence between $\mathcal C_3$ and $Q_2$: one condition at
  second order. Nobody has checked an identity between them.

**Leads.**
- M150's brief writer made a short probe: `swarm/M150/BRIEF_NOTES.md`, "First test", item 2.
- M150's partial notes are in `swarm/M150/lane/` once they are collected. Read them first and do not repeat their
  searches.

**References already in the repository.**
- `refs/garren-boozer.pdf`: Garren and Boozer, Phys. Fluids B 3, 2822 (1991).
- `refs/near_axis_quasisymmetry.tex`: Landreman and Sengupta 2019, arXiv:1908.10253.
- `refs/quasisymmetry_mathematics.tex`: Burby, Kallinikos and MacKay 2020, arXiv:1912.06468.
- The others are listed in `PROBLEM_STATEMENT.md`, "References in `refs/`".

## What is wanted

Work through the groups in order of priority. Each has a suggested share of the 3 hours.

**0. (N) itself** (10 min). Is (N) in print, or a statement that implies it? An example would be "a vacuum field
with exact quasisymmetry near a closed elliptic axis is symmetric". Search 2019-2026 in particular: near-axis
expansions, exact quasisymmetry, non-existence, Garren and Boozer's conjecture. Do this first: a hit changes the
round.

**1. The core (T\*) as a whole** (45 min). Look for general criteria, from differential algebra or from the model
theory of differential fields, for the absence of invariant subvarieties of a polynomial vector field:
- inside a given subvariety that is not invariant ($Z$);
- or inside the fibres of given rational functions ((R4)).

Look also for effective bounds on the number of prolongations: the differential Nullstellensatz, bounds for
elimination. Such a bound would turn form (b) of (T\*) into one finite algebraic computation; say what it would
cost. The question for each criterion: does it apply at every value of the constants with $\delta h_F\neq0$, or can
it replace a part of (P1)-(P5)?

**2. Curves, (P4)** (35 min): nodes [c398917b] and the pole table [58f63063]. Look for Painlevé-Kovalevskaya
analysis of algebraic solutions: theorems that restrict or exclude the algebraic invariant curves of a polynomial
vector field through its Laurent or Puiseux balances and their Kovalevskaya exponents. Examples are Yoshida-type
theorems, and Darboux polynomials related to Kovalevskaya exponents. Check them against the proofs:
- X73 `curvature_ends.md`: the pole types;
- X75 `arclength.md`, `alt2.md`: the type (ii) balance and its exponents;
- X75 `alt1.md`.

Note (R2): the system is weight-homogeneous only when the constants carry weights too.

**3. Surfaces, (P3)** (35 min): nodes [0e11e0c0], [1acb4528], [0d12eb98], [a5f03b8f], [b400eeac].
- **A global count.** Could an index theorem for invariant curves of a foliation replace the place-by-place
  analysis over $t=0$ by a global count on a compactification of $S$? Candidates: Camacho-Sad, Baum-Bott,
  Gómez-Mont-Seade-Verjovsky, Brunella. What boundary data would such a count need, over $t=0$ and over
  $c,d\in\{0,\infty\}$, $t=\infty$?
- **(P3.2) and the wall.** Compare with regular-singular theory (Briot-Bouquet, Fuchs) for a derivation that
  preserves a valuation ring.
- **(P3.1).** Compare X75 `orbit_closure.md` l. 191-197 with standard foliation theory.
- **The proofs to check against:** X84 `slope_projection.md` and `algebraic_centre.md`, X83 `wall.md`, and the X78
  wall files (node table).
- **Why it matters.** (P3.2) is the only use of $h_F\neq0$ in (T). A criterion that does not need $h_F\neq0$ would
  also bear on (T) at $h_F=0$ [30ee138c].

**4. The near-axis literature against Section 3** (30 min). Is level 3, the sextupole relation with
$\mathcal C_3=0$, equivalent to a published second-order condition? An example would be constant $B_{20}$, with
$B_{2c},B_{2s}$ constant, in vacuum.
- **A route inside the project:** $\mathcal C_3$ (M126 Theorem 4, `source_rows/C3.txt`), then M23's $Q_2$ (from
  X28's recurrence), then the published second-order equations of Garren-Boozer 1991 and Landreman-Sengupta 2019.
- **What to give:** the dictionary, and then one of: a check, the exact point where the conditions differ, or what
  a check would need.
- **Secondary:** does the literature write out the third and higher orders in vacuum, or only count equations
  against unknowns?

**5. The field step and the endgame** (10 min). Which of (F1)-(F3) and (L6) are in print? Places to look:
- Burby, Kallinikos and MacKay 2020, and later papers in the formulation with a symmetry field $\mathbf u$;
- classical differential geometry of curves;
- the Killing fields of $\mathbb R^3$.

Check against M147 Sec. 2 and Sec. 5.

**6. Only if time remains.**
- The threefold leaves (P2.1)-(P2.3): Yoshida-type exponent arguments and Darboux first integrals (X84
  `maximal.md`, X78 `critical_*.md`).
- X88's (IV), the semicontinuity of Hilbert functions (X88 `proof.md`).

Both are moot: X89 is accepted (orchestrator, at launch). Skip this group.

Keep 15 minutes for writing.

**Files** in `swarm/M151/`:
- `result.md`, in this order:
  1. a table, one row per node or group: the verdict, the best reference, the decisive hypothesis and its status,
     with the place in our proof where you checked it;
  2. at most five recommendations, ranked: which general theorem could replace which nodes, what must still be
     checked, and at what cost;
  3. one section per group;
  4. the searches that found nothing;
  5. the remaining items of `rules/LANE.md`;
  6. at the end, **open points** (the user): every place where you could not get a source because of access
     restrictions (paywall, blocked download, unreadable PDF) or because none is online, with the exact reference
     or search and what it would decide.
- `NOTES.md`, as `rules/LANE.md` asks.
- Downloaded papers go into `scratch/M151/`, not into git. In `result.md`, quote verbatim and briefly the statement of
  every theorem you rely on.

**A theorem for M146.** If a theorem would directly close a case of the curve or surface half, put one line on it
into your status line. M146 works on that half, and the orchestrator can pass the line on.

**If it works.**
- Parts of the proof become citations, or one general theorem, and the formal proof gets shorter.
- If $\mathcal C_3$ matches the published second order, that is the first check of the trust base from outside the
  project.
- The mathematics does not change. A counterexample could still live only where it could before:
  - in an error inside a node;
  - at $h_F=0$, where (T) is open [30ee138c], unless a criterion found here does not need $h_F\neq0$.

**If it fails,** with RELATED and NONE verdicts, we learn two things:
- that the core's shape has no ready-made theorem (invariant subvarieties inside a subvariety $Z$ that is not
  invariant, at every value of the constants);
- which hypothesis is missing. That tells S2-5 (one valuation lemma) what it has to prove itself.

## Setup

- In the repository. Claude Opus, effort xhigh. A reading lane, with web search and web fetch.
- Time limit 3 h, from 2026-12-06 23:39 (orchestrator, at launch).
- Cores 0-1 (`swarm/.state/M151.cores`; orchestrator, at launch); memory 1 GB (`SW_MEM_GB=1`).
- Computations only to check a hypothesis, seconds to minutes each.
- The cluster is available. It is not expected to be needed.

## Reading

- `rules/LANE.md`, `rules/COMMON.md`.
- `statements/N_proof_nodes.md` and its dictionary.
- `rounds/R17/N_proof_map/proof_map.tex`: Sec. 1 (the chain), Sec. 3 (the nodes), Sec. 5 ("Possibly in the
  literature").
- For each group, the proof files of its nodes (node table), as far as a check of a hypothesis needs them.
- `swarm/M150/BRIEF.md`, "What is wanted", asks the same questions at more length. It was written for an
  independent lane: ignore its attachments and its setup.
