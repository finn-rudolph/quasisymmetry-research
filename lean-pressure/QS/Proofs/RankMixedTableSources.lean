module

public import QS.Proofs.RankMixedTable
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! M232. **The sources of `QS/Defs/RankOneSources.lean` on coefficient tables**: `potential`, `invF`,
`nextQ`, `sources`, `longitudinal` and `lambda`, with exact soundness (all are polynomials of bounded degree in
`u, v`; the products are truncated at the degree that is read).

The profile constants and the tilt `s` enter as certificate polynomials with their values (`CIns`,
`CInsOk`). With `rep_longitudinal`, `rep_lambda`, `rep_potential`, `rep_invF` the source fields of
`RankMixed.Tab.RInsOk` are discharged for any `n`. -/

@[expose] public section

namespace QS.RankMixed.Tab

open QS QS.Cert QS.PressureInput

attribute [local semireducible] QS.PressureInput.Rep

noncomputable section

/-- Certificate polynomials for the profile constants and the table of the tilt `s`. -/
structure CIns where
  h : CPoly
  b : CPoly
  a3 : CPoly
  d3 : CPoly
  e : CPoly
  j : CPoly
  I : CPoly
  P : CPoly
  P1 : CPoly
  A1 : CPoly
  higher : ℕ → ℕ → CPoly
  s : OTab

/-- Their values on `J`. -/
structure CInsOk (x : ℕ → ℝ → ℝ) (J : Set ℝ) (d : RankOne.Data) (C : CIns) : Prop where
  h : ∀ l ∈ J, d.c.h = val x l C.h
  b : ∀ l ∈ J, d.c.b = val x l C.b
  a3 : ∀ l ∈ J, d.c.a₃ = val x l C.a3
  d3 : ∀ l ∈ J, d.c.d₃ = val x l C.d3
  e : ∀ l ∈ J, d.c.e = val x l C.e
  j : ∀ l ∈ J, d.c.j = val x l C.j
  I : ∀ l ∈ J, d.c.I = val x l C.I
  P : ∀ l ∈ J, d.c.P = val x l C.P
  P1 : ∀ l ∈ J, d.c.P₁ = val x l C.P1
  A1 : ∀ l ∈ J, d.c.A₁ = val x l C.A1
  higher : ∀ i k, 4 ≤ i + k → i + k ≤ 5 → ∀ l ∈ J, d.c.higher i k = val x l (C.higher i k)
  s : ∀ m, Rep x J m (Pressure.axial d.s) C.s

/-! ### Tables -/

/-- `-2 I - P`. -/
def aConst (C : CIns) : CPoly := addP (shiftP (-2) 0 C.I) (negP C.P)

def yO (C : CIns) : OTab := subO vO (mulO B C.s uO)

/-- The degree-`m` part of the higher potential. -/
def hiO (C : CIns) (m : ℕ) : OTab :=
  sumO (fun k => mulO B (mulO B (cstO 1 (C.higher (m - k) k)) (powO B uO (m - k))) (powO B (yO C) k))
    (m + 1)

def potentialO (C : CIns) : OTab :=
  addO (addO (addO (addO (addO (addO (mulO B (cstO 2 C.h) (powO B uO 2))
    (mulO B (cstO 2 C.b) (powO B (yO C) 2))) (mulO B (cstO 6 C.a3) (powO B uO 3)))
    (mulO B (mulO B (cstO 2 C.d3) (powO B uO 2)) (yO C)))
    (mulO B (mulO B (cstO 2 C.e) uO) (powO B (yO C) 2))) (mulO B (cstO 6 C.j) (powO B (yO C) 3)))
    (sumO (fun i => hiO C (4 + i)) 2)

def invFO : OTab :=
  sumO (fun i => mulO B (cstO 1 [((-1) ^ i * ((i : ℤ) + 1), 0)]) (powO B uO i)) 5

def nextQO (C : CIns) (q Λ : OTab) (m : ℕ) : OTab :=
  let H := potentialO C
  let aTail := addO (mulO B (cstO 1 (aConst C)) H) (mulO B (cstO 2 C.A1) (powO B H 2))
  addO q (hcO m (subO (mulO m (negO aTail) q)
    (mulO m Λ (addO (mulO m uO (duO H)) (mulO m vO (dvO H))))))

def sourcesO (C : CIns) : ℕ → OTab × OTab
  | 0 => (oneO, cstO 1 C.I)
  | i + 1 =>
    let old := sourcesO C i
    let q := nextQO C old.1 old.2 (i + 1)
    let pH := addO (cstO 1 C.P) (mulO B (cstO 1 C.P1) (potentialO C))
    let aH := addO (cstO 1 (aConst C)) (mulO B (cstO 1 C.A1) (potentialO C))
    (q, addO old.2 (mulO B (cstO (i + 3) [(1, 0)])
      (hcO (i + 1) (subO (mulO (i + 1) (negO invFO) pH) (mulO (i + 1) q aH)))))

def longitudinalO (C : CIns) : OTab := nextQO C (sourcesO C 3).1 (sourcesO C 3).2 4

def lambdaO (C : CIns) : OTab := (sourcesO C 3).2

/-! ### Soundness -/

section Sound

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : RankOne.Data} {C : CIns}

theorem val_const (l : ℝ) (c : ℤ) : val x l [(c, 0)] = c := by
  simp [val, mono_zero]

theorem rep_scal {k N : ℕ} {r : ℝ} {Q : CPoly} (h : ∀ l ∈ J, (N : ℝ) * r = val x l Q) :
    Rep x J k (Pressure.scalar r) (cstO N Q) :=
  rep_axial h

theorem rep_aConst (hC : CInsOk x J d C) {k : ℕ} :
    Rep x J k (Pressure.scalar (-2 * d.c.I - d.c.P)) (cstO 1 (aConst C)) :=
  rep_scal fun l hl => by
    rw [aConst, val_addP, val_shiftP, val_negP, ← hC.I l hl, ← hC.P l hl]
    push_cast
    ring

theorem rep_y (hC : CInsOk x J d C) {k : ℕ} (hk : k ≤ B) :
    Rep x J k (Pressure.v - Pressure.axial d.s * Pressure.u) (yO C) :=
  (rep_sub rep_v (rep_mul (hC.s B) rep_u)).mono hk

theorem rep_hi (hC : CInsOk x J d C) (m : ℕ) (hm4 : 4 ≤ m) (hm5 : m ≤ 5) :
    Rep x J B (∑ i ∈ Finset.range (m + 1), Pressure.scalar (d.c.higher (m - i) i) * Pressure.u ^ (m - i) *
      (Pressure.v - Pressure.axial d.s * Pressure.u) ^ i) (hiO C m) :=
  rep_sum_range _ _ _ fun k hk => rep_mul (rep_mul (rep_scal fun l hl => by
    rw [Nat.cast_one, one_mul]; exact hC.higher _ _ (by omega) (by omega) l hl) (rep_pow rep_u _))
    (rep_pow (rep_y hC le_rfl) _)

theorem rep_potential (hC : CInsOk x J d C) : Rep x J B d.potential (potentialO C) := by
  have hy := rep_y hC (k := B) le_rfl
  have h2 : ∀ {r : ℝ} {Q : CPoly}, (∀ l ∈ J, r = val x l Q) →
      Rep x J B (Pressure.scalar (r / 2)) (cstO 2 Q) := fun h => rep_scal fun l hl => by
    rw [← h l hl]; push_cast; ring
  have h6 : ∀ {r : ℝ} {Q : CPoly}, (∀ l ∈ J, r = val x l Q) →
      Rep x J B (Pressure.scalar (r / 6)) (cstO 6 Q) := fun h => rep_scal fun l hl => by
    rw [← h l hl]; push_cast; ring
  exact rep_add (rep_add (rep_add (rep_add (rep_add (rep_add (rep_mul (h2 hC.h) (rep_pow rep_u 2))
    (rep_mul (h2 hC.b) (rep_pow hy 2))) (rep_mul (h6 hC.a3) (rep_pow rep_u 3)))
    (rep_mul (rep_mul (h2 hC.d3) (rep_pow rep_u 2)) hy))
    (rep_mul (rep_mul (h2 hC.e) rep_u) (rep_pow hy 2))) (rep_mul (h6 hC.j) (rep_pow hy 3)))
    (rep_sum_Icc (fun m => ∑ i ∈ Finset.range (m + 1), Pressure.scalar (d.c.higher (m - i) i) *
      Pressure.u ^ (m - i) * (Pressure.v - Pressure.axial d.s * Pressure.u) ^ i) (hiO C) 4 1
      fun i hi => rep_hi hC (4 + i) (by omega) (by omega))

theorem rep_invF : Rep x J B RankOne.Data.invF invFO :=
  rep_sum_range _ _ _ fun i _ => rep_mul (rep_scal fun l _ => by
    rw [val_const]; push_cast; ring) (rep_pow rep_u i)

theorem rep_nextQ (hC : CInsOk x J d C) {q Λ : Pressure.Poly} {tq tΛ : OTab} {m : ℕ}
    (hq : Rep x J B q tq) (hΛ : Rep x J B Λ tΛ) (hm : m + 1 ≤ B) :
    Rep x J B (d.nextQ q Λ m) (nextQO C tq tΛ m) := by
  have hH := rep_potential hC
  have hA : Rep x J B (Pressure.scalar (d.c.A₁ / 2)) (cstO 2 C.A1) := rep_scal fun l hl => by
    rw [← hC.A1 l hl]; push_cast; ring
  have hT := rep_add (rep_mul (rep_aConst hC) hH) (rep_mul hA (rep_pow hH 2))
  have hH1 : Rep x J (m + 1) d.potential (potentialO C) := hH.mono hm
  exact rep_add hq (rep_hc (n := m) (rep_sub (rep_mul (rep_neg (hT.mono (by omega))) (hq.mono (by omega)))
    (rep_mul (hΛ.mono (by omega)) (rep_add (rep_mul rep_u (rep_du hH1)) (rep_mul rep_v (rep_dv hH1)))))
    le_rfl)

theorem rep_sources (hC : CInsOk x J d C) :
    ∀ i, i + 2 ≤ B → Rep x J B (d.sources i).1 (sourcesO C i).1 ∧
      Rep x J B (d.sources i).2 (sourcesO C i).2
  | 0, _ => ⟨rep_one, rep_scal fun l hl => by rw [Nat.cast_one, one_mul]; exact hC.I l hl⟩
  | i + 1, hi => by
    obtain ⟨h1, h2⟩ := rep_sources hC i (by omega)
    have hH := rep_potential hC
    have hq := rep_nextQ hC h1 h2 (m := i + 1) (by omega)
    have hpH := rep_add (rep_scal (N := 1) (r := d.c.P) fun l hl => by
      rw [Nat.cast_one, one_mul]; exact hC.P l hl)
      (rep_mul (rep_scal (N := 1) (r := d.c.P₁) fun l hl => by
        rw [Nat.cast_one, one_mul]; exact hC.P1 l hl) hH)
    have haH := rep_add (rep_aConst hC (k := B))
      (rep_mul (rep_scal (N := 1) (r := d.c.A₁) fun l hl => by
        rw [Nat.cast_one, one_mul]; exact hC.A1 l hl) hH)
    have hs : Rep x J B (Pressure.scalar (1 / ((i : ℝ) + 3))) (cstO (i + 3) [(1, 0)]) :=
      rep_scal fun l _ => by
        rw [val_one]
        push_cast
        field_simp
    exact ⟨hq, rep_add h2 (rep_mul hs (rep_hc (n := i + 1) (rep_sub
      (rep_mul (rep_neg (rep_invF.mono (by omega))) (hpH.mono (by omega)))
      (rep_mul (hq.mono (by omega)) (haH.mono (by omega)))) le_rfl))⟩

theorem rep_longitudinal (hC : CInsOk x J d C) : Rep x J B d.longitudinal (longitudinalO C) :=
  rep_nextQ hC (rep_sources hC 3 (by unfold B; omega)).1 (rep_sources hC 3 (by unfold B; omega)).2
    (by unfold B; omega)

theorem rep_lambda (hC : CInsOk x J d C) : Rep x J B d.lambda (lambdaO C) :=
  (rep_sources hC 3 (by unfold B; omega)).2

end Sound

end

end QS.RankMixed.Tab
