# X26 final result

Status: **finished with genericity, exact certificates and a restricted
exceptional-mode classification; the universal exceptional-tokamak
classification remains open.** No nonsymmetric equilibrium was found.
All computations have ended. The theorem index is `theorem.md`; the
independent mathematical audit is `proof_audit.md`.

## 1. Generic regularity for arbitrary analytic elliptic-axis data

**LEMMA, complete written proof plus an exact characteristic-zero
nonvanishing certificate.** Consider analytic Grad-Shafranov Cauchy data
f(r), g(r), P(psi), I(psi), with axis R=R0>0,z=0,
f(0)=f'(0)=g(0)=P(0)=0, I0 P'(0)!=0, and positive definite Hessian

    [[f''(0),g'(0)],
     [g'(0),-f''(0)-I0 I'(0)-R0²P'(0)]].

CK supplies actual analytic equilibria with nonzero circular-axis field
and sufficiently small compact nested tori. The required U/class-(b)
patches occur automatically next to every such axis. Profiles vary;
no fixed outer boundary or common minor radius is imposed.

Equilibria having a stage9 regular center form an OPEN DENSE set in
finite Taylor-coefficient topology, also densely in analytic data norms
allowing finite polynomial perturbations. No regular center at any
finite stage implies a completely specified finite algebraic necessary
condition on the free data through degree123:

    E113=sum_(k=0)^113 ([t^k]Delta(t))²=0.

Here Delta is one fixed673-square minor of the cleared stage9 Cartesian
Jacobian, centered at (R0,0,t), with fixed local certificate indices.
The CK/profile recursion makes these coefficients rational in finite
data. After clearing nonzero denominators, E113 is a NONZERO polynomial.
Thus the full exceptional-everywhere set lies in a proper finite
algebraic cylinder. The single equation [t^113]Delta=0 is already a
nontrivial necessary condition.

At the original c=2 Solovev witness, the integer coefficient [t^113]Delta
is25905 mod40009 and18025 mod40031. Exact polynomial interpolation and
t-adic Schur elimination prove its nonvanishing over Q. The modular
valuation is113 at both primes; only ord_Q Delta<=113 is inferred.
Earlier rational coefficients are not claimed to vanish.

In ANY fixed finite polynomial Cauchy/profile family containing that
witness, the exact sets with no regular center at stage9 or at any stage
are proper relative real algebraic sets. This follows from their exact
spatial-minor coefficient ideals and Noetherianity. Polynomial families
of P and I²/2 are included. The finite generating bases are not computed,
and the real exceptional zeros are not classified.

Files: `genericity.md`, `axis_minor.md`, `axis_minor_valuation.py`,
`runs/axis_minor_source.json`, `runs/axis_minor_valuation_40009.*`,
`runs/axis_minor_valuation_40031.*`. The explicit coefficient prescription
is a finite determinantal/recursion formula, not an expanded enormous
polynomial. No claim of infinite codimension is made for the full locus.

## 2. The clean global no-nearby-QS theorem

**LEMMA, complete proof using accepted X18 and X25 results.** For EVERY
analytic seed in the preceding class outside E113=0, choose one nearby
regular stage9 center. There is a neighborhood of its full stage9 jet
such that every analytic class-(b) one-system solution on a connected
domain containing that center, with its jet in this neighborhood and
with a compact boundaryless regular pressure surface, is globally
axisymmetric, about a possibly moved axis. More generally one regular
center at any finite stage suffices.

The neighborhood includes pressure/profile jets; physical B-jet
closeness through order10 suffices at stage9. Compactness is a hypothesis
on the perturbed equilibrium. Analyticity continues the same affine
Killing field; bounded complete trajectories on the compact surface
remove translations and screw pitch. Finite solution jets are not fields.

File: `theorem.md`, Theorem C; full scope and topology also appear in
`genericity.md` and the accepted `swarm/X25/global_corollary.md`.

## 3. Three further actual compact toroidal regular seeds

**LEMMA, exact rank over Q with two-prime lower bounds and a proved upper
bound; exact symbolic force balance and written topology proofs.** Put

    H6=R6-12R4z²+8R²z4-3R²+2,
    psi=(R²-1)²+(cR²+d)z²+eH6,
    P=-(8+2c)psi, I²=Q-4d psi.

The three new parameter tuples (c,d,e,Q) are

    (2,1,0,4), (1,-1/2,0,3/4), (2,1,1/24,43/12).

Each has nonconstant I, nonzero parallel current, an elliptic circular
axis and compact nested pressure tori containing R=1,z=1/2. At this
point I=1 and all stage coefficients are rational. Every case has

    rank_Q J9=673, nullity58,

certified at40009 and40031. An independent polynomial assembler agrees
on all559215 Jacobian entries for each case/prime. Six primary minors
were replayed successfully; all force-balance and guard identities pass.
The global theorem applies to every seed.

Files: `examples.md`, `gs_examples_certificate.py`,
`gs_examples_symbolic.py`, `runs/gs_examples_*`.

## 4. Explicit infinite-codimension result for a restricted mode subclass

**LEMMA, complete all-order proof, independently audited.** If an analytic
or formal ROTATION-INVARIANT non-Killing strain mode in
V(B)={v:div v=0,(sym Dv)B=0} extends to an elliptic circular magnetic
axis, then psi has exact up/down reflection symmetry about that axis.
For fixed profiles and axis radius, all radial Cauchy derivatives from
order5 onward are successively forced by f'',f''',f''''. The first
restrictions are psi_Rz=psi_RRz=psi_zzz=0; the all-order constraints
are explicitly triangular with nonzero leading coefficients.

Consequently this restricted mode locus has infinite codimension in
the stated finite-jet sense, even within the reflection-even subspace.
The forced formal series need not converge or satisfy the remaining
compatibility conditions. The exact first even polynomial independently
reproduces X25's Solovev cubic obstruction.

Files: `axis_conditions.md`, `axis_low_order_check.py`,
`axis_even_shear.py`, `runs/axis_low_order_check.txt`,
`runs/axis_even_shear.{json,txt}`. The written audit is `proof_audit.md`.

This is NOT infinite codimension of the full exceptional-everywhere
locus. It assumes an actual compatible mode, invariance, and extension
to the axis; none follows merely from finite rank failure.

## 5. Negative results, unfinished classification, and the stopping point

No exceptional tokamak equilibrium was constructed or excluded in full
generality. The known hyperboloidal pressure exception has no elliptic
circular axis and lies outside the data class. The following remain open:

1. Whether the proper algebraic exceptional-everywhere sets have ANY
   member with nested compact tori, and their full real-zero classification.
2. Whether all-stage finite rank failure supplies a compatible convergent
   non-Killing pressure strain mode. The accepted implication from an
   actual mode to no regular center has no proved converse here.
3. Extension of arbitrary local off-axis modes to the axis or around the
   toroidal angle; general non-invariant and nonperiodic local modes.
4. Universal rigidity for every tokamak seed, or infinite codimension
   of the full exceptional locus; profiles held fixed arbitrarily and
   globally prescribed boundary conditions.

These are structural gaps, not numerical residuals. More generic rank
samples cannot decide them. The finite Noetherian ideals give an exact
reduction, but their complete elimination and a continuation theorem are
not available from this lane. This is the honest stopping point for the
unrestricted part of the mission.

An exploratory axis determinant run exhausted precision20 and was rerun
successfully at40; no conclusion relied on the incomplete run. All final
arithmetic is exact, with no floating-point rank or numerical field claim.
No packages or network were used, no files outside X26 were edited,
and git/bulletin operations used only `swarm/sw`. All delegated tasks
and computational runs are complete.
