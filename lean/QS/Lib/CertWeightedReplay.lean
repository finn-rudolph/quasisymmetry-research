module

public import QS.Defs.CertWeighted

/-! Assemble a weighted-block replay from kernel checks of contiguous portions of the
original block list. The final comparison still adds the top components of every block. -/

public section
namespace QS.Cert.Place

theorem all_of_take_drop {α : Type*} {xs : List α} {p : α → Bool} (i : ℕ)
    (left : (xs.take i).all p = true) (right : (xs.drop i).all p = true) :
    xs.all p = true := by
  calc xs.all p = (xs.take i ++ xs.drop i).all p :=
         congrArg (fun l : List α => l.all p) (List.take_append_drop i xs).symm
       _ = true := by simp only [List.all_append, left, right, Bool.and_self]

theorem checkBlocks_of_bands (c : WeightedBlocks)
    (header : (pairsValid c.weights.length c.inverses && c.form.valid c.weights.length &&
      !c.form.num.isEmpty) = true)
    (bands : c.blocks.all (checkBand c.weights c.inverses c.degree) = true)
    (total : (c.blocks.foldl (fun out b => out.add b.2) Poly.zero).equal c.form = true) :
    checkBlocks c = true := by
  simp only [checkBlocks, header, bands, total, Bool.and_self]

end QS.Cert.Place
