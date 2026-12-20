module

public import QS.Proofs.FlatFrontierFixedTerms

/-! E2b, the two transverse rows of (4). Resolve a into y and u
before any estimates. The e component is exactly P d, including at the
turns, since no inversion of a meridional velocity component is needed. -/

@[expose] public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip
open scoped ContDiff

noncomputable def fields (d : FlatCollar) (G : E3 → E3) (n : ℤ) : Fields where
  y := d.fieldMode (d.frame.y d.departure) n
  d := d.fieldMode (d.frame.d d.departure) n
  e := d.fieldMode (along d.frame.P (d.frame.d d.departure)) n
  p := d.fieldMode (along d.frame.P (along d.frame.P (d.frame.d d.departure))) n
  s := d.sigmaMode G n
  u := d.fieldMode (d.frame.u d.departure) n
  h := d.sourceMode G n

variable {d : FlatCollar} (hv : d.Valid) {ε : ℝ} {G : E3 → E3} (hG : d.IsLevelMap ε G)
    {n : ℤ} (hn : n ≠ 0) {P : Budget} {δ : ℝ} (hp : Pays d δ P)
    {U : Field → Prop} (hu : Accepts ε d.L P U)

include hv

theorem smooth_e :
    ContDiffOn ℝ ∞ (along d.frame.P (d.frame.d d.departure)) d.regularSet :=
  hv.regular.smooth_along hv.regular.smooth_P (hv.regular.smooth_d (smooth_v hv))

include hG hu

theorem term_a (hy : U (fields d G n).y) (hv' : U (fields d G n).u) :
    Term d n U (d.frame.a d.departure) := by
  have ty : Term d n U (d.frame.y d.departure) := ⟨hv.regular.smooth_y (smooth_v hv),hy⟩
  have tv : Term d n U (d.frame.u d.departure) := ⟨hv.regular.smooth_u (smooth_v hv),hv'⟩
  have hs := ty.sub hv hG.le_width hu.toLinear (tv.mul hv hG.le_width hu.toLinear (inv_L hv))
  simpa only [Meridian.y,add_sub_cancel_right] using hs

include hn hp

theorem rowXy (hx : Quad d (remX d))
    (hy : U (fields d G n).y) (hd : U (fields d G n).d) (he : U (fields d G n).e)
    (hv' : U (fields d G n).u) (hh : U (fields d G n).h) :
    U (chartX (fields d G n).y) := by
  have hl := hG.le_width
  have hc := hu.toLinear
  have ta := term_a hv hG hu hy hv'
  have td : Term d n U (d.frame.d d.departure) := ⟨hv.regular.smooth_d (smooth_v hv),hd⟩
  have te : Term d n U (along d.frame.P (d.frame.d d.departure)) := ⟨smooth_e hv,he⟩
  have tv : Term d n U (d.frame.u d.departure) := ⟨hv.regular.smooth_u (smooth_v hv),hv'⟩
  have th : Term d n U d.source :=
    ⟨hv.source_smooth.mono (reg_sub hv),actual hv hG hp hn hv.source_smooth hG.source hu hh⟩
  have t₁ := (te.neg hv hl hc).sub hv hl hc (ta.mul hv hl hc (inv_k hv))
  have t₂ := (t₁.add hv hl hc (td.mul hv hl hc (inv_q hv))).sub hv hl hc
    (th.mul hv hl hc (inv_rho hv))
  have t₃ := (t₂.mul hv hl hc (inv_ell hv)).add hv hl hc (tv.mul hv hl hc (inv_XL hv))
  have t := t₃.add hv hl hc (term_quad hv hp hn hu hx hl)
  refine t.projects_bound hv hc ((projects (hv.regular.smooth_y (smooth_v hv)) n).X hv)
    (xd.regular hG.width (hu.reg hy)) ?_
  intro x hm
  rw [hv.regular.Xy d.source (smooth_v hv) hm, split_X hv hm]

theorem rowXd (ht : Quad d (remT d))
    (hy : U (fields d G n).y) (hd : U (fields d G n).d)
    (hv' : U (fields d G n).u) (hs : U (fields d G n).s) :
    U (chartX (fields d G n).d) := by
  have hl := hG.le_width
  have hc := hu.toLinear
  have ta := term_a hv hG hu hy hv'
  have td : Term d n U (d.frame.d d.departure) := ⟨hv.regular.smooth_d (smooth_v hv),hd⟩
  have tv : Term d n U (d.frame.u d.departure) := ⟨hv.regular.smooth_u (smooth_v hv),hv'⟩
  have ts : Term d n U d.sigmaA :=
    ⟨hv.sigma_smooth.mono (reg_sub hv),actual hv hG hp hn hv.sigma_smooth hG.sigma hu hs⟩
  have tq : Term d n U (d.frame.Q d.departure) :=
    ((ta.mul hv hl hc (inv_t hv)).add hv hl hc
      (td.mul hv hl hc (inv_z hv))).add hv hl hc (tv.R hv hl hc hn)
  have t₁ := (ta.mul hv hl hc (inv_q hv)).add hv hl hc
    (tq.mul hv hl hc ((Invariant.const 1).add (inv_η hv)))
  have t₂ := t₁.add hv hl hc (ts.mul hv hl hc ((Invariant.const 1).add (inv_qT hv)))
  have t := (t₂.add hv hl hc (term_quad hv hp hn hu ht hl)).mul hv hl hc (inv_ell hv).neg
  exact t.projects_bound hv hc ((projects td.smooth n).X hv)
    (xd.regular hG.width (hu.reg hd)) (fun _ hm => normal_D hv hm)

end QS.FlatFixed
