module

public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Checking integer polynomial identities by successive large integer evaluations.
At each variable an integer root larger than the sum of absolute coefficients
forces the whole univariate polynomial to vanish. This yields a full integer
grid, which interpolates over any characteristic-zero domain. -/

@[expose] public section
namespace QS.IntegerPolynomialIdentity

inductive Expr (n : ℕ) where
  | lit (c : ℤ)
  | var (i : Fin n)
  | add (f g : Expr n)
  | mul (f g : Expr n)

namespace Expr
variable {n : ℕ}

def eval {R : Type*} [CommRing R] (x : Fin n → R) : Expr n → R
  | .lit c => c
  | .var i => x i
  | .add f g => f.eval x + g.eval x
  | .mul f g => f.eval x * g.eval x

def bound (x : Fin n → ℕ) : Expr n → ℕ
  | .lit c => c.natAbs
  | .var i => x i
  | .add f g => f.bound x + g.bound x
  | .mul f g => f.bound x * g.bound x

def degree : Expr n → ℕ
  | .lit _ => 0
  | .var _ => 1
  | .add f g => max f.degree g.degree
  | .mul f g => f.degree + g.degree

theorem map_eval {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    (x : Fin n → R) (e : Expr n) : φ (e.eval x) = e.eval (fun i => φ (x i)) := by
  induction e <;> simp_all [eval]

private theorem degree_eval {R : Type*} [CommRing R] (x : Fin n → Polynomial R)
    (h : ∀ i, (x i).natDegree ≤ 1) (e : Expr n) : (e.eval x).natDegree ≤ e.degree := by
  induction e with
  | lit => simp [eval,degree]
  | var => apply h
  | add _ _ hf hg => exact (Polynomial.natDegree_add_le ..).trans (max_le_max hf hg)
  | mul _ _ hf hg => exact (Polynomial.natDegree_mul_le ..).trans (Nat.add_le_add hf hg)

/- The unexpanded list of signed monomials is only used in the soundness proof. -/
private abbrev Terms := List (ℤ × ℕ)
private def mass (p : Terms) : ℕ := (p.map fun t => t.1.natAbs).sum
private def value (z : ℤ) (p : Terms) : ℤ := (p.map fun t => t.1*z^t.2).sum
private def expand (v : Fin n → ℤ × ℕ) : Expr n → Terms
  | .lit c => [(c,0)]
  | .var i => [v i]
  | .add f g => expand v f ++ expand v g
  | .mul f g => (expand v f).flatMap fun a =>
      (expand v g).map fun b => (a.1*b.1,a.2+b.2)

private theorem mass_prod (p q : Terms) :
    mass (p.flatMap fun a => q.map fun b => (a.1*b.1,a.2+b.2)) = mass p * mass q := by
  induction p with
  | nil => simp [mass]
  | cons a p hp =>
    have ha : mass (q.map fun b => (a.1*b.1,a.2+b.2)) = a.1.natAbs * mass q := by
      clear hp
      induction q with
      | nil => simp [mass]
      | cons t q ih => simpa [mass,Int.natAbs_mul,Nat.mul_add] using congrArg (a.1.natAbs*t.1.natAbs + ·) ih
    simpa [mass,List.map_append,List.sum_append,Nat.add_mul] using congrArg₂ (· + ·) ha hp

private theorem value_prod (z : ℤ) (p q : Terms) :
    value z (p.flatMap fun a => q.map fun b => (a.1*b.1,a.2+b.2)) = value z p * value z q := by
  induction p with
  | nil => simp [value]
  | cons a p hp =>
    have ha : value z (q.map fun b => (a.1*b.1,a.2+b.2)) = (a.1*z^a.2) * value z q := by
      clear hp
      induction q with
      | nil => simp [value]
      | cons t q ih =>
        simp only [List.map_cons,value,List.sum_cons,pow_add,mul_add] at ih ⊢
        rw [ih]
        ring
    simpa [value,List.map_append,List.sum_append,add_mul] using congrArg₂ (· + ·) ha hp

private theorem mass_expand (v : Fin n → ℤ × ℕ) (e : Expr n) :
    mass (expand v e) = e.bound (fun i => (v i).1.natAbs) := by
  induction e with
  | lit | var => simp [mass,expand,bound]
  | add f g hf hg => simpa [mass,expand,bound] using congrArg₂ (· + ·) hf hg
  | mul f g hf hg => rw [expand,mass_prod,hf,hg,bound]

private theorem value_expand (v : Fin n → ℤ × ℕ) (e : Expr n) (z : ℤ) :
    value z (expand v e) = e.eval (fun i => (v i).1*z^(v i).2) := by
  induction e with
  | lit | var => simp [value,expand,eval]
  | add f g hf hg => simpa [value,expand,eval] using congrArg₂ (· + ·) hf hg
  | mul f g hf hg => rw [expand,value_prod,hf,hg,eval]

private def high (p : Terms) : Terms := p.filterMap fun (c,m) =>
  match m with | 0 => none | d+1 => some (c,d)
private def low (p : Terms) : ℤ := (p.map fun t => if t.2 = 0 then t.1 else 0).sum

private theorem split (p : Terms) (z : ℤ) : value z p = low p + z * value z (high p) := by
  induction p with
  | nil => simp [value,low,high]
  | cons a p ih =>
    obtain ⟨c,_|d⟩ := a <;> simp [value,low,high,pow_succ,mul_add] at ih ⊢ <;> linarith only [ih]

private theorem low_mass (p : Terms) : (low p).natAbs ≤ mass p := by
  induction p with
  | nil => simp [mass,low]
  | cons a p ih =>
    change (ite (a.2 = 0) a.1 0 + low p).natAbs ≤ a.1.natAbs + mass p
    split_ifs
    · exact (Int.natAbs_add_le ..).trans (Nat.add_le_add_left ih _)
    · simpa using ih.trans (Nat.le_add_left _ _)

private theorem high_mass (p : Terms) : mass (high p) ≤ mass p := by
  induction p with
  | nil => simp [mass,high]
  | cons a p ih =>
    obtain ⟨c,_|d⟩ := a <;> simp [mass,high] at ih ⊢ <;> omega

private theorem root_bound (d : ℕ) (p : Terms) (hm : ∀ t ∈ p, t.2 < d)
    (z : ℕ) (h : mass p < z) (hz : value z p = 0) (u : ℤ) : value u p = 0 := by
  induction d generalizing p with
  | zero =>
    have he : p = [] := List.eq_nil_iff_forall_not_mem.mpr (fun a ha => by have := hm a ha; omega)
    simp [he,value]
  | succ d ih =>
    rw [split] at hz ⊢
    have hdvd : (z : ℤ) ∣ low p := ⟨-value z (high p),by linarith only [hz]⟩
    have hl : low p = 0 := by
      by_contra hn
      have hh := Int.natAbs_le_of_dvd_ne_zero hdvd hn
      exact (lt_of_le_of_lt (low_mass p) h).not_ge hh
    have hzp : (z : ℤ) ≠ 0 := by exact_mod_cast (lt_of_le_of_lt (Nat.zero_le _) h).ne'
    rw [hl,zero_add] at hz ⊢
    apply mul_eq_zero_of_right
    apply ih (high p) _ ((high_mass p).trans_lt h) ((mul_eq_zero.mp hz).resolve_left hzp)
    intro a ha
    obtain ⟨⟨c,_|d'⟩,hc,hh⟩ := List.mem_filterMap.mp ha
    · contradiction
    · obtain rfl := Option.some.inj hh
      have := hm _ hc
      simpa using this

private theorem bound_mono (e : Expr n) {v w : Fin n → ℕ} (h : ∀ i, v i ≤ w i) :
    e.bound v ≤ e.bound w := by
  induction e with
  | lit => rfl
  | var i => exact h i
  | add _ _ hf hg => exact Nat.add_le_add hf hg
  | mul _ _ hf hg => exact Nat.mul_le_mul hf hg

private theorem release_coord (e : Expr n) (x : Fin n → ℤ) (i : Fin n) (z : ℕ)
    (h : e.bound (fun j => if j = i then 1 else (x j).natAbs) < z)
    (he : e.eval (Function.update x i (z : ℤ)) = 0) (u : ℤ) :
    e.eval (Function.update x i u) = 0 := by
  let v (j : Fin n) : ℤ × ℕ := if j = i then (1,1) else (x j,0)
  have hv (w : ℤ) : (fun j => (v j).1 * w^(v j).2) = Function.update x i w := by
    funext j; by_cases hji : j = i <;> simp [v,hji,Function.update]
  let p := expand v e
  have hm : mass p < z := by
    rw [mass_expand]
    convert h using 2
    funext j; by_cases hji : j = i <;> simp [v,hji]
  have hr : value z p = 0 := by rwa [value_expand,hv]
  have hu := root_bound ((p.map Prod.snd).sum + 1) p (fun t ht => Nat.lt_succ_of_le
    (List.single_le_sum (fun v _ => Nat.zero_le v) _ (List.mem_map.mpr ⟨t,ht,rfl⟩))) z hm hr u
  rwa [value_expand,hv] at hu

/-- Every variable is checked against the full absolute coefficient bound for
the other coordinates, including all interpolation-grid choices. -/
def checks (e : Expr n) (z : Fin n → ℕ) : Prop :=
  (∀ i, e.bound (fun j => if j = i then 1 else if j < i then z j else e.degree) < z i) ∧
  e.eval (fun i => (z i : ℤ)) = 0

theorem identity {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (e : Expr n) (z : Fin n → ℕ)
    (h : e.checks z) (x : Fin n → R) : e.eval x = 0 := by
  classical
  have grid (u : Fin n → ℕ) (hu : ∀ i, u i ≤ e.degree) : e.eval (fun j => (u j : ℤ)) = 0 := by
    let atK (k : ℕ) (j : Fin n) : ℤ := if j.val < k then z j else u j
    have allK (k : ℕ) (hk : k ≤ n) : e.eval (atK k) = 0 := by
      induction hsub : n-k generalizing k with
      | zero =>
        have hkn : k = n := by omega
        simpa [atK,hkn] using h.2
      | succ d ih =>
        have hkn : k < n := by omega
        let i : Fin n := ⟨k,hkn⟩
        have he := ih (k+1) (by omega) (by omega)
        have step (s : ℤ) : Function.update (atK k) i s =
            (fun j => if j = i then s else atK k j) := by
          funext j; by_cases hj : j = i <;> simp [Function.update,hj]
        have hg := release_coord e (atK k) i (z i) (lt_of_le_of_lt (e.bound_mono (fun j => by
          by_cases hj : j = i
          · simp [hj]
          · by_cases hl : j.val < k
            · simp [hj,atK,i,Fin.lt_def,hl]
            · simpa [hj,atK,i,Fin.lt_def,hl] using hu j)) (h.1 i))
        have es : Function.update (atK k) i (z i) = atK (k+1) := by
          rw [step]; funext j; dsimp [atK]
          by_cases hj : j = i
          · subst j; simp [i]
          · have hn : j.val ≠ k := fun a => hj (Fin.ext a)
            by_cases hl : j.val < k <;> simp [hj,hl,show (j.val < k+1) ↔ j.val < k by omega]
        have es' : Function.update (atK k) i (u i : ℤ) = atK k := by
          rw [step]; funext j; by_cases hj : j=i <;> simp [hj,atK,i]
        rw [es] at hg
        simpa only [es'] using hg he (u i)
    simpa [atK] using allK 0 (by omega)
  have interp (k : ℕ) (hk : k ≤ n) (u : Fin n → ℕ) (hu : ∀ i, u i ≤ e.degree) :
      e.eval (fun j => if j.val < k then x j else (u j : R)) = 0 := by
    induction k generalizing u with
    | zero =>
      have he := congrArg (Int.castRingHom R) (grid u hu)
      change (Int.castRingHom R) _ = (Int.castRingHom R) 0 at he
      rw [map_eval,map_zero] at he
      simpa using he
    | succ k ih =>
      let i : Fin n := ⟨k,by omega⟩
      let v (j : Fin n) : Polynomial R := if j = i then Polynomial.X else
        Polynomial.C (if j.val < k then x j else (u j : R))
      have spec (w : R) : (e.eval v).eval w =
          e.eval (fun j => if j = i then w else if j.val < k then x j else (u j : R)) := by
        rw [← Polynomial.coe_evalRingHom, map_eval]
        congr 1; funext j; by_cases hj : j=i <;> simp [v,hj]
      have zero : e.eval v = 0 := by
        apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero _ (f :=
          fun a : Fin (e.degree+1) => (a.val : R)) (fun a b hab => Fin.ext (Nat.cast_injective hab))
        · intro a; rw [spec]
          convert ih (by omega) (Function.update u i a.val) (by
            intro t; by_cases ht : t=i
            · subst t; simpa using Nat.le_of_lt_succ a.isLt
            · simpa [Function.update,ht] using hu t) using 2
          funext j; by_cases hj : j=i <;> simp [hj,Function.update,i]
        · have hd := degree_eval v (fun j => by by_cases hj : j=i <;> simp [v,hj]) e
          simpa using hd
      have he := spec (x i)
      rw [zero,Polynomial.eval_zero] at he
      convert he.symm using 2
      funext j; by_cases hj : j=i
      · subst j; simp [i]
      · have hn : j.val ≠ k := fun a => hj (Fin.ext a)
        simp [hj,show (j.val < k+1) ↔ j.val < k by omega]
  simpa using interp n le_rfl (fun _ => 0) (fun _ => Nat.zero_le _)

/-- Choose each next interpolation point strictly beyond its absolute coefficient
bound. Future coordinates initially carry the interpolation grid bound. -/
def points (e : Expr n) : ℕ → Fin n → ℕ
  | 0, _ => e.degree
  | k+1, i => if i.val = k then
      2 * e.bound (fun j => if j = i then 1 else points e k j) + 3
    else points e k i

private theorem points_later (e : Expr n) (i : Fin n) {k : ℕ} (hk : i.val < k) (m : ℕ) :
    e.points (k+m) i = e.points k i := by
  induction m with
  | zero => rfl
  | succ m ih =>
    change e.points ((k+m)+1) i = _
    rw [points,if_neg (by omega)]
    exact ih

private theorem points_earlier (e : Expr n) (i : Fin n) (k : ℕ) (hk : k ≤ i.val) :
    e.points k i = e.degree := by
  induction k with
  | zero => rfl
  | succ k ih => simpa [points,show i.val ≠ k by omega] using ih (by omega)

private theorem points_bound (e : Expr n) (i : Fin n) :
    e.bound (fun j => if j = i then 1 else if j < i then e.points n j else e.degree) <
      e.points n i := by
  have hi := i.isLt
  have h := e.points_later i (k := i.val+1) (by omega) (n-(i.val+1))
  rw [Nat.add_sub_of_le (by omega)] at h
  rw [h,points,if_pos rfl]
  have eq : (fun j => if j = i then 1 else if j < i then e.points n j else e.degree) =
      (fun j => if j = i then 1 else e.points i.val j) := by
    funext j; split_ifs with hji hlt
    · rfl
    · simpa [Nat.add_sub_of_le hi.le] using e.points_later j hlt (n-i.val)
    · exact (e.points_earlier j i.val (le_of_not_gt hlt)).symm
  rw [eq]; omega

def evalInt (x : Fin n → ℤ) : Expr n → ℤ
  | .lit c => c
  | .var i => x i
  | .add f g => Int.add (f.evalInt x) (g.evalInt x)
  | .mul f g => Int.mul (f.evalInt x) (g.evalInt x)

private theorem evalInt_eq (x : Fin n → ℤ) (e : Expr n) : e.evalInt x = e.eval x := by
  induction e <;> simp_all [evalInt,eval]

def test (e : Expr n) : Bool := e.evalInt (fun i => (e.points n i : ℤ)) == 0

theorem test_sound {R : Type*} [CommRing R] [IsDomain R] [CharZero R] {e : Expr n}
    (ht : e.test = true) (x : Fin n → R) : e.eval x = 0 := by
  apply identity e (e.points n) ⟨e.points_bound,?_⟩ x
  simpa only [test,beq_iff_eq,evalInt_eq] using ht

end Expr
end QS.IntegerPolynomialIdentity
