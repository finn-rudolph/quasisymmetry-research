# Is (N) what physicists care about? Checking agent Q4

Q4 (the user, 9 Dec): an independent assessor, Opus xhigh, asked whether the statement (N) in `lean/statements/N.md`
(M168's text, merged 1cb5849) is what stellarator physicists care about, within its vacuum scope. Sources: the papers
in `refs/` and online search; it read none of the project's reviews and did not check (N)'s proof. Started 10:45,
finished 11:04 (`date`). The text below is its report, unchanged in substance. The user (9 Dec): `N.md` stays as it
is, written mathematically; no revision from this report.

**Assessment of (N) in `lean/statements/N.md`: is it what stellarator physicists care about?**

**Verdict.** A stellarator physicist would accept (N) as the right form of "no exactly quasisymmetric vacuum field has a
closed elliptic magnetic axis", and it is a strong form of it. A "pair" is the Burby–Kallinikos–MacKay definition of
quasisymmetry applied to a vacuum field, scaled so that u·B = 1. For vacuum fields this agrees with the Boozer
definition (the one the user chose in PROBLEM_STATEMENT.md) and with Rodríguez et al.'s weak quasisymmetry. The
ellipticity condition is the one used in the mathematical literature, and it follows from the usual Poincaré-map
notion. (N) agrees with everything I found in the literature. My objections are about the explanatory remarks, not
the statement. The one real gap is a degenerate case, explained in point 2.

---

**1. The definition of quasisymmetry. Fine; I recommend adding the converse remark.**
- *What N.md does.* A pair requires div u = 0, [u,B] = 0 and u·B = 1. N.md shows that this implies u·∇|B| = 0, so
  every pair is quasisymmetric. It does not show the converse: that every quasisymmetric vacuum field gives a pair. A
  physicist needs the converse to see that (N) covers their fields.
- *Burby–Kallinikos–MacKay.* Their definition is: div u = 0, curl(u×B) = 0, and J×u + ∇(u·B) = 0. Sources:
  `refs/quasisymmetry_mathematics.tex` Thm 3(iii), and Definition 1 (eq. 1) of `refs/admissible_quasisymmetries.tex`
  (arXiv:2403.03352). In vacuum J = 0, so the third condition says exactly that u·B is constant. Scaling that constant
  to 1 gives a pair, and nothing is lost.
- *Weak quasisymmetry* (Rodríguez, Helander, Bhattacharjee, `refs/quasisymmetry_conditions.tex` eqs. C1–C3). In
  vacuum, B·∇(u·B) = u·∇|B|² − B·[u,B]; I checked this identity with sympy. So u·B is constant along field lines,
  hence a function C(ψ) wherever irrational surfaces are dense, and u/C(ψ) is a pair. This needs C(0) ≠ 0.
- *Boozer form* |B| = B(ψ, Mθ − Nφ) (Helander 2014 §3.4; Landreman & Sengupta 2019 eq. 2.2). In vacuum, I = 0 and G
  is constant. Then u = (∂_φ + (N/M)∂_θ)/G satisfies div u = 0, [u,B] = 0 and u·B = 1 exactly. So every vacuum field
  of Boozer type with M ≠ 0 and regular coordinates at the axis gives a pair, whatever the rotational transform.
- *What the normalisation u·B = 1 excludes:*
  - Quasi-poloidal symmetry (M = 0). There u·B = 0 and u vanishes on the axis. This is known to be impossible near an
    axis (Helander 2014 §3.3; Landreman–Sengupta 2019 App. A.3: "cannot exist at O(r/R)"), so nothing is lost.
  - Fields that are only weakly quasisymmetric, with all field lines closed near the axis. The user's Boozer
    definition excludes these anyway.
- *Recommendation:* add a remark stating the converse, with the formula u = (∂_φ + (N/M)∂_θ)/G.

**2. What "elliptic" means to a physicist. Fine, but say it, and name the case that is not covered.**
- *In Boozer terms.* ψ (with dψ = (B×u)·dx) equals (χ − (N/M)ψ_t)/G. This is the helical flux that appears in the
  conserved momentum (Helander 2014 eq. 72). So β_p is definite exactly when ι₀ ≠ N, where ι₀ is the rotational
  transform on the axis. (Near an axis only M = 1 is possible.)
- *Same notion as the mathematical literature.* Burby, Duignan & Meiss, J. Math. Phys. 62, 122901 (2021),
  Defs. 3.10–3.11 (https://arxiv.org/abs/2103.02888), call an axis elliptic when the normal Hessian of the invariant
  is definite.
- *Relation to the usual Poincaré-map notion.* I worked out an argument (my own, not from the literature; checked by
  hand and in its 2×2 algebra with sympy, not formalised):
  - Put Z = u − B/B₀². For a pair, |B| = B₀ is constant on Γ, and Z vanishes on Γ, commutes with B and is
    divergence-free.
  - Then β_p(v,v) = |B|·ω(W̄v, v), where W̄ is the transverse linearisation of Z. Since W̄ is traceless, β is definite
    exactly when det W̄ > 0.
  - W̄ commutes with the linearised return map M̄ of the axis.
  - If W̄ = 0, the transverse gradient of |B| on the axis, which is |B|κn in vacuum, is left fixed by M̄. A closed
    curve has κ ≠ 0 somewhere, so M̄ then has eigenvalue 1.
  - Hence: if the return map has non-real eigenvalues, then β is definite. Conversely, if β is definite, M̄ is a
    rotation, possibly ±I.
- *Consequence.* (N) implies that no quasisymmetric vacuum field has a closed axis that is elliptic in the
  Poincaré-map sense. (N)'s hypothesis is in fact weaker than that, since it also allows M̄ = ±I. A simple example
  shows how far apart the two notions can be: B = e_z and u = e_z + e_z×x satisfy N.md's ellipticity along the
  z-axis, although the field lines do not rotate at all.
- *The gap.* Axes with ι₀ = N are not covered. There the Hessian of ψ vanishes, the surfaces may still be nested, and
  the axis is parabolic (return map with eigenvalue 1).
  - My reading of Landreman–Sengupta 2019 eq. (2.14), the σ equation integrated over one period, is that for vacuum
    fields this happens exactly when ∮τ/κ² dℓ = 0. Planar quasi-axisymmetric axes are an example (ι₀ = 0). This
    translation holds only at first order and I am not certain of it.
  - Physicists would not see these axes as interesting: the effective transform on the axis is zero. But N.md's
    sentence "If Γ is elliptic … nested tori … (N) says that this never happens" could be read as covering every
    nested-surface axis.
- *Recommendation:* add these translations to the remarks, and name the uncovered case ι₀ = N.

**3. Ellipticity at one point versus at every point. Change the wording.**
- For pairs the two are equivalent. The flow of B preserves ψ, and Γ is a critical curve of ψ, so the Hessian is
  carried along Γ and definiteness at one point gives it at every point.
- N.md's "the statement here is stronger … in this respect" is formally true but suggests extra content where there is
  none. Say "equivalent for pairs".

**4. The closed-curve hypothesis is essential, and the remarks should say so.**
- For straight axes (not closed in R³) the conclusion fails. Example: the straight helically symmetric vacuum field
  B = ∇(z + A I₂(2kr) sin 2(θ − kz)) with u = e_z + k e_z×x. This is an exact pair, with u·B = 1, and the z-axis is
  elliptic when 0 < |A|k < 1. The case A = 0 is the uniform field of point 2.
- This matches the physics: on a vacuum axis ∇⊥|B| = |B|κn, and a closed curve must have κ ≠ 0 somewhere
  (Helander §3.3; Garren & Boozer 1991 §II: "curvature … must never vanish").
- *Recommendation:* add a remark; an extra witness is optional. Witness 2 could also be described as a tokamak-like
  field with plasma current, which physicists will recognise.

**5. Is the conclusion the question physicists ask? Yes, with one caveat.**
- (N) is the vacuum, near-axis, exact form of Garren & Boozer's claim (Phys. Fluids B 3, 2822, 1991, §III.C):
  "quasihelical symmetry cannot be exact in the three-dimensional volume in the vicinity of the magnetic axis". Their
  argument is an equation count: 15 constraints against 14 functions at third order, §III.B.
- The literature treats that argument as unproven. Rodríguez et al. §I: "remains to be proved rigorously"; Burby et
  al. (arXiv:2403.03352, intro): Garren–Boozer "has not been shown to apply when the force balance constraint is
  removed"; Sengupta et al. (arXiv:2302.13924 v4, §I): "currently unknown whether exact QS can be achieved in a
  toroidal volume".
- *Caveat.* Near-axis physicists usually ask to which order in r quasisymmetry can hold. (N) does not answer that. If
  the proof only uses finitely many derivatives along Γ (the C⁶ requirement suggests it might; I have not checked), a
  finite-order version would be the form Garren–Boozer and Landreman–Sengupta would use most. This is a suggestion,
  not a defect.

**6. Consistency with what is known. Consistent throughout.**
- *Near-axis results* (Landreman–Sengupta 2019, `refs/near_axis_quasisymmetry.tex`): quasisymmetry through O(r) holds
  for any axis with κ ≠ 0. Through O(r²) it needs part of the axis shape to be solved for, and §4.1 says "we have not
  proved rigorously that solutions exist in which B₂₀ is exactly constant". At O(r³) it fails generically. Nothing
  here claims exact solutions.
- *Plunk & Helander*, JPP 2018 (https://arxiv.org/abs/1801.02990), §3.2.2: "Global QAS is thereby proved impossible
  for vacuum fields", at first order in the departure from axisymmetry.
- *Exact quasisymmetry on one flux surface* exists (Sengupta, Paul, Weitzner, Bhattacharjee,
  https://arxiv.org/abs/2011.08149). No axis is involved, so there is no conflict.
- *The one wording a reader might take as a conflict.* The v2 abstract of Sengupta et al.
  (https://arxiv.org/html/2302.13924v2) says "the overdetermined problem of finding quasisymmetric vacuum fields
  admits solutions". They construct only the field strength |B|, not a vector field, and v4
  (https://arxiv.org/abs/2302.13924v4) drops that sentence. So there is no conflict.
- *Exact integrable vacuum fields with nested surfaces* (Sengupta–Bhattacharjee, arXiv:2610.28466; López,
  arXiv:2610.29921, both in `refs/`) are not quasisymmetric and do not conflict. They suggest that u·B = 1 is the
  condition that carries the content: with u = Hamada ∂_φ, every condition except u·B = 1 seems to hold, with an
  elliptic axis when ι₀ ≠ 0. I have not verified that the coordinates are regular at their axes. This would be the
  natural witness that u·B = 1 is necessary; a remark would do.
- *Exact symmetries.* (N) is consistent with them. In axisymmetry (u = K/G), (N) reduces to the classical fact that
  Δ*ψ = 0 makes the Hessian at an O-point traceless, so there is no closed-surface axis without plasma current.
  Helical and translational symmetries have no closed axes in R³.

**7. Checked and found fine.**
- Regularity: B ∈ C^∞ is automatic (Weyl's lemma), and u ∈ C¹ is weaker than physics needs.
- The open set N can be any neighbourhood, so (N) is a statement about germs at Γ, which is stronger than a statement
  about volumes. Shells of nested surfaces that exclude the axis are, by design, not covered.
- B ≠ 0 on Γ is part of what physicists mean by an axis.
- u ∥ B on Γ follows for any quasisymmetry whose surfaces are nested around Γ, so assuming it loses nothing.
- Γ may be knotted, and the sign and scale of u·B do not matter.
- The pair framework reproduces known near-axis facts, which I derived as checks:
  - |B| is constant on the axis (Landreman–Sengupta App. A.3).
  - κ > 0 everywhere on the axis (Garren–Boozer; Landreman–Sengupta §4.1).
  - The linearised return map of u is the identity in the elliptic case (closed u-lines; Burby–Kallinikos–MacKay,
    "Circle action").
- The remark's formula curl(B×u) = [u,B] + B div u − u div B is correct, and so is the reasoning from it to a flux
  function ψ.

**Where I am unsure**
- The implication from Poincaré-map ellipticity to N.md's ellipticity (point 2) is my own argument.
- The translation "ι₀ = N exactly when ∮τ/κ² dℓ = 0" relies on Landreman–Sengupta eq. (2.14) and holds only at first
  order.
- Equation numbers are as I counted them in the arXiv source.
- One web search found no recent rigorous theorem to compare (N) with; that does not rule one out.
- I did not judge whether (N) is true or check its proof, and I read no project reviews.

Sources not given in full above:
- Burby–Kallinikos–MacKay, "Some mathematics for quasi-symmetry", J. Math. Phys. 61, 093503 (2020)
  (`refs/quasisymmetry_mathematics.tex`)
- Helander, Rep. Prog. Phys. 77, 087001 (2014): §2.9 eq. (44), §3.3, §3.4, §3.8, eq. (72)
- Landreman & Paul, PRL 128, 035001 (2022) (https://arxiv.org/abs/2108.03711): their precise quasisymmetric fields are
  vacuum fields, so the vacuum scope matters in practice.
