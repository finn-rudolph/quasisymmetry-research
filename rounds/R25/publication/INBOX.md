# Inbox

## 22 Dec 04:53 · decisions of the author

- **License:** Apache 2.0. Add the unmodified license text as `LICENSE` (the same file as Mathlib's, in
  `~/Code/mhd/lean-pressure/.lake/packages/mathlib/LICENSE`) and one line in the README. No headers in the source files.
- **Author:** Finn Rudolph. No e-mail address, no affiliation.
- **AI:** in the author's words from the paper: "All proofs and the Lean code were written by AI." Use that sentence.
- **The paper** is a draft in `~/Code/qs-paper/quasisymmetry.tex`: "Quasisymmetric MHD equilibria with nested flux
  surfaces are axisymmetric". Read it (don't change it) and use its notation and terms, so that a reader can go from one
  to the other. The author adds the link: leave `TODO(author): link to the paper`, the only placeholder now. Don't quote
  unfinished passages, and don't mention the interactive overview it announces.

I compared the paper's Section 2 with the Lean definitions: they agree (flux label, Boozer angles by the two one-forms
beta and gamma on a single surface, quasisymmetry with coprime M, N chosen per surface and b possibly constant).

The README should make the scope clear:
- The paper's Theorem 1 is conclusions 1 and 2 of `QS.Rigidity` (the axis is a circle; the rotations about its axis
  preserve the domain, the field and every flux surface). The Lean theorem also has the conclusions on where the
  strength varies, the helicity, the phase on surfaces of constant strength, and force-free multipliers.
- The paper's other two theorems (analytic fields that are quasisymmetric on an interval; the smooth example that loses
  its symmetry) and its third-order example are **not** formalized here.
