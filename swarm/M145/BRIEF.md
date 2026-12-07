# M145: the near-axis hierarchy to level 5, written from the PDE for a formalizer

The problem is round 17's candidate S2-2 (`rounds/R17/LANES.md`). It comes from S2's proof map
(`rounds/R17/N_proof_map/proof_map.tex`, soft spot 1 and Follow-ups item 2). The round's aim, agreed with the user, is
a proof of (N) [2f15dd88] that is understandable, simpler and ready to formalize. Every computer step of that proof
reads its coefficients from two files: the level-3 row C3 (`swarm/X64/lane/polys/C3.txt`) and the level-4 and level-5
rows (`swarm/X73/brief/res_L45.json`). This lane writes the chapter of the proof that produces those rows from the
equations.

## Where the certification stands

The comparison asked for in S2-2 is done, by this brief's first test. That test is internally checked, a CLAIM until
a referee reads it.
- **The rows from the PDE.** `swarm/M145/brief/tube5f.py` (about 420 lines; 5 s, 94 MB) works in X60's tube-operator
  form and is written from the definitions. It solves the sextupole, octupole and quintupole itself. Then it
  compares C3 and all twelve exported rows with the files. Every one agrees symbolically: the difference is exactly 0
  in the Laurent ring over Q(i). The pure parts W03 and W30 vanish after the quintupole. The coefficient of c_n in the
  pure part is -2n(n-1) i Kb^2 for n = 3, 4, 5. Three negative controls fail as they should:
  - perturbing h_FFGG changes exactly the five L5_H rows;
  - dropping a Laplace term breaks everything from level 3 on;
  - dropping an area term breaks everything from level 4 on.

  Transcripts: `brief/tube5f.txt` and `brief/tube5f_neg.txt`, with the inputs' sha256. The engine imports no code,
  row or multipole of M126, X64 or X73. It reads the two files only for the final comparison.
- **From the rows to the field X and Xi_4** [7f4c1a9f], [6ef55225]. This step already has a second symbolic
  derivation, missed by S2's map:
  - X88 `proof.md` §1 and `raw.py` start from the raw rows and solve C3 and W11 in the section chart.
  - `crosscheck.txt` matches Q_2, Qb_2, Im(Qb Q_3) and Xi_4 coefficientwise with X64's `r4_exact.json`.
  - X88 REVIEW verdict 7 grades this exact.
  - The X88 referee's `review/own.py` is a third derivation from the same rows.

  Cite this; do not redo it.

So the chain PDE -> rows -> (X, Xi_4) now has two symbolic derivations at every link. What is missing is the text.

## The problem

Write the derivation of the hierarchy, levels 2 to 5, as one self-contained text that a formalizer can follow. It
starts at the definition of a QS germ (`statements/N_closed_axis.md`, items 1-3, |B| = 1 on the axis) and ends at
the rows. Write it in X60's tube-operator form. The checker's steps must correspond one to one to the text's
numbered equations.

The target statement, in the form (T) and the composition use it:

> Along an arc of a QS germ, with the bars complexified, level n (n = 2, ..., 5) holds if and only if both of the
> following hold:
> - (L2) holds, with w_0 = 2i(K gb - Kb g) constant;
> - the multipoles c_3, ..., c_n are the unique solutions of the pure parts of (W - w(F,G))_{m}, m <= n-2, and with
>   them every row of levels 3, ..., n vanishes.
>
> The rows are the polynomials in C3.txt and res_L45.json, under the conventions of `swarm/X64/lane/polys/README.md`.

The text must contain:
- **The objects and why they are right.**
  - The Bishop tube and its metric.
  - The formulas for the Laplacian, F, B.grad and W (X60 (2)-(5); M126 §4.1).
  - The profile relation (D) from div B = 0 in the coordinates (chi, F, G) (M126 §1, (S2)).
  - w = w_0 exp L, with L = log(w/w_0) (the statement uses log|w|).
  - The Taylor coefficients of h that (D) forces, through order 4.
  - Every convention a reader must match against the statement: which Taylor coefficient each row is, which
    variables appear, and that u0 = 1/K.
- **The degree bookkeeping.** Which q_j enter F_m, G_m, H_m and W_m. Then the multipole lemma for every n: the
  pure parts are -2n(n-1) i Kb^2 c_n plus known terms (M126 Lemma 4.2, proved there in complex form).
- **Level 2** (M126 Theorem 3(a)) in the same notation.
- **The split between hand and machine.** A list of exactly which identities are polynomial identities checked by
  machine, with their sizes, and which steps are proved by hand.
- **The genuine rows.** Give the new scalar conditions per level:
  - level 3: C3;
  - level 4: w11 and one H row;
  - level 5: W12, W21 and H22.

  Use X60's transport identity (7) and X73's compatibility lemma. State how the other rows follow from these:
  - e12 from e03 (M126 Prop. 7.1);
  - H04, H13, H31, H40 from H22, W12, W21 and their derivatives, modulo lower rows.

  Give the relation by hand, and as an exact identity checked on the files. Say what the smallest certified input
  for a formal proof of (T) would then be. For a D-invariant S, "the eight rows hold" is equivalent to "the genuine
  rows hold".

You may use, rewrite or replace `brief/tube5f.py`. Whatever checker you keep must:
- build everything before it reads a row file;
- print the inputs' sha256;
- keep negative controls.

Where X88 §1 already writes the reduction from rows to field, point to it rather than restate it.

## What we learn

- **If it works.** [c0286807] (graph grade none) and [64f35a61] can be graded on a symbolic second derivation from
  the equations, with a text behind it. Every computer step of (N) then stands on certified input. The formal proof
  also gets its "hierarchy" chapter, which S2 estimated at about 140 lines.
- **Where a counterexample could still live.** This lane does not change that. It removes one place: a wrong row.
  The two engines share only the definitions:
  - level n;
  - (D);
  - w = w_0 exp L;
  - |B| = 1 on the axis;
  - the parallel frame.

  The text must derive these from the statement, so that this shared base is visible and checkable.
- **If it fails.** That would mean a step that cannot be proved as stated, for example a mismatch between the
  statement's "level n" or its constants and the rows' conventions. Every computer step of (N) would then be
  affected. Put it into your status line as URGENT at once.

## Setup

- In the repository. Claude Opus, effort xhigh.
- Cores 14-15 (`swarm/.state/M145.cores`, shared with other lanes), 1 GB of memory (orchestrator: the shared cap). The checker needs 0.1 GB and seconds.
- Time limit 3 h, from 2026-12-06 21:51 (orchestrator, at launch). The cluster is available; nothing here needs it.
- Write in `swarm/M145/`. The main text goes in one file, `hierarchy.md`, with the checker next to it. Aim for at
  most about 250 lines of text.

## Reading

- `statements/N_closed_axis.md`: the setting, the constants, the definition of level n.
- X60 `lane/result.md` §1 (l. 13-90: (2)-(7), the transport identity) and `lane/check_levels.py`.
- M126 `lane/result.md`:
  - §1 (l. 126-150): (S1)-(S3), (D);
  - §4.1 (l. 288-331): Lemmas 4.1 and 4.2, the hierarchy;
  - Theorem 3(a) (l. 333-340);
  - §5 (l. 424-492): h's derivatives from (D), Remark 5.2;
  - Prop. 7.1 (l. 665-700).
- X73 `fibers.md`, the compatibility lemma (from l. 40).
- X88 `proof.md` §1 and `crosscheck.txt`: from the rows to the field.
- This brief's first test: `swarm/M145/brief/tube5f.py`, `tube5f.txt`, `tube5f_neg.txt`.
- Conventions: `swarm/X64/lane/polys/README.md`.
