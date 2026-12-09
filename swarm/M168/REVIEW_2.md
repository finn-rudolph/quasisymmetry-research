# Re-check of `lean/statements/N.md` after one edit

Referee (Claude Opus 5.5), Wed 9 Dec 2026, 10:40 EST (`date`). Diff `7f51249..147c1e4` (commits ef9b7a1, 147c1e4):
one line of `lean/statements/N.md`, "The meaning of the conditions"; nothing else under `lean/` changed since the
reviewed 4d57b30 (`git diff --stat`), so the Lean verdicts of `REVIEW.md` stand.

**Verdict on `N.md`: FAITHFUL, no edit required.** The new sentences are true and agree with the source and the Lean:

- "its integral around Γ is zero, since B × u vanishes on Γ": true; ∮_Γ (B × u)·dx = ∫₀^L (B × u)(γ(t))·γ'(t) dt
  = 0, the integrand being 0 (u ∥ B on Γ).
- "So on a tube around Γ it is dψ for a C² function ψ": true. N is open and Γ compact, so N contains a tube T
  around Γ (a solid torus that retracts onto Γ; Γ is even C², being an orbit of the C¹ field B, so normal disks
  of small radius do it). The closed C¹ form on T has zero period along the generator Γ of π₁(T), so it is exact
  there; ψ is C² because dψ = (B × u)·dx is C¹. "On a tube" (not "on N") is the right scope: N may have other
  topology.
- "every point of Γ is a critical point of ψ", "β_p is the Hessian of ψ at p", "B and u tangent to the level
  sets": true for this ψ, as before. The nested-tori sentence that follows now has its ψ on a whole tube, which
  closes the gap noted in `REVIEW.md`.
- Agreement: the source (§0) uses a primitive only near p, and M156 deliberately uses no tube primitive in its proof;
  the tube primitive here is a true remark about meaning, not used by the statement. The Lean has no ψ (ellipticity
  through β), so nothing in `QS.N` changes.
