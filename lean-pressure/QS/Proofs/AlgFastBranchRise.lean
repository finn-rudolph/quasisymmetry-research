module

public import QS.Proofs.AlgFastBranchHigh
import Mathlib.RingTheory.Finiteness.Ideal

/-! Finding a nonnilpotent positive coordinate. A uniform
nilpotence exponent for a finite set of lifted tangent generators
would bound the entire positive spectrum in every jet. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A] (p : Fixed A)

inductive Split : A → Prop
  | pos {x : A} {i : ℕ} : 0 < i → Weight (p.jet 2) i (p.q 2 x) → Split x
  | nonpos {x : A} {a : ℂ} :
      x ∈ p.m → a.re ≤ 0 → Weight (p.jet 2) a (p.q 2 x) → Split x
  | add {x y : A} : Split x → Split y → Split (x+y)

def IntegralRates := ∀ x ∈ p.m, p.Split x

theorem project_nonpos {x : A} (hx : x ∈ p.m) {a : ℂ} (ha : a.re ≤ 0)
    {n : ℕ} (hn : 1 ≤ n) {y : A} (hy : p.q n y = p.part n a (p.q n x)) : y ∈ p.low n := by
  have hm : y ∈ p.m := by
    have h : p.q 1 y = 0 := by
      rw [← p.cut_q hn,hy,← p.part_cut,p.cut_q,p.vanish.mpr (by rw [pow_one]; exact hx),map_zero]
    simpa using p.vanish.mp h
  refine Ideal.subset_span ⟨hm,a,ha,?_⟩
  rw [hy]
  let _ := p.finite n
  exact proj_weight _ _ _

theorem nonpos_piece {x : A} (hx : x ∈ p.m) {a : ℂ} (ha : a.re ≤ 0)
    (hw : Weight (p.jet 2) a (p.q 2 x)) :
    ∃ y ∈ p.closed, p.ev 2 y = p.q 2 x := by
  let y : p.Ring := ⟨fun n => p.part n a (p.q n x),fun h => by rw [← p.part_cut,p.cut_q]⟩
  let _ := p.finite 2
  refine ⟨y,p.closed_mem.mpr ?_,hw.proj_same⟩
  intro n hn
  obtain ⟨z,hz⟩ := p.onto n (p.ev n y)
  change p.factor hn (p.ev n y) = 0
  rw [← hz]
  exact p.red_zero.mpr (p.project_nonpos hx ha hn hz)

omit [Algebra ℂ A] in
private theorem descend {I K : Ideal A} (h : I ≤ K ⊔ I^2) (n : ℕ) : I ≤ K ⊔ I^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    apply h.trans
    rw [sq,pow_succ']
    refine sup_le le_sup_left ((mul_le_mul_right ih _).trans ?_)
    rw [Ideal.mul_sup]
    exact sup_le (Ideal.mul_le_right.trans le_sup_left) le_sup_right

theorem generate_step {I : Ideal p.Ring} (h : ∀ x ∈ p.m, ∃ z ∈ I, p.ev 2 z = p.q 2 x)
    (n : ℕ) (hn : 2 ≤ n) :
    p.m ≤ (I.map (p.ev n)).comap (p.q n) := by
  let K := (I.map (p.ev n)).comap (p.q n)
  have hk : p.m^n ≤ K := by
    intro x hx
    change p.q n x ∈ I.map (p.ev n)
    rw [p.vanish.mpr hx]; exact zero_mem _
  suffices p.m ≤ K ⊔ p.m^2 from (descend this n).trans (sup_le le_rfl hk)
  intro x hx
  obtain ⟨z,hz,he⟩ := h x hx
  obtain ⟨y,hy⟩ := p.onto n (p.ev n z)
  have h₁ : y ∈ K := by
    change p.q n y ∈ I.map (p.ev n)
    rw [hy]
    exact Ideal.mem_map_of_mem _ hz
  have h₂ : x-y ∈ p.m^2 := p.vanish.mp (by
    rw [map_sub,← he,← p.ev_cut hn z,← hy,p.cut_q,sub_self])
  simpa using Submodule.add_mem_sup h₁ h₂

theorem from_generators [IsNoetherianRing A]
    (h : ∀ x ∈ p.m, ∃ y ∈ p.closed.radical, p.ev 2 y = p.q 2 x) :
    ∃ k : ℕ, ∀ n : ℕ, 2 ≤ n → p.m^k ≤ p.low n := by
  obtain ⟨s,hs⟩ := (show p.m.FG from IsNoetherian.noetherian p.m)
  have hh (x : s) := h x.val (by rw [← hs]; exact Ideal.subset_span x.property)
  choose y hy he using hh
  let I := Ideal.span (Set.range y)
  have hfg : I.FG := Submodule.fg_span (Set.finite_range y)
  have hI : I ≤ p.closed.radical := Ideal.span_le.mpr (by rintro _ ⟨x,rfl⟩; exact hy x)
  obtain ⟨k,hk⟩ := Ideal.exists_pow_le_of_le_radical_of_fg hI hfg
  have h' : p.m ≤ (I.map (p.ev 2)).comap (p.q 2) := by
    apply le_trans (le_of_eq hs.symm)
    apply Ideal.span_le.mpr
    intro x hx
    change p.q 2 x ∈ I.map (p.ev 2)
    rw [← he ⟨x,hx⟩]
    exact Ideal.mem_map_of_mem _ (Ideal.subset_span (Set.mem_range_self _))
  have evsur (n : ℕ) : Function.Surjective (p.ev n) := by
    intro x
    obtain ⟨x,rfl⟩ := p.onto n x
    exact ⟨p.embed x,rfl⟩
  have hm : ∀ x ∈ p.m, ∃ z ∈ I, p.ev 2 z = p.q 2 x := fun _ hx =>
    (Ideal.mem_map_iff_of_surjective _ (evsur 2)).mp (h' hx)
  refine ⟨k,fun n hn => ?_⟩
  have hgen := Ideal.map_le_iff_le_comap.mpr (p.generate_step hm n hn)
  have hpow := Ideal.pow_right_mono hgen k
  rw [← Ideal.map_pow,← Ideal.map_pow] at hpow
  intro x hx
  obtain ⟨z,hz,he⟩ := (Ideal.mem_map_iff_of_surjective _ (evsur n)).mp
    (hpow (Ideal.mem_map_of_mem _ hx))
  apply p.red_zero.mp
  change p.factor (by omega : 1 ≤ n) (p.q n x) = 0
  rw [← he]
  exact p.closed_mem.mp (hk hz) n (by omega)

variable {p}

theorem Rising.survive [IsNoetherianRing A] [IsDomain A] (r : p.Rising) (h : p.IntegralRates) :
    ∃ i : ℕ, 0 < i ∧ ∃ x : A, p.piece i x ∉ p.closed.radical := by
  by_contra! he
  have he' : ∀ x ∈ p.m, ∃ y ∈ p.closed.radical, p.ev 2 y = p.q 2 x := by
    intro x hx
    have hu := h x hx
    clear hx
    induction hu with
    | @pos x i hi hw =>
      let _ := p.finite 2
      exact ⟨p.piece i x,he i hi x,hw.proj_same⟩
    | nonpos hm ha hw =>
      obtain ⟨z,hz,he⟩ := p.nonpos_piece hm ha hw
      exact ⟨z,Ideal.le_radical hz,he⟩
    | add _ _ ih jh =>
      obtain ⟨z,hz,he⟩ := ih
      obtain ⟨w,hw,hf⟩ := jh
      exact ⟨z+w,add_mem hz hw,by rw [map_add,he,hf,map_add]⟩
  obtain ⟨k,hk⟩ := p.from_generators he'
  obtain ⟨n,_,hn,hno⟩ := r.unbounded k
  exact hno (hk n hn)

end

end QS.ParticularAlg.Fast.Branch.Fixed
