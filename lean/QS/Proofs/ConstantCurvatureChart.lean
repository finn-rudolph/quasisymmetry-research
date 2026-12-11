module

public import QS.Lib.ConstantCurvatureSystem
public import QS.Defs.CertChart
public import QS.Defs.Places
import QS.Proofs.PlaceInduced
import QS.Proofs.TConstCurvOfLeaves
import QS.Proofs.Places
import QS.Proofs.TStarPrimes
import QS.Lib.PositionField
import QS.Lib.CertChart

namespace QS.TStar.FixedCurvature

-- Differentiating and comparing both tangency equations normalizes several chart expressions.
set_option maxHeartbeats 600000 in
public theorem chart_equations (k : Constants ℂ) (I : Ideal ChartRing) [hI : I.IsPrime]
    (hs : IsDStable k I) (ht : ConstMod I (coord .t)) (hj : J k ≤ I) :
    Equations (algebraMap ℚ (FunctionField I)) 1 1 (toFF I ∘ Cert.chartSymbols k) := by
  let F := FunctionField I
  let φ := toFF I
  let y := φ ∘ Cert.chartSymbols k
  obtain ⟨δ, hδ, _⟩ := PlaceInduced.proof k I hI hs F
  have hd (f : ChartRing) : δ (φ f) = φ (D k f) := hδ f
  have hdt : δ (y 0) = 0 := (hd _).trans (toFF_D_eq_zero_of_const hs ht)
  have hTwo : δ (2 : F) = 0 := by simpa only [map_ofNat] using δ.map_algebraMap (2 : ℂ)
  have hdl : δ (y 10) = 0 := δ.map_algebraMap k.dl
  have hhF : δ (y 11) = 0 := δ.map_algebraMap k.hF
  have he := fixed_curvature_sum k I hs ht
  rw [xMean,map_add,map_mul,toFF_complex] at he
  have hd1 := congrArg δ he
  rw [map_add,map_add,δ.leibniz,δ.map_algebraMap,smul_zero] at hd1
  change δ (y 1) + δ (y 2) = δ (y 3) + (_ • δ (y 0) + 0) at hd1
  rw [hdt,smul_zero,zero_add,add_zero] at hd1
  have hsigma : φ (sigma k) = sig 1 y := by simp only [sigma,map_add,map_mul,map_sub,map_ofNat,sig,one_mul]; rfl
  have hfa : δ (y 3) = fa 1 1 y := by
    rw [show δ (y 3) = _ from hd (coord .a),D_coord_a]
    simp only [map_sub,map_pow,map_mul,map_ofNat,fa,one_mul,one_pow,mul_one]; rfl
  have hfc : δ (y 1) = fc 1 1 y := by
    rw [show δ (y 1) = _ from hd (coord .c),D_coord_c,map_mul,map_add,hsigma]
    simp only [fc,one_mul]; rfl
  have hfd : δ (y 2) = fd 1 1 y := by
    rw [show δ (y 2) = _ from hd (coord .d),D_coord_d,map_mul,map_sub,hsigma]
    simp only [fd,one_mul]; rfl
  have htval (T : TermTable) :
      φ (algebraMap ℚ ChartRing T.scale * T.numerator (Cert.chartSymbols k)) = T.eval y := by
    rw [map_mul, RingHom.map_rat_algebraMap, Cert.numerator_map]; rfl
  have hfu : δ (y 4) = Data.D_u.eval y := (hd (coord .u)).trans (by rw [Cert.D_coord]; exact htval _)
  have hfv : δ (y 5) = Data.D_v.eval y := (hd (coord .v)).trans (by rw [Cert.D_coord]; exact htval _)
  have hd2 := congrArg δ hd1
  rw [hfa,hfc,hfd] at hd1 hd2
  have hds : δ (sig 1 y) = 2*(fc 1 1 y - fd 1 1 y) := by
    simp only [sig,one_mul,map_add,δ.leibniz,hdt,hdl,smul_zero,add_zero,zero_add,
      hTwo, map_sub, smul_eq_mul, mul_zero, hfc,hfd]
  have ha2 : δ (fa 1 1 y) = -2*y 3*fa 1 1 y - 2*y 10*y 0*fc 1 1 y := by
    dsimp only [fa] at *
    simp only [one_mul,one_pow,mul_one,map_sub,δ.leibniz_pow,δ.leibniz,hhF,hdt,hdl,
      hTwo,smul_eq_mul,nsmul_eq_mul,zero_mul,mul_zero,zero_add,add_zero,
      pow_one, hfc,hfa]
    ring
  have hc2 : δ (fc 1 1 y) = fc 1 1 y*(y 4+sig 1 y) + y 1*(Data.D_u.eval y + δ (sig 1 y)) := by
    unfold fc
    simp only [one_mul,δ.leibniz,smul_eq_mul,map_add,hfu,hfc]
    unfold fc
    rw [one_mul]
    ring
  have hd2' : δ (fd 1 1 y) = fd 1 1 y*(y 5-sig 1 y) + y 2*(Data.D_v.eval y - δ (sig 1 y)) := by
    unfold fd
    simp only [one_mul,δ.leibniz,smul_eq_mul,map_sub,hfv,hfd]
    unfold fd
    rw [one_mul]
    ring
  rw [map_add,ha2,hc2,hd2',hds] at hd2
  have rows (j : Fin 4) : (rowTable j).eval y = 0 := by
    rw [← htval]
    have h := (toFF_eq_zero_iff_mem I _).2 ((J_le_iff_rows hs).mp hj j)
    rwa [row, Cert.proj_specialize] at h
  change Equations _ 1 1 y
  constructor
  · unfold tangency; linear_combination -hd1
  · simp only [acceleration,scaled_one,one_mul,mul_one]
    linear_combination -hd2
  · rw [scaled_one]; exact rows 0
  · rw [scaled_one]; exact rows 2

end QS.TStar.FixedCurvature
