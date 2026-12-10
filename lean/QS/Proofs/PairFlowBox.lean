module

public import QS.Proofs.PairVolume
import QS.Lib.LocalFirstIntegrals
import QS.Proofs.VacuumVolume
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! A pointwise flow box with a linear first coordinate and the two field coordinates F,G. -/

public section

namespace QS

open scoped Topology ContDiff
open Set Filter

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.exists_profile_at (hp : IsPair ∞ γ N B u) {p : E3} (hpN : p ∈ N)
    (hF : fieldF B p = 1) (hG : fieldG B p = 0) (hw : fieldW B p ≠ 0) :
    ∃ U h w, p ∈ U ∧ IsProfile B U h w := by
  let l := innerSL ℝ (B p)
  let P := fun x => (fieldF B x, fieldG B x)
  let J := fun x => (fieldH B x, fieldW B x)
  let Φ := fun x => (l x, P x)
  have hP : ContDiffOn ℝ ∞ P N := hp.contDiffOn_F.prodMk hp.contDiffOn_G
  have hJ : ContDiffOn ℝ ∞ J N := hp.contDiffOn_H.prodMk hp.contDiffOn_W
  have hΦ : ContDiffOn ℝ ∞ Φ N := l.contDiff.contDiffOn.prodMk hP
  have hn := hp.isOpen.mem_nhds hpN
  have dP {x : E3} (hx : x ∈ N) : fderiv ℝ P x = (fderiv ℝ (fieldF B) x).prod (fderiv ℝ (fieldG B) x) :=
    (((hp.contDiffOn_F.contDiffAt (hp.isOpen.mem_nhds hx)).differentiableAt (by simp)).hasFDerivAt.prodMk
      ((hp.contDiffOn_G.contDiffAt (hp.isOpen.mem_nhds hx)).differentiableAt (by simp)).hasFDerivAt).fderiv
  have dΦ {x : E3} (hx : x ∈ N) : fderiv ℝ Φ x = l.prod (fderiv ℝ P x) :=
    (l.hasFDerivAt.prodMk ((hP.contDiffAt (hp.isOpen.mem_nhds hx)).differentiableAt (by simp)).hasFDerivAt).fderiv
  have hPu {x : E3} (hx : x ∈ N) : fderiv ℝ P x (u x) = 0 := by
    rw [dP hx]
    exact Prod.ext (hp.u_F hx) (hp.u_G hx)
  have hl : l (u p) = 1 := by
    change inner ℝ (B p) (u p) = 1
    rw [real_inner_comm]
    exact hp.inner_eq_one _ hpN
  let D := fderiv ℝ Φ p
  have hsurj : Function.Surjective D := by
    rintro ⟨r,q⟩
    obtain ⟨v,hv⟩ := fieldFG_deriv_surjective hw q
    have hq : fderiv ℝ P p v = q := by rwa [dP hpN]
    refine ⟨v + (r - l v) • u p, ?_⟩
    change fderiv ℝ Φ p _ = _
    rw [dΦ hpN, ContinuousLinearMap.prod_apply]
    simp [map_add, map_smul, hl, hPu hpN, hq]
  have hdim : Module.finrank ℝ E3 = Module.finrank ℝ (ℝ × (ℝ × ℝ)) := by simp [Module.finrank_prod]
  have hinj := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank (f := D.toLinearMap) hdim).2 hsurj
  let e := ContinuousLinearEquiv.ofBijective D (LinearMap.ker_eq_bot.mpr hinj) (LinearMap.range_eq_top.mpr hsurj)
  have he : HasFDerivAt Φ (e : E3 →L[ℝ] ℝ × (ℝ × ℝ)) p := by
    simpa [e, D, ContinuousLinearEquiv.coe_ofBijective] using ((hΦ.contDiffAt hn).differentiableAt (by simp)).hasFDerivAt
  have hln : ∀ᶠ x in 𝓝 p, l (u x) ≠ 0 :=
    (l.continuous.continuousAt.comp (hp.differentiableAt_u hpN).continuousAt).eventually_ne (show l (u p) ≠ 0 by rw [hl]; exact one_ne_zero)
  let V := fun x => (l (u x))⁻¹ • u x
  have hv : ∀ᶠ x in 𝓝 p, fderiv ℝ Φ x (V x) = (1,0) ∧ fderiv ℝ J x (V x) = 0 := by
    filter_upwards [hn,hln] with x hx hlx
    have hj : fderiv ℝ J x (u x) = 0 := by
      have hn' := hp.isOpen.mem_nhds hx
      have hd := ((hp.contDiffOn_H.contDiffAt hn').differentiableAt (by simp)).hasFDerivAt.prodMk
        ((hp.contDiffOn_W.contDiffAt hn').differentiableAt (by simp)).hasFDerivAt
      change fderiv ℝ (fun y => (fieldH B y, fieldW B y)) x (u x) = 0
      rw [hd.fderiv]
      exact Prod.ext (hp.u_H hx) (hp.u_W hx)
    simp [V, dΦ hx, ContinuousLinearMap.prod_apply, map_smul, hPu hx, hj, hlx]
  obtain ⟨j, hj, hjEq⟩ := local_factor_of_invariant (hΦ.contDiffAt hn) (hJ.contDiffAt hn) he hv
  have hpcoord : (Φ p).2 = (1,0) := Prod.ext hF hG
  rw [hpcoord] at hj
  have heq := hjEq.self_of_nhds
  rw [hpcoord] at heq
  have hnon := ((hp.contDiffOn_W.contDiffAt hn).continuousAt).eventually_ne hw
  obtain ⟨U, hU, ho, hmem⟩ := mem_nhds_iff.mp (hjEq.and hnon)
  refine ⟨U, (fun q => (j q).1), (fun q => (j q).2), hmem, ho, fun x hx => (hU hx).2,
    fun x hx => congrArg Prod.fst (hU hx).1, fun x hx => congrArg Prod.snd (hU hx).1, hj.fst, hj.snd, ?_⟩
  exact fun hz => hw ((congrArg Prod.snd heq).trans hz)

end QS
