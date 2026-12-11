module

public import QS.Proofs.GermPoleRows

@[expose] public section
namespace QS.GermPole
open ChartCalc HahnSeries LaurentBoundary
open GermCell (State Chart ofChart exponent scaled)
noncomputable section

variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]

def boundaryPoint (s : State (LaurentSeries K)) (ch : Chart) (params : ℕ → K) (κ : K)
    (n a e j : ℤ) : Point K where
  m := exponent n a
  b := exponent n e
  q := exponent n j
  X := scaled κ s.x a
  L := scaled κ s.l e
  P := scaled κ (s.primary ch) j
  param := params

def RowsVanish (s : State (LaurentSeries K)) : Prop :=
  ∀ ch eq, used ch eq = true → rowValue (s.jets ch) (row ch eq) = 0

theorem boundary_faces (s : State (LaurentSeries K)) (hz : RowsVanish s)
    (ch : Chart) (params : ℕ → K) (hpar : ∀ i, s.param i = C (params i))
    (hθ : s.theta = euler s.t) {κ : K} (hκ : κ ≠ 0) {n a e j : ℤ} (hn : 0 < n)
    (ht : At κ s.t n 1) (hx : (a : WithTop ℤ) ≤ s.x.orderTop)
    (hl : (e : WithTop ℤ) ≤ s.l.orderTop) (hp : (j : WithTop ℤ) ≤ (s.primary ch).orderTop) :
    FaceSystem ch (boundaryPoint s ch params κ n a e j) := by
  let p := boundaryPoint s ch params κ n a e j
  have hc (v : ℤ) : -((exponent n v : ℚ) : K) = 2*(v : K)/n := by
    unfold exponent; push_cast; ring
  have jets (i : ℕ) : At κ (s.jets ch i) ((letterPoleKey i).index n a e j) (p.lead i) := by
    by_cases hi : i = 0
    · subst i
      simpa [State.jets,letterPoleKey,PoleKey.index,Point.lead,leadLetter,Expr.value] using ht
    rcases (show i%4 = 0 ∨ i%4 = 1 ∨ i%4 = 2 ∨ i%4 = 3 by omega) with hm | hm | hm | hm
    · simpa [State.jets,hi,hm,letterPoleKey,PoleKey.index,PoleKey.zero,Point.lead,leadLetter,
        Expr.value,Point.env,p,boundaryPoint,Nat.add_comm 6,hpar] using
        At.constant κ (params (i/4-1))
    · simpa [State.jets,hi,hm,letterPoleKey,PoleKey.index,Point.lead,leadLetter,Expr.value,
        Point.env,p,boundaryPoint,scaled,hθ,hc] using
        At.euler_iterate ht hn.ne' hκ (At.of_bound hκ hx) (i/4)
    · simpa [State.jets,hi,hm,letterPoleKey,PoleKey.index,Point.lead,leadLetter,Expr.value,
        Point.env,p,boundaryPoint,scaled,hθ,hc] using
        At.euler_iterate ht hn.ne' hκ (At.of_bound hκ hl) (i/4)
    · simpa [State.jets,hi,hm,letterPoleKey,PoleKey.index,Point.lead,leadLetter,Expr.value,
        Point.env,p,boundaryPoint,scaled,hθ,hc] using
        At.euler_iterate ht hn.ne' hκ (At.of_bound hκ hp) (i/4)
  intro eq hu f hd
  exact face_of_row hκ hn jets _ f (fits_row ch eq) hd (hz ch eq hu)

end
end QS.GermPole
