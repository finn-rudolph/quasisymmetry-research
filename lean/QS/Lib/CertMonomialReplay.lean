module

public import QS.Defs.CertPlacePoly
import QS.Lib.CertSum

/-! Specializations of the frozen list arithmetic used by the curve interpreter. In
particular, multiplying a sorted list on the right by a monomial shifts it in one pass. -/

public section
namespace QS.Cert.Place.SeriesReplay
noncomputable section

private abbrev Increasing (p : CPoly) := p.Pairwise (fun a b => a.2 < b.2)

private theorem addP_append (p q : CPoly)
    (h : ∀ a ∈ p, ∀ b ∈ q, a.2 < b.2) : addP p q = p ++ q := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    have hh := ih (fun t ht => h t (.tail _ ht))
    cases q with
    | nil => change a :: addP p [] = a :: (p ++ []); rw [hh]
    | cons b q =>
      have hab := Nat.blt_eq.mpr (h a List.mem_cons_self b List.mem_cons_self)
      rw [addP_cons, addAux_cons, hab]
      exact congrArg (a :: ·) hh

private theorem pairUp_flatten (ps : List CPoly) (h : Increasing ps.flatten) :
    (pairUp ps).flatten = ps.flatten := by
  match ps with
  | [] => rfl
  | [_] => simp [pairUp]
  | p :: q :: rest =>
    simp only [List.flatten_cons, List.pairwise_append] at h
    change addP p q ++ (pairUp rest).flatten = p ++ (q ++ rest.flatten)
    rw [addP_append p q (fun a ha b hb => h.2.2 a ha b (List.mem_append_left _ hb)),
      pairUp_flatten rest h.2.1.2.1, List.append_assoc]

private theorem sumRounds_flatten (n : ℕ) (ps : List CPoly) (h : Increasing ps.flatten) :
    sumRounds n ps = ps.flatten := by
  induction n generalizing ps with
  | zero =>
    induction ps with
    | nil => rfl
    | cons p ps ih =>
      simp only [List.flatten_cons, List.pairwise_append] at h
      change addP p (sumRounds 0 ps) = p ++ ps.flatten
      rw [ih h.2.1, addP_append p ps.flatten h.2.2]
  | succ n ih =>
    match ps with
    | [] => rfl
    | [p] => simp [sumRounds]
    | p :: q :: rest =>
      change sumRounds n (pairUp (p :: q :: rest)) = _
      have he := pairUp_flatten _ h
      rw [ih _ (he.symm ▸ h), he]

private theorem shifts_mono (p : CPoly) (z : ℤ) (m : ℕ) :
    (List.rec (motive := fun _ : CPoly => List CPoly) []
      (fun t _ r => shiftP t.1 t.2 [(z,m)] :: r) p).flatten = shiftP z m p := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    change (a.1 * z, a.2 + m) :: _ = (z * a.1, m + a.2) :: _
    rw [Int.mul_comm a.1 z, Nat.add_comm a.2 m, ih]
    rfl

private theorem shiftP_map (c : ℤ) (m : ℕ) (p : CPoly) :
    shiftP c m p = p.map (fun (a,i) => (c*a,m+i)) := by
  induction p with
  | nil => rfl
  | cons t p ih => rw [shiftP_cons, List.map_cons, ih]; rfl

private theorem mulP_monomial (p : CPoly) (z : ℤ) (m : ℕ) (hp : Increasing p) :
    mulP p [(z,m)] = shiftP z m p := by
  unfold mulP sumAll
  rw [sumRounds_flatten, shifts_mono]
  rw [shifts_mono, shiftP_map]
  simpa [Increasing, List.pairwise_map, Function.comp_def] using hp

/-- Linear sortedness guard for the right-monomial specialization. -/
@[expose] def increasingFrom (lo : ℕ) (p : CPoly) : Bool :=
  (List.rec (motive := fun _ : CPoly => ℕ → Bool) (fun _ => true)
    (fun t _ r n => Nat.ble n t.2 && r (t.2+1)) p) lo

private theorem increasingFrom_sound (p : CPoly) (lo : ℕ) (h : increasingFrom lo p = true) :
    Increasing p ∧ ∀ t ∈ p, lo ≤ t.2 := by
  induction p generalizing lo with
  | nil => simp [Increasing]
  | cons t p ih =>
    change (Nat.ble lo t.2 && increasingFrom (t.2 + 1) p) = true at h
    obtain ⟨ht, hp⟩ := Bool.and_eq_true_iff.mp h
    have ⟨hs, hl⟩ := ih _ hp
    exact ⟨.cons (fun u hu => hl u hu) hs, List.forall_mem_cons.mpr
      ⟨Nat.le_of_ble_eq_true ht, fun u hu => (Nat.le_of_ble_eq_true ht).trans ((hl u hu).trans' (by omega))⟩⟩

@[expose] def shifted (c : ℤ) (m : ℕ) (p : CPoly) : CPoly :=
  if c == 1 && m == 0 then p else shiftP c m p

theorem shifted_eq (c : ℤ) (m : ℕ) (p : CPoly) : shifted c m p = shiftP c m p := by
  unfold shifted
  split
  next h =>
    obtain ⟨rfl,rfl⟩ := (by simpa using h : c = 1 ∧ m = 0)
    simp [shiftP_map]
  · rfl

@[expose] def product (p q : CPoly) : CPoly :=
  match p, q with
  | [], _ | _, [] => []
  | [(c,m)], q => shifted c m q
  | p, [(c,m)] => if increasingFrom 0 p then shifted c m p else mulP p [(c,m)]
  | p, q => mulP p q

private theorem mulP_nil_right (p : CPoly) : mulP p [] = [] := by
  unfold mulP sumAll
  have he : (List.rec (motive := fun _ : CPoly => List CPoly) []
      (fun t _ r => shiftP t.1 t.2 [] :: r) p).flatten = [] := by
    induction p with
    | nil => rfl
    | cons a p ih => exact ih
  rw [sumRounds_flatten, he]
  simp [Increasing, he]

theorem product_eq (p q : CPoly) : product p q = mulP p q := by
  fun_cases product p q
  all_goals first
    | rfl
    | exact (mulP_nil_right _).symm
    | exact shifted_eq _ _ _
    | rw [shifted_eq, mulP_monomial _ _ _ (increasingFrom_sound _ _ (by assumption)).1]

end
end QS.Cert.Place.SeriesReplay
