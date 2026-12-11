module

public import QS.Proofs.FrenetMixedLayer
public import QS.Proofs.RegularSlopeBound
public import QS.Proofs.RegularPolarFaces
public import QS.Proofs.SupercriticalElimination

public section
namespace QS.TStar.RegularChartPoint

open PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

noncomputable abbrev slopeAmp (p : RegularChartPoint k δ ν) := p.beta*(p.t*p.z)

theorem slopeAmp_integral (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0) :
    0 ≤ ν (slopeAmp p) := by
  rw [slopeAmp,ν.map_mul,p.beta_val hd,zero_add]
  exact p.tz_bounded hd p.x_bounded

@[expose] noncomputable def slopeJet (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0) : Jet (valRing ν) :=
  let D := derivValRing δ p.regular
  let l : valRing ν := ⟨p.l,(mem_valRing _ _).mpr p.l_bounded⟩
  let P : valRing ν := ⟨spinLog p,(mem_valRing _ _).mpr (regular_log_derivative p.place δ p.regular _)⟩
  ⟨⟨slopeAmp p,(mem_valRing _ _).mpr (p.slopeAmp_integral hd)⟩,
    ⟨p.x,(mem_valRing _ _).mpr p.x_bounded⟩,l,P,D l,D (D l),D P,D (D P),mapConstants (placeConstants p.place) k⟩

theorem slope_pole (p : RegularChartPoint k δ ν) (hw : ν p.t + 2 • ν p.z < 0) : ν p.z < 0 := by
  by_contra! hz
  exact hw.not_ge (add_nonneg p.positive.le (nsmul_nonneg hz 2))

private theorem slope_motion (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0) (hw : ν p.t + 2 • ν p.z < 0) :
    let j := (p.slopeJet hd).map (resMap ν)
    ∃ d : Derivation ℤ (ResField ν) (ResField ν),
      d j.k.hF = 0 ∧ d j.x = j.k.hF-j.x^2+j.b ∧ d j.b = j.b*(j.p-j.l) ∧
      d j.p = j.dp ∧ d j.l = j.dl := by
  obtain ⟨d,hD⟩ := exists_residue_derivation δ p.regular
  let a := p.slopeJet hd
  let D := derivValRing δ p.regular
  have hz : p.z ≠ 0 := by intro he; have h := p.slope_pole hw; simp [he] at h
  have e : D a.b = a.b*(a.p-a.l) := by
    apply Subtype.ext
    change δ (p.beta*(p.t*p.z)) = p.beta*(p.t*p.z)*(δ p.z/p.z-p.l)
    rw [δ.leibniz,δ.leibniz,p.l_eq_log,show δ p.beta = 0 from δ.map_algebraMap _]
    simp only [smul_eq_mul,mul_zero,add_zero]
    field_simp [p.t_ne,hz] <;> ring
  refine ⟨d,?_,?_,?_,hD a.p,hD a.l⟩
  · change d (resMap ν (placeConstants p.place k.hF)) = _
    rw [hD,show D (placeConstants p.place k.hF) = 0 from Subtype.ext (δ.map_algebraMap _),map_zero]
  · change d (resMap ν a.x) = _
    rw [hD,show D a.x = a.k.hF - a.x^2 + a.b from Subtype.ext p.dx,map_add,map_sub,map_pow]
    rfl
  · change d (resMap ν a.b) = _
    rw [hD,e,map_mul,map_sub]; rfl

private theorem reciprocal_pos {a : F} (ha : ν a < 0) : 0 < ν a⁻¹ := by
  have hn : a ≠ 0 := by rintro rfl; simp at ha
  obtain ⟨i,hi⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hn)
  rw [ν.map_inv,←hi]
  exact WithTop.coe_lt_coe.mpr (neg_pos.mpr (WithTop.coe_lt_coe.mp (hi ▸ ha)))

/-- The C₃ face at any pole of tz² uses βtz as the bounded amplitude. -/
theorem slope_radial_face (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hw : ν p.t + 2 • ν p.z < 0) :
    let j := (p.slopeJet hd).map (resMap ν)
    SupercriticalSlope.radial j.x j.l j.p j.b j.k.hF j.dp = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let : CharZero (ResField ν) := charZero_resField p.place
  let O := valRing ν
  let lift (v : F) (hv : 0 ≤ ν v) : O := ⟨v,(mem_valRing _ _).mpr hv⟩
  let a := p.slopeJet hd
  let C := placeConstants p.place
  let D := derivValRing δ p.regular
  let q := resMap ν
  let e := C (-(k.dl/2))
  let t := lift _ p.positive.le
  have hz := p.slope_pole hw
  have hn : p.z ≠ 0 := by intro he; simp [he] at hz
  have hr : 0 < ν (p.t*p.z^2)⁻¹ := reciprocal_pos (by rwa [ν.map_mul,ν.map_pow])
  let r := lift _ hr.le
  let s := p.spinParameter hz
  let S := a.x - C (1/2)*a.l
  let M := 1 + (2*a.x-a.l+e*t)*s
  let N := -1 + (2*a.x-a.l-e*t)*s
  let U := lift _ (regular_log_derivative p.place δ p.regular p.c)
  let V := lift _ (regular_log_derivative p.place δ p.regular p.d)
  have hS : (S:F) = p.c+p.d := by
    change p.x-algebraMap ℂ F (1/2)*p.l = _
    rw [map_div₀,map_ofNat,map_one,p.l_eq_sum]; ring
  have hM : (M:F) = 4*p.c/p.z := by
    change 1+(2*p.x-p.l+p.beta*p.t)*p.z⁻¹ = _
    field_simp
    rw [p.z_eq_diff,p.l_eq_sum]; ring
  have hN : (N:F) = 4*p.d/p.z := by
    change -1+(2*p.x-p.l-p.beta*p.t)*p.z⁻¹ = _
    field_simp
    rw [p.z_eq_diff,p.l_eq_sum]; ring
  have hA : (a.b:F)+p.beta^2*p.t^2 = 2*p.beta*p.t*(p.c-p.d) := by
    change p.beta*(p.t*p.z)+_ = _
    rw [p.z_eq_diff]; ring
  let btY := C (1/2)*(a.b+e^2*t^2)
  have hY : (btY:F) = p.beta*p.t*(p.c-p.d) := by
    change algebraMap ℂ F (1/2)*((a.b:F)+p.beta^2*p.t^2) = _
    rw [hA,map_div₀,map_one,map_ofNat]; ring
  let base := D S + 3*S*a.x + 2*a.k.hF*a.k.omG*a.x - 5*a.k.hF + a.k.hFF +
    (a.k.omF-4)*a.x^2 + e^2*t^2*(4-a.k.omF-4*S*a.k.omG) +
    btY*(4*a.k.omF+4*a.k.omG*a.x-18)
  let tailRow := -8*(U+V)^2 + 4*(U+V)*e*t-16*(U+V)*S-4*(U+V)*a.x-
    8*V*e*t-8*D (U+V)+16*e^2*t^2-24*btY+8*S*a.x+4*a.k.hF
  have eq : 16*r*base + M*N*tailRow = 0 := by
    apply Subtype.ext
    change 16*(p.t*p.z^2)⁻¹*(base:F) + (M:F)*(N:F)*(tailRow:F) = 0
    rw [hM,hN]
    have ders : ((D S : O) : F) = p.c*p.logC+p.d*p.logD := by
      change δ (S:F) = _
      rw [hS,map_add,logC,logD]; field_simp [p.c_ne,p.d_ne]
    have vb := p.velocityRow_zero
    unfold velocityRow at vb
    change 16*_*(((D S : O):F) + 3*(S:F)*p.x +
      2*algebraMap ℂ F k.hF*algebraMap ℂ F k.omG*p.x - 5*algebraMap ℂ F k.hF +
      algebraMap ℂ F k.hFF + (algebraMap ℂ F k.omF-4)*p.x^2 +
      p.beta^2*p.t^2*(4-algebraMap ℂ F k.omF-4*(S:F)*algebraMap ℂ F k.omG) +
      (btY:F)*(4*algebraMap ℂ F k.omF+4*algebraMap ℂ F k.omG*p.x-18)) +
      _*(-8*(p.logC+p.logD)^2+4*(p.logC+p.logD)*p.beta*p.t-16*(p.logC+p.logD)*(S:F)-
      4*(p.logC+p.logD)*p.x-8*p.logD*p.beta*p.t-8*δ (p.logC+p.logD)+16*p.beta^2*p.t^2-
      24*(btY:F)+8*(S:F)*p.x+4*algebraMap ℂ F k.hF) = 0
    rw [ders,hS,hY]
    field_simp [p.t_ne,hn]
    linear_combination 16*vb
  have hs : q s = 0 := (resMap_eq_zero_iff _).mpr (p.inv_spin_pos hz)
  have hm : q M = 1 := by simp [M,map_ofNat,hs]
  have hnm : q N = -1 := by simp [N,map_ofNat,hs]
  have z := congrArg q eq
  simp only [map_add,map_mul,map_zero,map_ofNat,show q r = 0 from (resMap_eq_zero_iff _).mpr hr,
    mul_zero,zero_mul,zero_add,hm,hnm,one_mul,neg_one_mul,neg_eq_zero] at z
  obtain ⟨d,hd'⟩ := exists_residue_derivation δ p.regular
  have dlog (w u f : F) (hf : f ≠ 0) (h : w = 4*f/p.z) (hu : u = δ f/f) :
      δ w = w*(u-spinLog p) := by
    rw [h,hu,δ.leibniz_div,δ.leibniz,show δ (4:F) = 0 from δ.map_natCast 4]
    simp only [smul_eq_mul,mul_zero,add_zero,spinLog]
    field_simp [hf,hn] <;> ring
  have hu : q U = q a.p := by
    have hdm := hd' M
    erw [hm,d.map_one_eq_zero,show D M = M*(U-a.p) from Subtype.ext (dlog _ _ _ p.c_ne hM rfl),
      map_mul,map_sub,hm,one_mul] at hdm
    exact sub_eq_zero.mp hdm.symm
  have hv : q V = q a.p := by
    have hdn := hd' N
    erw [hnm,map_neg,d.map_one_eq_zero,neg_zero,show D N = N*(V-a.p) from
      Subtype.ext (dlog _ _ _ p.d_ne hN rfl),map_mul,map_sub,hnm,neg_one_mul] at hdn
    exact sub_eq_zero.mp (neg_eq_zero.mp hdn.symm)
  have hdSum : q (D (U+V)) = q a.dp + q a.dp := by
    erw [←hd',map_add,hu,hv,map_add,hd']
    rfl
  have ht : q t = 0 := (resMap_eq_zero_iff _).mpr p.positive
  have hs2 : 2*q S = 2*q a.x-q a.l := by
    rw [←map_ofNat q 2,←map_mul,←map_mul,←map_sub]
    apply congrArg q
    apply Subtype.ext
    change 2*(S:F) = 2*p.x-p.l
    rw [hS,p.l_eq_sum]; ring
  have hY2 : 2*q btY = q a.b := by
    have eqY : 2*btY = a.b+e^2*t^2 := by
      apply Subtype.ext
      change 2*(btY:F) = (a.b:F)+p.beta^2*p.t^2
      rw [hA,hY]; ring
    rw [←map_ofNat q 2,←map_mul,eqY,map_add,map_mul,map_pow,map_pow,ht,zero_pow (by decide),mul_zero,add_zero]
  have hduv : q (D U) + q (D V) = q a.dp + q a.dp := by simpa only [map_add] using hdSum
  change q tailRow = 0 at z
  simp only [tailRow,map_add,map_sub,map_mul,map_pow,map_neg,map_ofNat,ht,hu,hv,hduv,mul_zero,
    zero_pow (by decide : 2 ≠ 0),add_zero,sub_zero] at z
  change SupercriticalSlope.radial (q a.x) (q a.l) (q a.p) (q a.b) (q a.k.hF) (q a.dp) = 0
  unfold SupercriticalSlope.radial
  linear_combination z/2 + (8*q a.p-2*q a.x)*hs2 + 6*hY2

private theorem higher_integral (p : RegularChartPoint k δ ν) (i : ℕ) :
    0 ≤ ν (Frenet.Expansion.coords p (i+2)) := by
  have iter (f : F) (hf : 0 ≤ ν f) (j : ℕ) : 0 ≤ ν (δ^[j] f) := by
    induction j with
    | zero => exact hf
    | succ j ih => rw [Function.iterate_succ_apply']; exact p.regular.1 _ ih
  have hP := regular_log_derivative p.place δ p.regular p.z
  by_cases hi : i < 29
  · interval_cases i <;> first
      | exact p.x_bounded
      | exact p.l_bounded
      | exact hP
      | exact place_const_nonneg p.place _
      | exact iter _ p.l_bounded _
      | exact iter _ hP _
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 29 ≤ i)
    rw [Nat.add_comm 29 j]
    change 0 ≤ ν 0
    simp

private noncomputable def faceCoords (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hr : 0 < ν (p.t*p.z^2)⁻¹) : ℕ → valRing ν
  | 0 => ⟨p.t*p.z,(mem_valRing _ _).mpr (p.tz_bounded hd p.x_bounded)⟩
  | 1 => ⟨(p.t*p.z^2)⁻¹,(mem_valRing _ _).mpr hr.le⟩
  | i+2 => ⟨Frenet.Expansion.coords p (i+2),(mem_valRing _ _).mpr (higher_integral p i)⟩

private theorem face_residue (y : ℕ → valRing ν) (hr : 0 < ν (y 1 : F))
    (f r : Cert.CPoly) (a b : ℕ)
    (he : (a:F)*Cert.eval (fun i => (y i : F)) f + b*(y 1 : F)*Cert.eval (fun i => (y i : F)) r = 0)
    (ha : (a : ResField ν) ≠ 0) : Cert.eval (fun i => resMap ν (y i)) f = 0 := by
  let incl := (valRing ν).subtype
  have hO : (a:valRing ν)*Cert.eval y f + b*y 1*Cert.eval y r = 0 := by
    apply Subtype.ext
    change incl ((a:valRing ν)*Cert.eval y f + b*y 1*Cert.eval y r) = incl 0
    simp only [map_add,map_mul,map_natCast,map_zero,Cert.ChartRowCert.map_eval]
    exact he
  have e := congrArg (resMap ν) hO
  simp only [map_add,map_mul,map_natCast,map_zero,show resMap ν (y 1) = 0 from
    (resMap_eq_zero_iff _).mpr hr,mul_zero,zero_mul,add_zero,Cert.ChartRowCert.map_eval] at e
  exact (mul_eq_zero.mp e).resolve_left ha

private theorem face_amplitude (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hr : 0 < ν (p.t*p.z^2)⁻¹) :
    let y := faceCoords p hd hr
    resMap ν (y 0)*resMap ν (y 6) = resMap ν (p.slopeJet hd).b := by
  dsimp only
  rw [←map_mul]
  apply congrArg (resMap ν)
  apply Subtype.ext
  exact mul_comm _ _

/-- The W₁₁ face, normalized by the top spin degree. -/
theorem slope_trace_face (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hw : ν p.t + 2 • ν p.z < 0) :
    let j := (p.slopeJet hd).map (resMap ν)
    SupercriticalSlope.trace j.x j.l j.p j.b j.k.hF j.dp = 0 := by
  have hz : p.z ≠ 0 := by intro he; have h := p.slope_pole hw; simp [he] at h
  have hr : 0 < ν (p.t*p.z^2)⁻¹ := reciprocal_pos (by rwa [ν.map_mul,ν.map_pow])
  let y := faceCoords p hd hr
  obtain ⟨r,he⟩ := Frenet.trace_equation p hz (fun i => (y i : F)) rfl rfl (fun _ => rfl)
  have e := face_residue y hr _ r 1 2 (by simpa only [Nat.cast_one,Nat.cast_ofNat,one_mul] using he) (by simp)
  rw [Frenet.trace_value,face_amplitude p hd hr] at e
  exact e

/-- The W₃₀ face, with the βtz correction retained through the endpoint. -/
theorem slope_mixed_face (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hw : ν p.t + 2 • ν p.z < 0) :
    let j := (p.slopeJet hd).map (resMap ν)
    SupercriticalSlope.mixed j.x j.l j.p j.b j.k.hF j.dl j.dp = 0 := by
  let : CharZero (ResField ν) := charZero_resField p.place
  have hz : p.z ≠ 0 := by intro he; have h := p.slope_pole hw; simp [he] at h
  have hr : 0 < ν (p.t*p.z^2)⁻¹ := reciprocal_pos (by rwa [ν.map_mul,ν.map_pow])
  let y := faceCoords p hd hr
  obtain ⟨r,he⟩ := Frenet.mixed_equation p hz (fun i => (y i : F)) rfl rfl (fun _ => rfl)
  have e := face_residue y hr _ r 2 1 (by simpa only [Nat.cast_one,Nat.cast_ofNat,one_mul] using he) (by norm_num)
  rw [Frenet.mixed_value,face_amplitude p hd hr] at e
  exact e

theorem half_bound (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) : 0 ≤ ν p.t + 2 • ν p.z := by
  by_contra! hw
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let : CharZero (ResField ν) := charZero_resField p.place
  let a := p.slopeJet hd
  let j := a.map (resMap ν)
  obtain ⟨d,dh,dx,db,dp,dl⟩ := p.slope_motion hd hw
  apply SupercriticalSlope.impossible d k.hF j.x j.l j.p j.b
    (hx.transcendental_residue p.place a.x) dh dx db
  · erw [show d j.p = j.dp from dp]; exact p.slope_radial_face hd hw
  · erw [show d j.p = j.dp from dp]; exact p.slope_trace_face hd hw
  · erw [show d j.p = j.dp from dp,show d j.l = j.dl from dl]; exact p.slope_mixed_face hd hw

end QS.TStar.RegularChartPoint
