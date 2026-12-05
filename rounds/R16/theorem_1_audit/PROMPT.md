You audit one chain of implications for the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`). You are not a lane
and not a lane's referee. Read `rules/COMMON.md` (safety, pitfalls). Work and write only in
`rounds/R16/theorem_1_audit/`; change nothing else (no graph edits, no commits). Cores 12-15, memory 2 GB: if you run
anything, `SW_MEM_GB=2 swarm/sw run T1A <script>`. Graph facts: `swarm/sw facts show <id>`; read only those you need.

**Question.** Does the conclusion of Theorem 1 hold without (AX), once (T) holds at h_F != 0? "Theorem 1" is M24's
Theorem 1 [c288533e] (`swarm/M24/theorem.md` Sec. 5), not M126's Theorem 1. Which statements are still missing, and
at which grade does each link stand?

**The chain.** For each link give the exact statements, the source, the grade (proved / ACCEPTED / accepted in
outline / CLAIM / open; from the graph and the reviews, dated addenda included), and whether the hypotheses match
exactly: real or complex, regularity, chart, sign of h_F, w_0, symmetry.

1. Theorem 1's conclusion without (AX) is (N_sigma) [7f470209], part of (N) [2f15dd88]: `statements/N_closed_axis.md`
   and its dictionary; `swarm/M126/REVIEW.md`, "The loop identity" ((N) <=> (N_h)); M24's Lemma N (W != 0 on the
   axis, analytic witness). `rounds/R16/STRATEGY.md` ("Three readings", second bullet) says the regularity
   hypotheses were not compared line by line: compare them.
2. A field as in Theorem 1 gives a real elliptic axis solution of levels <= 5 in M126's hierarchy
   (`swarm/M126/lane/result.md` Sec. 4.1), with h_F < 0 (`statements/KNOWN_THEOREMS.md` Sec. 3).
3. (R5) [4033d044] => (N): M126's Corollary 3.1 (`result.md`, Sec. 4.2), "(R5) iff constant curvature" (X73;
   `swarm/M132/REVIEW.md`, Addendum), and [9a2c8571] (constant curvature on an arc).
4. (T) [a6f912ca] => (R5) on (T)'s chart K Kb Q Qb != 0, w_0 != 0, with algebraic orbits [c398917b] and constant
   curvature [90f798f4]. `swarm/X83/REVIEW.md` ("Relation to the graph", item 2) notes that (N) needs (T) only at real h_F < 0: check it.
5. The strata off (T)'s chart, (R5)'s Missing (c): K Kb = 0 and one-sided Q = 0 (`swarm/X73/REVIEW.md` open questions
   1-5, `swarm/X75/REVIEW.md` open question 3). Decide whether they can arise for the orbit of a real field as in
   Theorem 1 (are Kb and Qb the conjugates of K and Q there? Q = 0 on an arc is [5c076437]), or state exactly what
   remains.
6. (T) at h_F != 0 itself. As of 5 Dec the reviews grade every input ACCEPTED. Do not re-referee their computations.
   Check that the case split covers all of (T) at h_F != 0, at every complex profile, on its chart:
   - dim S = 2: `swarm/X84/REVIEW.md` verdict 1, with `swarm/X83/REVIEW.md` verdict 1;
   - dim S = 3: `swarm/X78/REVIEW.md` verdicts 1 and 4 with its addenda; `swarm/X84/REVIEW_2.md`, `REVIEW_3.md`
     (addenda 1-4); `swarm/X86/REVIEW_1.md` (with its addendum) and `REVIEW.md`;
   - dim S >= 4: `swarm/X88/REVIEW.md`, (D3);
   - the 5 Dec addenda of `swarm/X75/REVIEW.md` and `swarm/X73/REVIEW.md`.
   Name every node whose coverage you cannot trace to a review.

**Write `rounds/R16/theorem_1_audit/AUDIT.md`:**
- the chain as numbered links: statement, source (file and section, or fact id), grade, hypothesis match;
- the smallest set of statements still missing for Theorem 1's conclusion without (AX), each with its grade and
  what it would take;
- errors or mismatches in the graph's or the reviews' wording;
- notes for R16's graph merge.

Short plain sentences, math in plain text as in the reviews. Scripts and transcripts, if any, in the same directory.
