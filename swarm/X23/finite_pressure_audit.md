# X23 independent audit: separated pressure modes

Audited `pressure_classification.md` independently from its proof formulas.
Evidence: exact hand derivation; no numerical inference and no Python run.

**Verdict: the theorem and the new b/R exclusion are correct under the
stated real, local, axisymmetric flux hypotheses, with I nonzero.** The
result classifies the specified separated meridional mode class, not all
invariant modes and not nonlinear branches.

1. For `v_R=R+b/R`, `v_z=-2z`, `v_phi=R eta`, the orthonormal strain
   diagonal is `(h,n,-2)` with `h=1-b/R^2`, `n=1+b/R^2`; the off-diagonal
   entries are `R eta_R/2`, `R eta_z/2`, and zero. With
   `B/I=(Q/R,1/R,-P/R)`, its radial/axial rows give
   `eta_R=-2hQ/R`, `eta_z=-4P/R`. The toroidal row and twist closure give
   exactly `hQ^2-2P^2=n` and `hQ_z=2(P_R-P/R)`.

2. Differentiating the eikonal equation in z and using the second
   equation and `P_z=Q_R` gives

       Q P_R-P Q_R=P Q/R.

   Substituting `P_R=P Q_R/Q+P/R` into the R derivative gives

       Q_R/Q=[n'-h'Q^2+4P^2/R]/(2n)
            =[(R^2-2b)Q^2-(R^2+2b)]/[R(R^2+b)] = A.

   This independently reproduces all four first-order equations (7).

3. For Q compatibility, write `Q_z=2P A/h` and `Q_R=QA`.
   Differentiation yields

       (Q_R)_z=(2P/h) A(A+Q A_Q),
       (Q_z)_R=(2P/h)[(A+1/R)A+A_R+Q A_Q A-A h'/h].

   The `A^2` and `A_Q` terms cancel, leaving precisely
   `A_R-A(h'/h-1/R)=0`, with `A_R` holding Q fixed. Differentiating
   the displayed rational A reproduces

       4b[(R^4-bR^2+b^2)Q^2+(R^4+bR^2+b^2)]
         /[R^2(R^2-b)(R^2+b)^2].

   Each quadratic in the numerator is strictly positive for real
   `R>0,b!=0`. The excluded factors do not hide an open solution:
   h,n have isolated radial zeros; P identically zero would force
   `Q(z)^2=(R^2+b)/(R^2-b)`; Q identically zero forces `P=cR` and
   `-2c^2R^2=1+b/R^2`. Both contradict b nonzero on an open patch.
   For formal series, clearing denominators leaves a factor with
   strictly positive real constant term, so the same contradiction holds.

4. For b=0, independently parametrizing
   `Q=epsilon cosh tau`, `P=epsilon sinh tau/sqrt(2)` gives

       tau_R=sinh tau cosh tau/R,
       tau_z=sqrt(2) sinh(tau)^2/R.

   The zero branch is `s=epsilon z+s0`. Otherwise integration of
   `coth tau` gives `coth tau=-sqrt(2)(z-z0)/R`, hence
   `s=sigma sqrt(4(z-z0)^2-2R^2)/2+s0`. These exhaust the real local
   possibilities, including real formal solutions.

5. Independently, for `t^2=4Z^2-2R^2`,

       |grad t|^2=4+12R^2/t^2,
       Delta_*t=-12R^2/t^3,
       psi_t=sigma I/2, psi_tt=I I'/4.

   Substitution in Grad-Shafranov yields exactly
   `2II'+R^2[3II'/t^2-6sigma I/t^3+P']=0`.
   Varying R at fixed t forces `I'=0`, `P'=6sigma I/t^3` and
   `p=p0-3I^2/(2t^2)`. Direct curl calculation gives
   `J=-(6sigma I/t^3) partial_phi`, confirming force balance and
   `J.B=-6sigma I^2/t^3`.

6. The F,G,W formulas have the correct sign and scaling. In particular
   `F=2I^2/R^2+3I^2/t^2`, `G=-8sigma I^3 Z/(R^4t)`, and
   `W=-32sigma I^6(R^2+16Z^2)/(R^6t^5)`.
   They are nonzero on the claimed real patch (apart from F, which is
   positive), with dp nonzero. The alternate `s=epsilon z` branch
   forces I and p constant and has both F,G functions only of R.

The additional b/R term therefore produces no new real exceptional
background in this mode class. No global torus or full exceptional-locus
classification follows from this audit.
