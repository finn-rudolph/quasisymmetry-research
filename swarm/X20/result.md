# X20 result: pressure exceptions exist; their transverse modes are obstructed

**Lane finished. All runs and delegated work ended. No FOUND.**
The hypothesis that exceptional axisymmetric pressure equilibria are absent
on U is false. Two explicit classes carry genuine analytic nonsymmetric
linearized modes to every order. Their full mode spaces and quadratic
obstructions are established. Higher-contact nonlinear rigidity remains
unresolved; the stopping point and failed closure attempts are explicit.

## Established results and evidence

1. **LEMMA, complete analytic/formal proof:** at any symmetric MHS seed
   with regular normalization, the full linearization modulo symmetric
   tangents is exactly

       V(B)/Killings,  V(B)={v: div v=0, (sym grad v)B=0}.

   Every strain mode lifts, including zero and generalized modes, by one
   scalar elliptic quotient GS solve. Nonzero modes have explicit lifts.
   Pressure-current terms are retained; no vacuum finite-type theorem is
   silently transferred. `strain_reduction.md`, `theorem.md` Theorem1.

2. **LEMMA, exact analytic axisymmetric pressure exception:** with

       t=sqrt(4z²-2R²)>0, R>0,z<0,
       B=(2z/(Rt))e_R+(1/R)e_phi+(1/t)e_z,
       p=3/2-3/(2t²), C(p)=6(1-2p/3)^(3/2), D=0,

   the full one-system holds. At (R,z)=(2,-3/2), dp!=0,C=6,G=3/4 and
   gradF cross gradG=(0,-40,0). The invariant non-Killing mode

       v=R e_R+R q e_phi-2z e_z,
       q_R=-4z/(Rt), q_z=4/t

   belongs to V(B) and lifts analytically. Hence EVERY X18 rank criterion
   fails. J.B is nonzero; this is outside the prohibited zero-parallel-
   current lane. Its pressure surfaces are hyperboloids, not compact tori.
   `pressure_exception.md`, independent audit in `strain_reduction.md`.

3. **LEMMA, exact analytic translation pressure family:** using X17's
   inverse-Gaussian harmonic coordinate w=H+iT, qh=w', s=1-T and
   I=1+mu s,

       B=(Re qh,-Im qh,I), p=(1-I²)/2,
       C=mu(2p-1), D=mu,

   is exceptional for every real mu!=0,-1/5. The explicit normalized
   strain mode has planar part -i conjugate(w)/(2qh) and vertical part
   1-log(I)/mu. It lifts by an explicit Poisson equation. This genuinely
   continues the Gaussian vacuum mode to nonzero pressure.
   `translation_pressure.md`, `translation_mode.py` and its exact checks.

4. **LEMMA, complete unrestricted mode classifications at the two rational
   seeds:** V(B)=six Killing fields plus the single displayed mode.
   Every formal mode converges and is first-jet determined. A moving-
   center proof uses exact ranks and both strain and its derivative;
   no Fourier completeness assumption is made. The complete Lie_K
   spectra are recorded. `full_spectrum.md`. Independently, rotation-
   invariant modes are classified by an exact Q(h) elimination with
   a nonvanishing factored minor throughout the real patch:
   `invariant_pressure_modes.py`, `pressure_exception.md` Section8.

5. **Exact over Q:** both rational seeds have stage9/10/11 ranks
   672/900/1173, nullities5L+14, one more than X18's symmetric-tail
   dimension. Nonzero two-prime minors supply lower bounds; the written
   analytic modes plus N_L supply characteristic-zero upper bounds.
   `exceptional_seeds.py`, `runs/exceptional_ranks.{json,txt}`.

6. **LEMMA, exact Q nonlinear obstruction:** at BOTH seeds, stage10 has

       rank J=900, rank[J,H(e,TN)]=916,
       rank[J,H(e,TN),H(e,e)]=917.

   Therefore every nonzero transverse first tangent is obstructed at
   order2, allowing all symmetric first-order corrections and arbitrary
   second-order unknowns. Independent rational row reductions and all-
   column two-prime AD audits establish these ranks. `q_obstruction.md`,
   `q_arithmetic.py`, `q_mixed.py`, final case-specific Q outputs.
   This does NOT exclude branches with higher contact to symmetry.

7. **LEMMA, restricted continuation results:** preserving spherical flux
   surfaces of X17's rotational vacuum exception forces zero pressure
   gradient. A natural deformed-surface pressure continuation is regular
   at eight specified nonzero rational pressures, with exact Q rank673
   at stage9 and hence X18 nonlinear rigidity neighborhoods. These do
   not classify all pressure continuations. `pressure_exception.md`
   Section5, `pressure_scan.py`, `runs/pressure_scan.json`.

## Nonlinear stopping point

Explicit persistent singular families have proved dimensions L+21 for
rotation and2L+23 for translation (the extra one is a finite pressure
coefficient). The later modular divided-rank counts would need dimensions
three and one larger, respectively. Additional affine high-tail tests
through stage16 and depth6 did not close the gap. Their arithmetic is
**CLAIM, exact mod p**, except where independent Q bounds are provided;
no modular mixed-rank upper bound is promoted to a real theorem.

The attempted broader analytic ansätze also did not produce the missing
family or a nonlinear branch. `nonlinear_status.md` gives every rank,
dimension, failed inference and the precise remaining hypotheses;
`high_tail_family.md` gives a conditional affine reduction. A new
constant-rank/family proof or a higher-contact branch is required.
Further linear prolongation or unproved parameter counting will not
settle this question, because the sole extra mode is already analytic.

## Audits, files and limits

`theorem.md` is the consolidated proof index. `proof_audit.md` independently
checks the transfer, parameter recovery, finite-pressure additions and
modular-to-Q implications. `final_audit.py` replayed all28 saved rank
minors with hashes/guards; every check passed. Both exact-Q Hessian
calculations checked every column independently. All artifacts are
below2MB; all source and JSON checks passed (`runs/final_audit.json`).

All writes stayed within X20, Python used the X20 wrapper, and git and
bulletin operations used `swarm/sw`. No network or package installation.
No run remains active. Finite jets are not fields; the exhibited fields
are symmetric, and their local infinitesimal lifts need not be periodic.
The full exceptional-profile classification, uniform MHS finite type,
higher-contact rigidity and the global nested-torus problem remain open.
