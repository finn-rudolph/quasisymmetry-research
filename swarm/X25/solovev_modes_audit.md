# Independent final audit of the whole-shape-family strain theorem

Auditor: X25 global-corollary subagent. Scope: `solovev_modes.md`,
including the exact all-c spectral exclusion and the nonlinear
parameter-family corollary. **Verdict: accepted.** No audit job remains
running. Detailed derivations are in `pressure_modes_audit.md`,
Sections4-6, and `toroidal_analysis_audit.md`.

The following checks were performed independently of the generating
elimination scripts:

- `audit_invariant_axis.py`: independently constructed the invariant
 116-by108 matrix and verified both exact polynomial certificates,
 including the contradiction at every root of the candidate cubic.
 This proves the n=0 exclusion for every c>0, not merely generic c.
- `audit_nonzero_modes.py`: independently constructed the UNRESTRICTED
 40-by45 nonzero-mode matrix from expanded cylindrical operators and
 verified315 polynomial column identities across both certificate
 formats. No parity0/1 restriction enters this calculation.
- `audit_nonzero_elimination.py`: reconstructed the three reduced
 2-by2 minors, recomputed the three resultants by explicit Sylvester
 determinants over Q[t], checked their gcd and polynomial Bezout
 identities, and independently evaluated the modulus7 table
 H(-n^2)=[2,6,4,4,4,4,6] for n=0,...,6.

All runs completed successfully, with outputs respectively under
`runs/invariant_axis_independent_audit`,
`runs/nonzero_modes_independent_audit` and
`runs/nonzero_elimination_independent_audit`, each as JSON and TXT.
The exact arithmetic proves the identities; no upper-rank inference
from modular data or floating-point root estimate is used.

The logical steps in the written theorem are sound. For |n|>=2 the
minor factors lambda^2(lambda^2+1)^2 are nonzero. A nonzero mode has
nonzero axis value by the independently audited lowest-degree lemma,
so all three reduced minors would have to vanish. This implies all
three resultants and their gcd vanish at t=-n^2. The modulus7 table
rules this out for every integer n. This eliminates all high angular
frequencies, not just a bounded set. The n=+/-1 spaces are exactly
the corresponding Killing spaces by value injectivity. Together with
the all-c invariant-axis theorem and ordinary Fourier completeness,
these results prove the full six-dimensional global analytic V(B).

The finite-jet argument is used only as a NECESSARY condition: every
actual mode would supply the retained Taylor coefficients. No compatible
finite jet is claimed to extend. The polynomial identities hold at
all specialized c, including roots of pivots used during generation.
The resultant proof remains valid if polynomial degrees drop under
specialization, since a common finite root still makes the Sylvester
determinant vanish.

The formal parameter-family induction is valid under its stated
global spatial analyticity and single-valuedness hypotheses. At order m,
all lower strain coefficients have already vanished, leaving precisely
S_(k_m)B0=0 and div k_m=0. The global strain theorem forces k_m to be
Killing. Joint analyticity converts formal strain vanishing into actual
magnetic symmetry, using the given bracket equation. No claim is made
for a merely smooth family flat in its parameter.

The pure-rotation conclusion also follows as written: a compact regular
seed pressure torus persists by the uniform implicit function theorem
on a compact tubular neighborhood under a jointly analytic perturbation.
The normalized Killing witness preserves pressure and is tangent to
the resulting compact surface. Its trajectories are complete and
bounded, excluding translations and nonzero screw pitch. A moved
rotation axis is allowed. Fixed physical domains are substantive;
an arbitrary coordinate pullback would change the Euclidean strain
equation and is correctly excluded from the argument.

The all-c regular-stratum relevance can be checked directly. At the
circular axis R=1,z=0,

    grad F=(-2,0,0), grad G=(0,0,-4c),
    grad F cross grad G=(0,-8c,0).

At R=1 one has exactly

    G=-4c z+64c^2 z^3-32c^3 z^5.

Thus every c>0 admits arbitrarily near-axis points with z!=0 where
G!=0 and dF wedge dG!=0. There dp=-(8+2c)dpsi!=0 and
C=-(8+2c)!=0 as well. The family lies genuinely near the mission's
regular U stratum, despite the theorem itself continuing through its
magnetic-axis degeneracy G=dp=0.

The limitations are preserved: this is the specified normalized shape
family, global periodic fields extending analytically to the full axis,
and corresponding analytic-spatial parameter families. It neither
classifies arbitrary local nonperiodic germs nor proves an ambient
finite-jet neighborhood theorem at every c, nor resolves general
tokamak equilibria. Universal rank failure is not silently identified
with existence of a global strain mode.
