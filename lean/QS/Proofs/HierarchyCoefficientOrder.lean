module

public import QS.Proofs.HierarchyCoefficientElimination

/-! Elimination order for M145 (13). At degree d the Laplace equation fixes
the mixed potential of degree d+1. The pure volume equations determine pure
G, then transport of F determines the two pure potential coefficients. -/

@[expose] public section
namespace QS.Hierarchy.Coefficients
open BishopTube Laurent

def homogeneous (d : ℕ) := (List.range (d+1)).map (fun i => (i,d-i))
def mixed (d : ℕ) := (homogeneous d).filter (fun (i,j) => i != 0 && j != 0)
def ends (d : ℕ) := [(0,d),(d,0)]

def fieldStep (e : Equation) (q : Field) (ij : ℕ × ℕ) : Step := ⟨.equation e ij.1 ij.2,.field q ij.1 ij.2⟩
def profileSteps (n : ℕ) : List Step := (List.range n).flatMap fun d =>
  (homogeneous d).map fun (i,j) => ⟨.profile i j,.h i (j+1)⟩

def initial : List Step :=
  (homogeneous 1).map (fieldStep .gradientS .tangent) ++ [fieldStep .volume .W (0,0),
    fieldStep .alongG .H (0,0)] ++ (homogeneous 1).map (fieldStep .alongG .H)

def degreeSteps (d : ℕ) : List Step :=
  (homogeneous d).map (fieldStep .gradientS .tangent) ++
  (mixed (d+1)).map (fun (i,j) => ⟨.equation .laplace (i-1) (j-1),.field .potential i j⟩) ++
  (homogeneous d).map (fieldStep .norm .F) ++
  (mixed d).map (fieldStep .alongF .G) ++
  (ends (d-1)).map (fun (i,j) => ⟨.pure i j,.field .W i j⟩) ++
  [⟨.equation .volume 0 (d-1),.field .G 0 d⟩,⟨.equation .volume (d-1) 0,.field .G d 0⟩,
   ⟨.equation .alongF 0 d,.field .potential 0 (d+1)⟩,⟨.equation .alongF d 0,.field .potential (d+1) 0⟩] ++
  (mixed (d-1)).map (fieldStep .volume .W) ++ (homogeneous d).map (fieldStep .alongG .H)

def stages (n : ℕ) : List Step :=
  profileSteps n ++ initial ++ (List.range (n-1)).flatMap (fun i => degreeSteps (i+2))

def residualStep (w : Bool) (i j : ℕ) : Step := ⟨.residual w i j,.residual w i j⟩

/-- W11 uses the mixed cubic G coefficients and no quartic harmonic. -/
def w11Steps : List Step := ((stages 3).filter fun st =>
  match st.target with
  | .field .H _ _ => false
  | .field .potential 0 4 | .field .potential 4 0 | .field .G 0 3 | .field .G 3 0 => false
  | .field .W 0 2 | .field .W 2 0 => false
  | _ => true)

end QS.Hierarchy.Coefficients
