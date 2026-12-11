module

public import QS.Lib.LaurentRowWeights

public section
namespace QS.TStar.Grading

@[expose] def witnessSeed (p : Fin 13) : Fin 4 :=
  if p = 3 then 3 else if 9 ≤ p.val then 1 else 0

@[expose] def seedRow (b : Fin 4) : Fin 24 := ⟨3*b.val, by omega⟩

@[expose] def profileSample (p : Fin 13) (on : Bool) (j : Fin 24) : ℤ :=
  if h : j.val < 11 then ![1,1,1,2,1,2,3,1,1,1,1] ⟨j.val, by assumption⟩
  else if on && j == profileLetter p then 1 else 0

@[expose] def witnessLevel (p : Fin 13) : ℤ :=
  seedBound 1 ((witnessSeed p).castLE (by decide)) - profileDepth p

@[expose] def sampleChunk (p : Fin 13) (l : List (ℤ × ℕ)) : ℤ :=
  (l.map fun t =>
    let f := factors t.2
    if (f.map (rowLetterWeight 1)).sum = witnessLevel p then
      t.1 * ((f.map (profileSample p true)).prod - (f.map (profileSample p false)).prod)
    else 0).sum

end QS.TStar.Grading
