module

public import FifthVelocity
import Mathlib.Tactic.Ring

/-! A zero check for ordinary homogeneous expressions in the same factor
catalog. At fixed disk index, clear denominators only after reducing b².
No full product in the lower jet is materialized in a data file. -/

@[expose] public section

namespace QS.Fifth.Sparse

open Polynomial Arithmetic Pressure Quartic QS.Fifth.Affine

noncomputable section

/-- This witness is inexpensive when the product has at most three factors. -/
def witness (D : ℕ) (u : Signed) : Piece :=
  ⟨u.mult, u.byA, u.fs, u.mult * (D / (u.fs.map Factor.den).prod : ℕ)⟩

def zeroAt (D : ℕ) (ts : List Hit) (j : ℕ) (odd : Bool) : Bool :=
  checkSlot D 1 ((select ts j odd).map (witness D)) []

def keys (ts : List Hit) : List (ℕ × Bool) :=
  (ts.map (fun t => (t.j,t.odd))).eraseDups

def zeroHits (D : ℕ) (ts : List Hit) : Bool :=
  (keys ts).all fun p => zeroAt D ts p.1 p.2

def zeroColumn (D : ℕ) (s : ℤ) (g : List Block) (i : ℕ) : Bool :=
  (column g i).all (Raw.valid s) && zeroHits D (hits s (column g i))

def zeroHom (D : ℕ) (s : ℤ) (m : ℕ) (g : List Block) : Bool :=
  (raw g).all (fun t => Nat.ble t.i m) && (List.range (m+1)).all (zeroColumn D s g)

variable {D m i : ℕ} {s : ℤ} {g : List Block}
    {y : ℕ → ℝ} {k b : ℝ} {ts : List Hit}

theorem zeroAt_ok (hd : D ≠ 0) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1)
    {j : ℕ} {o : Bool} (h : zeroAt D ts j o = true) :
    readAt (assemble y ts) j o = 0 := by
  let ps := (select ts j o).map (witness D)
  have he : select ts j o = ps.map forget := by
    simp [ps, List.map_map, Function.comp_def, witness, forget]
  have ha := selected y ts j o ps he
  have hc := slot_ok y h01 h23 D 1 ps [] h (by decide)
    (readAt (assemble y ts) j o) (by rw [ha, Nat.cast_one, one_mul])
  rw [Cert.eval_nil] at hc
  exact (mul_eq_zero.mp hc.symm).resolve_left (by exact_mod_cast hd)

theorem read_zero (hd : D ≠ 0) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1)
    (h : zeroHits D ts = true) (j : ℕ) (o : Bool) :
    readAt (assemble y ts) j o = 0 := by
  by_cases hv : (j,o) ∈ keys ts
  · exact zeroAt_ok hd h01 h23 (List.all_eq_true.mp h (j,o) hv)
  · have hempty : select ts j o = [] := by
      unfold select
      have hh : ts.filter (fun t => t.j == j && t.odd == o) = [] := by
        apply List.eq_nil_iff_forall_not_mem.mpr
        intro t ht
        simp only [List.mem_filter, Bool.and_eq_true, beq_iff_eq] at ht
        apply hv
        simp only [keys, List.mem_eraseDups, List.mem_map]
        exact ⟨t,ht.1,Prod.ext ht.2.1 ht.2.2⟩
      rw [hh, List.map_nil]
    rw [select_ok, hempty]
    simp

theorem zeroColumn_ok (hd : D ≠ 0) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1)
    (hk : k ≠ 0) (hb : b^2 = 2*y 0*(k^2)-(k^2)^2-1)
    (h : zeroColumn D s g i = true) :
    (hom y k b g).coeff i = 0 := by
  rw [zeroColumn, Bool.and_eq_true] at h
  have hp : (assemble y (hits s (column g i))).p = 0 := by
    ext j
    simpa [readAt, Pair.read] using read_zero hd h01 h23 h.2 j false
  have hq : (assemble y (hits s (column g i))).q = 0 := by
    ext j
    simpa [readAt, Pair.read] using read_zero hd h01 h23 h.2 j true
  rw [realize y k b hk hb g s i h.1]
  simp [Pair.atK, hp, hq]

theorem zeroHom_ok (hd : D ≠ 0) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1)
    (hk : k ≠ 0) (hb : b^2 = 2*y 0*(k^2)-(k^2)^2-1)
    (h : zeroHom D s m g = true) :
    hom y k b g = 0 := by
  simp only [zeroHom, Bool.and_eq_true, List.all_eq_true, Nat.ble_eq, List.mem_range] at h
  ext i
  rw [coeff_zero]
  by_cases hi : i < m+1
  · exact zeroColumn_ok hd h01 h23 hk hb (h.2 i hi)
  · have he : column g i = [] := by
      apply List.eq_nil_iff_forall_not_mem.mpr
      intro t ht
      rw [column, List.mem_filter, beq_iff_eq] at ht
      have := h.1 t ht.1
      omega
    rw [column_ok y k b hk, he]
    simp

end

end QS.Fifth.Sparse

namespace QS.Fifth.Affine.Frame

open Arithmetic Pressure Quartic Sparse

noncomputable section

variable {d : PressureData} {S : Set ℝ} {a D m i : ℕ} {A ω l : ℝ} {y : ℕ → ℝ}
    {s : ℤ} {g : List Block} (ctx : Frame d S a A ω y)

include ctx

theorem rel (hl : l ∈ S) :
    (-η d ω l)^2 = 2*y 0*(d.k l^2)-(d.k l^2)^2-1 := by
  rw [neg_sq, ctx.hA]
  exact ctx.clk.orb.sq hl

theorem zero_col (hl : l ∈ S) (hd : D ≠ 0)
    (h : zeroColumn D s g i = true) :
    (hom y (d.k l) (-η d ω l) g).coeff i = 0 :=
  zeroColumn_ok hd ctx.h01 ctx.h23 (ctx.clk.reg.positive l hl).ne' (ctx.rel hl) h

theorem zero_hom (hl : l ∈ S) (hd : D ≠ 0)
    (h : zeroHom D s m g = true) :
    hom y (d.k l) (-η d ω l) g = 0 :=
  zeroHom_ok hd ctx.h01 ctx.h23 (ctx.clk.reg.positive l hl).ne' (ctx.rel hl) h

end

end QS.Fifth.Affine.Frame

#print axioms QS.Fifth.Affine.Frame.zero_col
#print axioms QS.Fifth.Affine.Frame.zero_hom
