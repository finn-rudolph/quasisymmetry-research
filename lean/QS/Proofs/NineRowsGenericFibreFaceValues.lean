module

public import QS.Proofs.NineRowsGenericFibreFaces
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The three weighted initial systems have no projective residue point.
The axial minor has its common factor h removed before specialization. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Polynomial TStar.Grading
noncomputable section

def binaryForm {K : Type} [CommRing K] (x : ℕ → K) (U V : K) : List CPoly → K
  | [] => 0
  | p::ps => Cert.eval x p*V^ps.length + U*binaryForm x U V ps

theorem binary_affine {K : Type} [Field K] (x : ℕ → K) (U V : K) (hV : V ≠ 0) (ps : List CPoly) :
    binaryForm x U V ps = V^(ps.length-1)*(upolyOver x ps).eval (U/V) := by
  induction ps with
  | nil => simp [binaryForm,upolyOver]
  | cons p ps ih =>
    have he : upolyOver x (p::ps) = C (Cert.eval x p)+X*upolyOver x ps := rfl
    cases ps with
    | nil => simp [binaryForm,upolyOver]
    | cons q l =>
      rw [binaryForm,ih,he,eval_add,eval_C,eval_mul,eval_X]
      simp only [List.length_cons,Nat.add_sub_cancel,pow_succ]
      field_simp <;> ring

def kBinaryP {K : Type} [Field K] (s t : K) :=
  (42245543994977157120/49 : K)*s^2+(1058599010304/245 : K)*s*t+(81/16 : K)*t^2

def kBinaryQ {K : Type} [Field K] (s t : K) :=
  -(533313500219965440/7 : K)*s-(14487026688/35 : K)*t

theorem k_binary_excludes {K : Type} [Field K] [CharZero K] (k Z H : K) (hk : k ≠ 0)
    (hZH : Z ≠ 0 ∨ H ≠ 0) (hp : kBinaryP (H^4) (k*Z^5) = 0)
    (hq : H^3*kBinaryQ (H^4) (k*Z^5) = 0) : False := by
  by_cases hz : Z=0
  · subst Z
    have hh := hZH.resolve_left (fun f => f rfl)
    simp [kBinaryP,hh] at hp
  have ht : k*Z^5 ≠ 0 := mul_ne_zero hk (pow_ne_zero _ hz)
  by_cases hh : H=0
  · subst H
    simp [kBinaryP,hk,hz] at hp
  let S := H^4
  let T := k*Z^5
  apply kface_no_common (S/T)
  constructor
  · have he : T^2*kFaceP (S/T) = kBinaryP S T := by
      unfold kFaceP kBinaryP
      field_simp [show T≠0 from ht]
      <;> ring
    exact (mul_eq_zero.mp (he.trans hp)).resolve_left (pow_ne_zero _ ht)
  · have he : T*kFaceQ (S/T) = kBinaryQ S T := by
      unfold kFaceQ kBinaryQ
      field_simp [show T≠0 from ht]
      <;> ring
    exact (mul_eq_zero.mp (he.trans ((mul_eq_zero.mp hq).resolve_left (pow_ne_zero _ hh)))).resolve_left ht

theorem g_infinity {K : Type} [Field K] [CharZero K] (d : Direction) (g H : K) (hh : H≠0) :
    binaryForm (fun _ => g) (H^2) 0 d.eliminant.f ≠ 0 := by
  cases d <;> simp [Direction.eliminant,Data.C8.res135,Data.NZeroC8Res123.cert,binaryForm,
    Cert.eval_cons,Cert.eval_nil,Cert.mono_zero,hh]

theorem first_at_zero {K : Type} [CommRing K] (x : ℕ → K) (l : List CPoly) (z : K) (hl : l ≠ []) :
    binaryForm x 0 z l = Cert.eval x (l.headD []) * z^(l.length-1) := by
  cases l with
  | nil => contradiction
  | cons => simp [binaryForm]

open Classical in
def collisionFaces {K : Type} [Field K] (d : Direction) (g k Z H : K) : K × K :=
  if k ≠ 0 then (kBinaryP (H^4) (k*Z^5), H^3*kBinaryQ (H^4) (k*Z^5))
  else (binaryForm (fun _ => g) (H^2) (Z^3) d.eliminant.f,
    (if g=0 then 1 else H)*binaryForm (fun _ => g) (H^2) (Z^3) d.eliminant.g)

theorem admissible_faces_exclude {K : Type} [Field K] [CharZero K] (σ : ℂ →+* K) (d : Direction)
    (k : TStar.Constants ℂ) (ha : d.admissible k) (Z H : K) (hZH : Z≠0 ∨ H≠0)
    (hp : collisionFaces d (σ (profileG k)) (σ (profileK k)) Z H = (0,0)) : False := by
  let g := σ (profileG k)
  by_cases hk : profileK k ≠ 0
  · have hn := (map_ne_zero σ).mpr hk
    rw [collisionFaces,if_pos hn,Prod.mk.injEq] at hp
    exact k_binary_excludes _ _ _ hn hZH hp.1 hp.2
  have hk0 := not_ne_iff.mp hk
  rw [collisionFaces,hk0,map_zero,if_neg (not_not.mpr rfl),Prod.mk.injEq] at hp
  by_cases hz : Z=0
  · subst Z
    exact g_infinity d g H (hZH.resolve_left (fun f => f rfl)) (by simpa using hp.1)
  let P := upolyOver (fun _ => g) d.eliminant.f
  let Q := upolyOver (fun _ => g) d.eliminant.g
  let Y := H^2/Z^3
  have hZ := pow_ne_zero 3 hz
  have hp' : P.eval Y = 0 := by
    have he := (binary_affine (fun _ => g) (H^2) (Z^3) hZ d.eliminant.f).symm.trans hp.1
    exact (mul_eq_zero.mp he).resolve_left (pow_ne_zero _ hZ)
  have hq' (h : binaryForm (fun _ => g) (H^2) (Z^3) d.eliminant.g = 0) : Q.eval Y = 0 := by
    have he := (binary_affine (fun _ => g) (H^2) (Z^3) hZ d.eliminant.g).symm.trans h
    exact (mul_eq_zero.mp he).resolve_left (pow_ne_zero _ hZ)
  by_cases hg : profileG k=0
  · have hd : d = .d135 := by simpa [Direction.admissible,hk,hg] using ha
    subst d
    have hg0 : g=0 := by simp [g,hg]
    have hq := hq' (by simpa [g,hg] using hp.2)
    change (upolyOver (fun _ => g) _).eval Y = 0 at hp' hq
    rw [hg0] at hp' hq
    exact (axial_guard (K := K)).2 Y ⟨hp',hq⟩
  have hguard : elimEval (fun _ => profileG k) d.guard ≠ 0 := by simpa [Direction.admissible,hk,hg] using ha
  have he := (map_ne_zero σ).mpr hguard
  rw [map_elim] at he
  obtain ⟨hr,hc⟩ := guard_factors g d he
  have hh : H ≠ 0 := by
    rintro rfl
    have hn : d.eliminant.f ≠ [] := by cases d <;> decide
    have E : binaryForm (fun _ => g) 0 (Z^3) d.eliminant.f = 0 := by simpa using hp.1
    rw [first_at_zero _ _ _ hn] at E
    exact mul_ne_zero hc (pow_ne_zero _ hZ) E
  have hG := (map_ne_zero σ).mpr hg
  have hq := (mul_eq_zero.mp hp.2).resolve_left (by simpa [hG] using hh)
  exact no_common_face_root d g hr Y ⟨hp',hq' hq⟩

end
end QS.NineRowsGenericFibreProof
