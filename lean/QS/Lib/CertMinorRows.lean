module

public import QS.Lib.CertMinorBarrett
public import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Packed
open ModArith

@[expose] def dot {p : ℕ} (ds : List ℕ) (u : List (ZMod p)) : ZMod p :=
  (List.zipWith (fun d v => (d : ZMod p)*v) ds u).sum

@[expose] def Bounded (p : ℕ) (ds : List ℕ) : Prop := ∀ d ∈ ds, d < 2*p

/-- A packed row annihilates a vector in the residue field. The last weight belongs to the salt. -/
@[expose] def Annihilates (p : ℕ) (u : List (ZMod p)) (R : ℕ) : Prop :=
  ∃ ds, ds.length = u.length ∧ Bounded p ds ∧ R = word ds ∧ dot ds u = 0

theorem dot_nil_left {p : ℕ} (u : List (ZMod p)) : dot [] u = 0 := rfl
theorem dot_cons {p : ℕ} (d : ℕ) (ds : List ℕ) (x : ZMod p) (u : List (ZMod p)) :
    dot (d::ds) (x::u) = d*x + dot ds u := rfl

private theorem dot_zero {p : ℕ} (ds : List ℕ) (u : List (ZMod p)) (hu : ∀ v ∈ u, v = 0) : dot ds u = 0 := by
  induction ds generalizing u with
  | nil => rfl
  | cons d ds ih =>
    cases u with
    | nil => rfl
    | cons v u => rw [dot_cons, hu v (by simp), mul_zero, zero_add, ih _ (fun z hz => hu z (by simp [hz]))]

private theorem dot_combine {p a h : ℕ} (hp : 32768 < p) (hp' : p < 65536) (ha : a < 2*p) (hh : h < 2*p)
    (ds ts : List ℕ) (u : List (ZMod p)) (hd : Bounded p ds) (ht : Bounded p ts)
    (hdl : ds.length = u.length) (htl : ts.length = u.length) :
    Bounded p (List.zipWith (combine p a h) ds ts) ∧
    dot (List.zipWith (combine p a h) ds ts) u = a * dot ds u - h * dot ts u := by
  induction u generalizing ds ts with
  | nil => obtain rfl : ds = [] := by simpa using hdl
           obtain rfl : ts = [] := by simpa using htl
           simp [Bounded,dot]
  | cons v u ih =>
    cases ds with
    | nil => simp at hdl
    | cons d ds =>
      cases ts with
      | nil => simp at htl
      | cons t ts =>
        obtain ⟨hb,he⟩ := ih ds ts (fun z hz => hd z (by simp [hz])) (fun z hz => ht z (by simp [hz]))
          (by simpa using hdl) (by simpa using htl)
        have hs := combine_spec (p := p) (by omega) hp' ha hh (hd d (by simp)) (ht t (by simp))
        refine ⟨by simpa [Bounded] using And.intro hs.1 hb, ?_⟩
        simp only [List.zipWith_cons_cons, dot_cons, he, hs.2]; ring

private noncomputable def scan (p N len : ℕ) (rs : List ℕ) : Option (ℕ × ℕ) → Option (List ℕ) :=
  List.rec (fun piv => Option.rec none (fun _ => some []) piv)
    (fun R _ k piv =>
      forceN (Nat.shiftRight R (Nat.mul len slotW)) (fun h =>
        forceN (Nat.land R (Nat.sub (Nat.shiftLeft 1 (Nat.mul len slotW)) 1)) (fun T =>
        Option.rec
          (bif Nat.beq (Nat.mod h p) 0 then consNat T (k none) else k (some (h,T)))
          (fun aP => bif Nat.beq (Nat.mod h p) 0 then consNat T (k piv)
            else forceN (combPk p slotS (scale/p) (slotMask slotW slotS N) aP.1 h T aP.2) (fun R' => consNat R' (k piv))) piv))) rs

private def PivotOK {p : ℕ} (x : ZMod p) (u : List (ZMod p)) : Option (ℕ × ℕ) → Prop
  | none => True
  | some (a,T) => ∃ ts, ts.length = u.length ∧ Bounded p ts ∧ T = word ts ∧ a < 2*p ∧
      (a : ZMod p) ≠ 0 ∧ (a : ZMod p)*x + dot ts u = 0

private theorem consNat_spec {a : ℕ} {rs : Option (List ℕ)} {out : List ℕ} (h : consNat a rs = some out) :
    ∃ l, rs = some l ∧ out = a::l := by
  cases rs <;> simp_all [consNat]

private theorem scan_sound {p : ℕ} [Fact p.Prime] (hp : 32768 < p) (hp' : p < 65536) {N : ℕ}
    (x : ZMod p) (u : List (ZMod p)) (hu : u.length ≤ N) (rs : List ℕ) (piv : Option (ℕ × ℕ))
    (hs : ∀ R ∈ rs, Annihilates p (x::u) R) (hpiv : PivotOK x u piv)
    (out : List ℕ) (hr : scan p N u.length rs piv = some out) :
    (∀ R ∈ out, Annihilates p u R) ∧ ((∀ v ∈ u, v = 0) → x = 0) := by
  induction rs generalizing piv out with
  | nil =>
    cases piv with
    | none => contradiction
    | some z =>
      obtain ⟨a,T⟩ := z
      obtain ⟨ts,_,_,_,_,hn,he⟩ := hpiv
      change some [] = some out at hr
      obtain rfl := Option.some.inj hr
      refine ⟨by simp, fun hv => ?_⟩
      rw [dot_zero _ _ hv, add_zero] at he
      exact (mul_eq_zero.mp he).resolve_left hn
  | cons R rs ih =>
    obtain ⟨ds,hl,hd,rfl,he⟩ := hs R (by simp)
    cases ds with
    | nil => simp at hl
    | cons h ds =>
      have hds : ds.length = u.length := by simpa using hl
      have hh := hd h (by simp)
      have hdt : Bounded p ds := fun d h => hd d (List.mem_cons_of_mem _ h)
      have hrad : ∀ d ∈ ds, d < radix := fun d h => (hdt d h).trans (by unfold radix; omega)
      have hs' := fun R (hr : R ∈ rs) => hs R (List.mem_cons_of_mem _ hr)
      change (h : ZMod p)*x + dot ds u = 0 at he
      have hscan : scan p N u.length (word (h::ds)::rs) piv =
          (match piv with
          | none => if h%p = 0 then consNat (word ds) (scan p N u.length rs none)
                      else scan p N u.length rs (some (h,word ds))
          | some (a,T) => if h%p = 0 then consNat (word ds) (scan p N u.length rs piv)
              else consNat (combPk p slotS (scale/p) (slotMask slotW slotS N) a h (word ds) T)
                (scan p N u.length rs piv)) := by
        have wh := word_head h ds hrad
        have wt := word_tail h ds hrad
        rw [hds] at wh wt
        change word (h::ds) >>> (u.length * slotW) = h at wh
        change word (h::ds) &&& ((1 <<< (u.length * slotW))-1) = word ds at wt
        cases piv with
        | none => by_cases hz : h%p = 0 <;> simp [scan, wh, wt, hz]
        | some z =>
          obtain ⟨a,T⟩ := z
          by_cases hz : h%p = 0 <;> simp [scan, wh, wt, hz]
      rw [hscan] at hr
      have push (v : ℕ) (hv : Annihilates p u v) (hr' : consNat v (scan p N u.length rs piv) = some out) :
          (∀ R ∈ out, Annihilates p u R) ∧ ((∀ v ∈ u, v = 0) → x = 0) := by
        obtain ⟨l,hr'',rfl⟩ := consNat_spec hr'
        have hi := ih piv hs' hpiv l hr''
        exact And.intro (show ∀ R ∈ v :: l, Annihilates p u R by simpa using And.intro hv hi.1) hi.2
      by_cases hz : h%p = 0
      · have hcast : (h : ZMod p) = 0 := by rw [← ZMod.natCast_mod h p, hz, Nat.cast_zero]
        apply push (word ds) ⟨ds,hds,hdt,rfl,by simpa [hcast] using he⟩
        cases piv <;> simpa [hz] using hr
      · have hcast : (h : ZMod p) ≠ 0 := fun h0 => hz (by simpa [ZMod.val_natCast] using congrArg ZMod.val h0)
        cases piv with
        | none => exact ih (some (h,word ds)) hs' ⟨ds,hds,hdt,rfl,hh,hcast,he⟩ _ (by simpa [hz] using hr)
        | some z =>
          obtain ⟨a,T⟩ := z
          obtain ⟨ts,hts,ht,rfl,ha,_,hpe⟩ := hpiv
          let new := List.zipWith (combine p a h) ds ts
          have ⟨hb,hdot⟩ := dot_combine hp hp' ha hh ds ts u hdt ht hds hts
          have hword := word_comb (h := h) hp hp' ha ds ts (hds.trans hts.symm) N (hds ▸ hu) hdt ht
          apply push _ ⟨new, by simp [new,hds,hts], hb, hword, ?_⟩ (by simpa [hz] using hr)
          dsimp [new]; rw [hdot]
          linear_combination (a : ZMod p)*he - (h : ZMod p)*hpe

theorem step_sound {p : ℕ} [Fact p.Prime] (hp : 32768 < p) (hp' : p < 65536) {N : ℕ}
    (x : ZMod p) (u : List (ZMod p)) (hu : u.length ≤ N) (rs out : List ℕ)
    (hs : ∀ R ∈ rs, Annihilates p (x::u) R)
    (hr : stepPkR p slotW slotS (scale/p) (slotMask slotW slotS N) u.length rs = some out) :
    (∀ R ∈ out, Annihilates p u R) ∧ ((∀ v ∈ u, v = 0) → x = 0) :=
  scan_sound hp hp' x u hu rs none hs trivial out hr

end QS.Cert.Packed
