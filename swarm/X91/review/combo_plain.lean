import QS.Statements.N
import QS.Statements.TStar4

/-! Referee test (X91 review): a non-module file importing X90's (N), a non-module file, and X91's (T*_4), a module. -/

-- the shape of a later combination: (T*_4) and a reduction to it give (N)
example (h : QS.TStar4) (red : QS.TStar4 → QS.N) : QS.N := red h

-- the module's exposed definitions unfold from a non-module importer
example : QS.TStar4 = ∀ k : QS.TStar.Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ i : QS.TStar.Coord, QS.TStar.D k (QS.TStar.coord i) ∈ (QS.TStar.J k).radical := rfl
example (k : QS.TStar.Constants ℂ) : QS.TStar.J k =
    Ideal.span (Set.range fun nj : ℕ × Fin 4 => (QS.TStar.D k)^[nj.1] (QS.TStar.row k nj.2)) := rfl
example (k : QS.TStar.Constants ℂ) (i : QS.TStar.Coord) :
    QS.TStar.D k (QS.TStar.coord i) = QS.TStar.proj (QS.TStar.field k i) := QS.TStar.chartDerivation_coord _ _

#print axioms QS.TStar.chartDerivation_coord
