# Exact coordinate strategy for the Z0 resultant certificate

This is a prepared certificate route, not an exclusion claim. **The reported
unit ideal modulo 32003 has been refuted by an exact finite-field zero of the
literal input; see `resume_z0cert_witness.md`.** Characteristic-zero proof
and the full original Z0 chart remain undecided. The coordinate transformations
and exact guard-boundary gcds below remain valid.

The old bivariate variables are x,y, with guard

    x*y*(y-1)*G1*G2*G3 != 0,
    G1=x*(y-1)*(y-2)+y,
    G2=x*(y-1)*(y-4)+y,
    G3=-x*(y-1)*(y+2)+y.

Use the invertible chart coordinate b=x*(y-1)/y. It makes the three nontrivial
guards linear and smaller:

    1+b*(y-2), 1+b*(y-4), 1-b*(y+2).

For each necessary polynomial f(x,y) of x-degree m form

    fhat(b,y)=(y-1)^m*f(y*b/(y-1),y).

Strip only powers of b,y,y-1 and these three guard factors, plus nonzero
rational content. `resume_z0cert_coordinates.py --scale-y` records and exactly
checks the restoring identity. The variable is named a in the exported file
but means b above. Without `--scale-y` it instead uses a=x*(y-1).

If only factors y^kf*(y-1)^lf are removed (as expected for already cleaned
source projections), write fhat=c_f*y^kf*(y-1)^lf*F. For another polynomial
g of x-degree n, with analogous data kg,lg,c_g, the exact resultant identity is

    Res_x(f,g) = c_f^n*c_g^m
                 *y^(n*kf+m*kg-m*n)
                 *(y-1)^(n*lf+m*lg-m*n)
                 *Res_b(F,G).

Proof: f=c_f*y^kf*(y-1)^(lf-m)*F((y-1)*x/y,y); use homogeneous scaling in
each polynomial and Res_x(F(s*x),G(s*x))=s^(m*n)Res_b(F,G). The identity
holds first over Q(y), and hence as a polynomial identity after clearing
negative powers. It uses neither an approximate multiplicity nor a modular
degree inference. The script records both exponents. A positive exponent
therefore gives an exact large y or y-1 factor of the old resultant without
a large low-valuation Toeplitz calculation.

The `--boundaries` option computes exact Q gcds of homogeneous evaluations of
all five transformed necessary polynomials on b=0 and the three linear
guard boundaries. Those may identify the unknown degree-46 projected factor
from the old modular gcd. This does not invert the boundary's leading
coefficient: substitution uses N(y)^j*L(y)^(degree-j), so denominator-zero
boundary events remain visible.

After transformation, the same D2 approach could finish: certify the degree
of only one nonzero projection by a small exact kernel, calculate the modular
common gcd, identify its exact factors from guard boundaries and common
leading-coefficient factors, and prove the surviving projected roots are
incompatible with the original nonzero guards. Only one projection needs
degree preservation; see the lemma in `resume_d2_proof.md`.
