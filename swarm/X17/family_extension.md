# Nonlinear rigidity criterion on the explicit exceptional translation family

Evidence: written proof with exact nonzero-minor certificates. This is a
conditional family theorem plus 31 specified certified examples, not an
exhaustion of all exceptional symmetric data.

Let A be the ten-parameter family of symmetric vacuum germs defined in
`translation.md`, Proposition 4. The profile chart has parameters
(A,B,gamma,D,kappa,q0), where the parameter named A is nonzero and q0 is
nonzero complex; the translation generator contributes three more real
parameters. The U condition is A^2 gamma+D B != 0. These symbols are
local profile parameters, not magnetic-field components.

At EVERY member s of this chart, the extra analytic linearized mode
constructed there has nonzero base strain. Thus dim ker J_L >=3L+15
for every L>=6, and s belongs to Exc. The ten-dimensional family and
the thirty-dimensional persistent-tail family of `tail30.md` are
regular throughout this chart after restricting to U: their proofs use
only A!=0, q0!=0 and the U units, not kappa!=0 or B!=0. In particular
kappa=0 and B=0 introduce no singularity in the parametrization.

**Theorem.** Suppose s in this chart satisfies

    rank J_10(s)=735,
    rank[J_10,H(e,T_s N_10),H(e,e)]=750,                (1)

where e is any of the displayed extra modes and H=D^2 E_10(s).
Then Z_10=N_10 in a neighborhood of s. Consequently actual smooth or
formal germs whose stage10 jets lie in that neighborhood are symmetric.

**Proof.** N_10 has dimension44. The family D of `tail30.md` has
dimension30 and has an extra kernel vector transverse to N_10 at every
point. The hypotheses (1) give rank735=780-44-1 and divided rank15.
Apply `structural.md` Theorem S5 with d=44 and r=15. Its formal
square-ideal argument gives formal rigidity. QED.

The first rank has an analytic upper bound735 from N_10 and the extra
mode. Once it equals735, the second rank has upper bound750: the divided
map h lives on a45-dimensional selected-equation manifold and vanishes
on the explicitly embedded30-dimensional D, so rank Dh<=15. Its rank
is precisely the second rank in (1) minus735. Thus modular nonzero
minors of sizes735 and750 at a rational s imply BOTH exact Q equalities.

## Exact finite certificates

`family_scan.py` tests 32 rational parameter choices at p=32003; 31 are
on U and satisfy (1). The remaining case has exact W=0 and is explicitly
outside U. All 31 passing cases therefore have the stated nonlinear
rigidity neighborhoods. The examples include kappa=-2,-1,0,1,2,3,
B=0 and nontrivial phase q0=1+i; they are not confined to the first
Gaussian example or to kappa=0.

`runs/family_scan.json` records every parameter vector, exact rational
G,W, and both nonzero minors with row/column indices and determinant
residues. The file is under2MB. The modular tangent space is constructed
as ker J_10 intersect ker(base strain), which equals T_s N_10: its
dimension is44, while the full kernel has dimension45 and the known
extra mode has nonzero strain. The source script verifies each seed and
mode satisfies every retained equation before using their matrices.

For clarity, using a modular tangent basis causes no hidden inference:
the augmented matrix [J_10; base strain] has exact Q rank736 and modular
rank736. Gaussian elimination through a nonzero modular736-minor lifts
every modular kernel vector to a rational kernel vector with all
denominators prime to p. Hence the modular mixed matrix is the reduction
of a rational mixed matrix whose columns span the correct Q tangent
space. Its nonzero750-minor supplies a genuine rational lower bound.
The analytic D family supplies the upper bound; vanishing modular
minors alone are never used as characteristic-zero upper bounds.

The polynomial/rational rank criteria are nonvanishing-minor conditions
on the family chart. The certified cases establish open rigidity
regions within this family. The scan does not prove that (1) holds at
every point of the family, nor that this family exhausts Exc. No finite
jet is claimed to be a nonsymmetric solution field.
