STATUS 07:53 | now: finished, pressure check PASS | since last: final build and audit confirm three named open lemmas for 27 | next: ten_jets and two H1 calculations in result.md
Working on companion 27 in the X213 worktree, lean-pressure only. Deadline 08:26 EST. No inbox yet.
Read X180 result and review, X165 norm and review. No mathematical GAP found.
The two clocks have a common power with the correct phase at the center by the Taylor power rule.
This uses compatibility and activity alone. The zero-norm plan uses two second harmonics and
the conserved energy of Riccati to get k² in ℂ(ξ²). The field reduction uses the checked
rate projection of companion 24 to make the five point coordinates and first derivatives
an ordinary finite generating set. Separate X165 §§1,2,3 into NormBound, ConicBound, ThirdBound.
For §3 symmetrize affine coefficients over ℂ(k,ξ,x) and differentiate Y=a p+b twice.
The first two modules compiled and are committed. Remaining files in progress. Build with
SW_MEM_GB=4 swarm/sw lean-pressure X213 lake build QS.Proofs.IndependentClockDimensionThird QS.Proofs.IndependentClockDimensionAssembly
Pressure queue waits have been up to twelve minutes during simultaneous audits. Allow time for the full check.

04:12. No INBOX.md. Verified in fe571ba and f68ea11. No GAP.
Zero norm is incompatible with independence. Assembly.of_comparisons reduces the statement
to the three comparisons in Reduction. The real affine line at the third-coordinate pole, plus
the weighted M row, gives the bounds on A,W,H (Third.bounded_line). The remaining problem
there is the direction and correction of X165 §3. The norm pole in §1 is still open.
In §2 use both Q2 and the acceleration row C, with two degree tests and a new shortcut.
For coefficients in the free conic field R over E = ℂ(k,ξ,G), split D into P x²+Q x+J.
If W=w x²+b x+e, the coefficient of x⁶ in D²W gives P²w=0. P acts by rotation with
rate w on p,Y. Rotation.impossible rules out transcendental w by choosing a pole of w,
applying the log split of companion 24 to Pw, then comparing the two equations of rotation.
When w=0 the same argument applies to Q and b, since Q²b is linear in Qb and b.
When w is nonzero it belongs to E and 4U+2K=0. The coefficient of x⁵ gives P²b=0,
which kills the p,Y part of b directly. This avoids the quartic-rank step. Work in progress.
The angular solve and its support test, the two gradings, Euler.forced and Rotation.impossible
compile. Pending the application of these lemmas, then the final forcing calculation at ξ=∞.

04:38. No INBOX.md or GAP. Algebraic norm comparison fully proved in b8a99b2:
QS.IndependentClock.conic_bound with no new placeholders. For G=I₂²−k²/4 scale D by the
signed clock z. Now zW is quadratic in z. The same leading rotation argument kills
the first harmonic. The second follows by isolating its sine in B and differentiating.
All new modules through 87f0ea0 verified. Still need the two comparisons for transcendental
norm. Build individual modules via SW_MEM_GB=4 swarm/sw lean-pressure X213 lake build QS.Lib.IndependentClockDimensionPrincipal
and similar for Proofs. Queue waits variable. Check the whole package well before 08:26.

§3 approach. At p infinity let e=1/p and δ=eD. LogBase, Disk and Specialization give a
differential residue field algebraic over the tilt field T, using δT ⊂ T+eT.
In this field δ is the Euler derivative in k at fixed clock. The new idea is to take
a second pole at k infinity and use the exact logarithmic rule from companion 24 there.
This avoids the Hilbert function estimate for the p-pole direction.
Write t=Y/p, a=A/p, b=W/p, l=H/p²+2b in the first residue field.
The X=0 compact equations from X153/directions and X151/principal.txt give
δa=a(2−3a+tb), δl=l(−6a+2tb), δb=l+(−2−a+tb)b, δt=(1+t²)b.
Thus v=tb and a have rational limits at k infinity. Use the rewritten quartic F of
IndependentClockDimensionPrincipal. If t has a pole, v has positive limit and
8−14a+16a²+2v has nonzero limit, impossible in F. An isotropic limit would give
v negative and nonzero, hence b a unit. The log equations for a,l contradict that.
So v tends to zero, b and l tend to zero, a tends to 0 or 2/3. At 2/3 the limit
t² is −145/117. Since the actual t² cannot be this by reality, the logarithms
of 117t²+145 and 3a−2, and the quartic to first order, obstruct this option.
At zero the log equations force a=l=0 exactly and F gives the angular conic.
Need also the first correction at the p pole from the packed rows L,B,M.
Normal generators a, l, (b+2t)²−2(1+t²), e are convenient for this. X165 §1 remains.

05:14. No INBOX.md. No GAP. X165 §§2 and 3 are now proved without placeholders,
including the separate independence assertion. See IndependentClockDimensionThirdBound
and IndependentClockDimensionConic. The only remaining comparison is NormBound, X165 §1.
The target still needs to be wired to of_comparisons in Assembly at the end of this work.

The §3 argument above works. The last step at a=l=0 and C=(b+2t)²−2(1+t²)=0 is as follows.
Use a largest r of a,l,C,e and set μ=δr/r. Divide the four equations by r and specialize.
In the residue write a,l,C for the quotients and X=x e/r, N=ν e/(k²r), I=I₂ e/r.
In Normal.change use the five new unknowns proportional to
  Q=C+2(b+2t)I−X/2−15tN/2, L=l+5N, A=a+X/4+tN/2, Z=bX−4N, M=bN.
The row differentiates triangularly. At k infinity b tends to zero and t tends to T=±1.
For 2δ the successive pivot limits are 16,128T,512,−1536T,−73728, all nonzero.
This forces the quotients to vanish, a contradiction. Checks and MChecks compare the
two highest layers of L,B,DL,M in the kernel, using the fixed packed rows. Orbit and
Exclusion connect this calculation to the real Taylor orbit. The generic differential
field and scaling arguments are in Lib, including the transfer of the residue Euler action.

§1 plan. If x or p remains transcendental over B(G), B=ℂ(k,ξ), take an auxiliary
variable z transcendental over the whole field and a degree-five polynomial f(z)
whose coefficients are x²,p²,Y²,A²,W²,H with the free square first. f is free over
B(G,z), by specialization at z=0. Choose a pole of G over B(z,f). Divide f by the
largest of its six coefficients. Its value now vanishes, hence the normalized
coefficients cannot all have algebraic residues over B, since z is still free over B.
This gives a moving projective direction without using a principal ideal theorem.
Still need the principal classification and local lift exclusions. The eventual audit
must include SW_MEM_GB=4 swarm/sw lean-pressure X213 check.sh.

05:59. No INBOX.md. No GAP. The generic slice argument above is now formalized
up to Chart.norm_pole in NormPole and Moving.scale in ScaleChoice. It handles x
or p free without adjoining any root of the clock. A pole of G over B(z,f)
exists by the field order lemma. Normalize the coefficient list by a largest
entry and use algebraicClosure B of the ordinary residue field to prove motion.

In §1 the first-order angular rank problem has a new solution. Work with
e=1/p, t=eY, b=eW, a=eA, l=e²H+2b, C=(b+2t)²−2(1+t²). Take a largest r among
a,l,C,e*x,e. Compute in the subring of elements with all eD derivatives bounded.
DoubleScale and DoublePoint check that the fixed polar rows satisfy the same
formulas as for §3 with the small parameter r in place of e, after multiplying
slots 2,4,27,35,37 by e/r. The tilt in slot 4 can be unbounded by itself.
Raw and FirstOrder give equations and the bound on the logarithmic derivative
of r. Reduce modulo r, then take the ordinary residue. Only the first quotient
needs to inherit differentiation. In the residue b must be transcendental over
B, so choose a second place at b=0. The conic forces t→±1. The five triangular
pivots from §3 apply unchanged to the first quotient via Probe and Boundary.
This works for rings with nilpotents. See AngularExclude, checked in 4d58371.
The last orbit connections Frame, FrameControl, AngularPole are still in progress.

For the principal system, lower excess degrees with 24*Z*p²=1−24*Z*Y²
where Z=slot 43. Guard proves this reduction in Lean. Preliminary calculation
needs 1,2,1,3 iterations on L,B,DL,Z*M. Shell* modules in progress verify these,
derive differential control and the homogeneous quartic. The remaining degree
bound is X153 directions §Which projective directions occur. V should be
amenable to working modulo (e,Z*J,J²) with J=(e*x,e*p,e*Y), e=1/A.
I needs the H1 quadratic lift of X165 §1. Several simultaneous full audits hold
the queue for 8–15 minute stretches. Aim to submit check.sh well before 07:40.

06:29. No mathematical GAP. See commits through 7f5a88f. The homogeneous
equations, the valuation refinement and the four polar chart changes all compile.
The angular exclusion is complete. Vertical uses a differential quotient discarding
all elements whose successive derivatives have order above the minimum r of X,u,v.
Since G has a pole, c=1/A has order above r. The homogeneous equations hold in
this quotient with X,u,v square-zero and pairwise products zero. Three derivatives
of the quartic suffice. The determinant on these three coordinates at b=0 equals
14088s with s²=−4. Transcendence of b proves the determinant a unit. The last
application and the main theorem file are in the current build.

The homogeneous classification still needs X153, directions §Which projective
directions occur. In progress reducing this to just the ten explicit polynomial
equations and three cones over characteristic zero. Also two H1 normal calculations
in Isotropic still to be discharged. Refine, Adjoin, BoundaryPlace specialize
independent ground and ratio coordinates by extending a partial homomorphism
to a valuation ring. PhasePlace uses ξ at a root of the first cosine, u=1
and inverse curvature zero. The four polynomial normals A,B,S,G of Tangent are
independent of the choice of sign of j. Their differentials in normal coordinates
are invertible at u=1. A largest r among these, y=k²/Gc and c=1/x supplies a
limiting direction, with c/r infinitesimal since c²=k⁻² y G. The remaining two
calculations are the tangent rank and the projection of the quadratic terms.
The first two quadratics of X153 suffice. Queue waits and audit RAM pressure
vary considerably, from 6 to 154 seconds per file during the last build.

07:12. No INBOX.md or mathematical GAP. The target was built in 48fbfcc with
the three placeholders. These are now more local. See 0c1f98d and c1105ab.
The homogeneous classification is just Shell.ten_jets, an algebraic consequence
of ten explicit integer equations over characteristic zero. Lie.zero removes
the Euler term and Projective checks all changes of chart and exceptional points.
The vertical differential quotient proof is complete.

New H1 idea. Section.cancel proves a general algebraic replacement for the
short analytic flow. In a Noetherian ring containing the rationals, if a
derivation preserves I and Dt is a unit, then t is regular modulo I.
The ideals (I : t^n) stabilize. Differentiating and multiplying once by t
lowers any stabilization index by one. Apply both to the normal ideal N
and to N² in the compact ring. Thus it suffices to compute the first and
second normal constraints on the fixed section u=1. AtOne proves directly
that the derivative of u specializes to −3. The only H1 calculations left
are h1_velocities and h1_section. In the latter, errors are the ideal
generated by the boundary ideal times N and by c and w. The proof does not
assume that u−1, inverse curvature or the cosine tend to zero at any particular
speed relative to the normal scale. The separate H1 modules through AtOne
passed. The restriction of the derivation and final assembly are rebuilding
after making Section.Stable visible across modules. Queue waits have reached
13 minutes, with the audits serialized separately. Next is the full check.

07:53. No INBOX.md or mathematical GAP. The committed source through
c1105ab passed both the companion build and the full pressure check.
The exact audit dependencies for 27 are Shell.ten_jets, Horizon.h1_velocities
and Horizon.h1_section. See result.md for references and a proposed finite
rank argument using only the degree-16 homogeneous component of the cut.
This last idea still needs a verified rank certificate and formalization.
I left the three resistant steps as named lemmas under the lane rule.
