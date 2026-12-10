module

public import QS.Statements.CertTwistClearSound
import QS.Lib.CertTwistedLetters
import QS.Lib.CertTwistedSubstitution
import Mathlib.Tactic.Ring

namespace QS

open Cert Cert.Place TStar

public theorem CertTwistClearSound.proof : CertTwistClearSound := by
  intro c hc k
  change c.result.qeval (clearingLetters k true) = _ * coord .c ^ _ * coord .d ^ _ * coord .t ^ _ *
    c.source.qeval (clearingLetters k false)
  simp only [checkClearing, Id.run] at hc
  split at hc
  · contradiction
  rename_i h
  simp only [Bool.not_eq_true', Bool.not_eq_false, Bool.and_eq_true, decide_eq_true_eq] at h
  split at hc
  · contradiction
  split at hc <;> try contradiction
  rename_i p hp
  split at hc <;> try contradiction
  rename_i cp hcp
  split at hc <;> try contradiction
  rename_i dp hdp
  split at hc <;> try contradiction
  rename_i tp htp
  let x := clearingLetters k true
  have hd := pairsValid_distinct (ps := twistPairs) (n := 24) (by decide)
  have hx := clearingPairs k
  obtain ⟨pd, ep⟩ := substitute_spec x hd hx twistImage_den h.1.1.1.2 hp
  rw [show (fun j => (twistImage j).qeval x) = clearingLetters k false from funext (twistImage_eval k)] at ep
  obtain ⟨cd, ec⟩ := times_spec x hd hx (show 0 < (Poly.variable 1).den by decide) pd hcp
  obtain ⟨dd, ed⟩ := times_spec x hd hx (show 0 < (Poly.variable 2).den by decide) cd hdp
  obtain ⟨td, et⟩ := times_spec x hd hx (show 0 < (Poly.variable 0).den by decide) dd htp
  have hr : c.result.valid c.arity = true := h.1.1.2
  simp only [Poly.valid, Bool.and_eq_true, decide_eq_true_eq] at hr
  have he := qeval_equal x (p := ⟨(tp.scale c.scaleNum).num,tp.den*c.scaleDen⟩)
    (Nat.mul_pos td h.2) hr.1 hc
  have esc : (Poly.mk (tp.scale c.scaleNum).num (tp.den*c.scaleDen)).qeval x =
      algebraMap ℚ ChartRing ((c.scaleNum : ℚ) / c.scaleDen) * tp.qeval x := by
    simp [Poly.qeval, eval_scale_num, div_eq_mul_inv, mul_comm, mul_assoc, mul_left_comm]
  change c.result.qeval x = _
  rw [← he, esc, et, ed, ec, ep, qeval_variable, qeval_variable, qeval_variable]
  change _ * (_ * coord .c ^ _ * coord .d ^ _ * coord .t ^ _) = _
  ring

end QS
