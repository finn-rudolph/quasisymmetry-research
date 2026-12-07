# M153: scoping a formalization of the proof of (N)

Round 17, follow-up S2-6 of the proof map (`rounds/R17/N_proof_map/proof_map.tex`, Sec. "Follow-ups", item
"Formalization scoping"). The round's aim: make the proof of (N) [2f15dd88] understandable, simpler and ready to
formalize. This lane does not formalize anything. It says what a formalization would take.

## The problem

Scope a formalization of the proof of (N), by default in Lean 4 with mathlib (say so where another system is clearly
better suited for a part). Wanted, in one document:

1. **The target proof and its dependency graph.** The proof as it stands after this round's decisions (below), from
   the definitions of Section 1 of `statements/N_proof_nodes.md` down to the computer steps and the library facts. A
   node is a statement to be formalized, a certificate check, or a library prerequisite. Give the graph as a figure
   and in machine-readable form. Where the round left a choice open (below), say which branch you scope and why.
2. **Per node: within reach or not.** What it needs from the library: present in mathlib (with declaration names),
   partly present, or missing. An estimate of size (lines of Lean, or person-weeks) and difficulty, with the basis of
   the estimate. Say which nodes need substantial new library work, and how much.
3. **The trust base of the computer steps.** Every machine step of the target, classified: an identity with a stored
   certificate that a kernel can check by polynomial arithmetic; a recomputation (resultant, gcd, Gröbner basis or unit
   ideal without stored cofactors, rank, determinant, Hilbert polynomial, series expansion, census); a modular or
   sample-point step; a hand step inside a certificate. For each recomputation: the routes to a formal check (stored
   certificate and its size; an algorithm verified in the proof assistant and run by its kernel, with a cost
   estimate; native evaluation and what it adds to the trust base; a different closing), and which you recommend.
4. **The order.** In what order a formalization should go: what can start now, what waits for library work, what
   waits for the open simplification lanes. Name the first milestone and what it would establish.
5. **What should change in the proof** to make it formalizable, ranked by payoff: arguments to restate, computer
   steps to redesign, nodes to replace.

Files: the document (`swarm/M153/scoping.tex` or `.md`), the graph file, and `result.md`.

## What is known

- **The top layer.** `swarm/M147/composition.tex` (7 pages, ACCEPTED, `swarm/M147/REVIEW.md`): (N) from (T) at
  $h_F\ne0$ with the inputs (C1)-(C7), each with its hypotheses. Field step, flow boxes, Riccati identity, the orbit
  closure as a $D$-stable prime of $\Lambda=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$ (Nullstellensatz), the
  trichotomy, the endgame on a closed curve. M147 estimates a Lean top layer with (C1)-(C6) as axioms at 500-1000
  lines (`swarm/M147/result.md` §9); its referee calls Props. 3 and 8 the natural first pieces (REVIEW, Next steps 3).
- **The node map.** `statements/N_proof_nodes.md` (Sections 1-5: (F1)-(F3), (L1)-(L6), (R1)-(R5), (T\*),
  (P1)-(P5)) with its dictionary to graph facts, `statements/N_proof_nodes.dictionary.md`. The rows and the field:
  `swarm/M146/attach/rows/`.
- **The hierarchy (PDE to rows).** `swarm/M145/hierarchy.md`, Theorem (H) (levels 2-5 in tube form) and (H′)
  (four genuine rows $H_{03},W_{12},W_{21},H_{22}$), ACCEPTED with two symbolic engines (`swarm/M145/REVIEW.md`).
  The four genuine rows have 3795 terms in five $\sigma$-classes; reusing certificates written on all eight rows also
  needs the identity (16) at degree 3 (REVIEW, Errors 2).
- **(T) at $h_F\ne0$, after this round.**
  - Dimension: X88 `swarm/X88/proof.md`, [bd5c8b3e] (I), (III), and the velocity boundary [beca9ab9].
  - Threefolds: N = 0 at every complex profile, `swarm/X89/proof.md`, ACCEPTED (`swarm/X89/REVIEW.md`; its table
    "Certificates" lists the machine steps), with the dominance half of [5d4db2d5]: X78 verdict 1, or M148's proof
    `swarm/M148/lane/result.md` (ACCEPTED for $\delta\ne0$, `swarm/M148/REVIEW.md`). This replaces the threefold
    prime tree ([28d6e278], [669e3fa2], [5e09f856], [935284c5]) and X88's (IV), (V).
  - Surfaces: unchanged, [0e11e0c0] with [1acb4528], [0d12eb98], [a5f03b8f], [b400eeac], X73's one-slope theorem,
    [d5aef20e], [90f798f4]. M146 Theorem 1 (no surface over a position curve, all constants;
    `swarm/M146/REVIEW.md`) covers part of it. A single argument for curves and surfaces is open (candidate M146-a).
- **Curves and $Q\equiv0$.** [c398917b] (its $h_F\ne0$ part, M147 REVIEW verdict 10) with [58f63063], [90f798f4] and
  X75 `arclength.md`; [8af2d63b].
- **Open choices inside the target.** Whether [d5aef20e] and [7f4c1a9f] can leave the closure (pruning (a) inside
  (T), M147 REVIEW open question 1; the one-slope theorem stays); X78 v1 or M148 for dominance; eight rows or four.
- **The place lemma and the certificate format.** `swarm/M152/lemma.md` (Lemma 0, clauses E, S, G, C, R, F; ACCEPTED,
  "short and ready to formalize"), `swarm/M152/FORMAT.md`, `swarm/M152/check.py` (accepted in outline; its five
  fail-open holes are being fixed now by M152, until about 08:00: read its files, do not change them), eleven
  certificates with counts of step types per certificate in `swarm/M152/result.md` §2, coverage table there. Measured
  there: Singular `lift` cofactors for one closing take 3.4 MB, against 10 KB of stored eliminations plus four
  recomputations (resultants, a gcd).
- **Size and kind of every node, before this round:** the proof map, Secs. "The nodes" and "How long is the proof?".
- **Literature** (`swarm/M151/REVIEW.md`, Group 5): (F1)(a) can be cited (Burby-Kallinikos-MacKay); (F3)(a) is
  classical; "$D$-regular" is a small derivation in the sense of Aschenbrenner-van den Dries-van der Hoeven, Lemma
  4.4.2. M151's referee saw a search snippet of a GitHub page "iterativeprogress/garren-boozer" claiming Lean proofs
  on exact quasisymmetry; it returned 404.
- **The dependency closure** of (N) through M147's inputs, with the round's replacements, is 20 graph facts:
  `swarm/M153/brief/closure_post_round.txt` (script beside it). Some inputs are not graph nodes and must be
  added by hand: X73's one-slope theorem, X75 `arclength.md` and `regular_position_prime.md`, M126 Thm 3(a) and
  Lemmas 4.1-4.2 (now inside M145's Theorem (H)).
- **One measured trust-base datum** (brief writer, `swarm/M153/brief/gcd_modp.txt`). The last step of M152's alt-2
  closing, branch $q\ne0$, is $\gcd(R_1,R_2)=1$ for two univariate resultants in $W_0$ (on M152's intermediate pair:
  degrees 434 and 543, coefficients up to 5804 bits). As a stored Bézout identity over $\mathbb Q$ it would take an
  estimated 0.6 GB: $\operatorname{Res}(R_1,R_2)$ alone has 4.9 Mbit, and the cofactors have 977 coefficients of that
  scale. The same fact follows from $\gcd=1$ modulo one prime at which $R_1$ keeps its degree (checked at two primes,
  in milliseconds). So the choice of certificate can decide between infeasible and trivial.
- **The workstation has no proof assistant** (no `lean`, `lake`, `elan`). See Setup.

## What we learn

If it works: which parts of (N) are within reach of mathlib today, the critical path of library work, the size of the
whole, and a trust base stated step by step. A counterexample to (N) could then still live only in an error in a part
that stays unformalized, in a trusted computation, or in the translation of Section 1 into formal definitions. The
document should name these places, lowest-graded first.

If it fails, it should say where: a node whose proof is not written in a form that names its computations, a step
that needs a library no one is building, or a computation that no kernel can check at its size. Each is a concrete
target for the next round.

## Setup

In the repository, Claude Opus xhigh, web access (for the current state of mathlib and related formalizations), cores
8-11, 2 GB, time limit 3 h, from 2026-12-07 06:50 (orchestrator, at launch). No cluster needed. M152 runs beside you on cores 0-7; do not touch its files.

No proof assistant is installed, and you cannot install one. Kernel costs are therefore estimates: label them, give
their basis, and specify the pilot measurements a follow-up with a toolchain should run first. Python computations
(sizes of certificates, as above) go through `swarm/sw run M153`.

## Reading

`swarm/M147/composition.tex`; `statements/N_proof_nodes.md` and its dictionary; `swarm/M152/lemma.md`,
`swarm/M152/FORMAT.md`, `swarm/M152/result.md` §2; `swarm/X89/proof.md` with the certificate table of its REVIEW;
`swarm/M145/hierarchy.md` (statements); the proof map, Secs. 2-4. Go deeper only where a node's library needs or
machine steps are unclear from these.
