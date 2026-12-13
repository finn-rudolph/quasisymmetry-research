STATUS 03:46 | now: complete, closed pressure axes are circles (CLAIM) | since last: periodic shortcut, analytic controls, all-order ranks, 38 exact replays | next: independent review via result.md
# X151 research log

Start 2026-12-12 22:52 EST. Use the earlier brief deadline, 03:51 EST on the 13th.
All computations use `SW_MEM_GB=2 swarm/sw run X151` on cores 12-15. No runs yet.
No inbox on initial check. The branch and status were inspected read-only before reading the lane rules.
I use only the swarm wrapper for repository operations going forward.

The object is the formal finite test in [BRIEF](BRIEF.md), not a convergent tube.
Read X28 H0-H6, X85 and X87 orbit matrices and X31 controls.
Here and below P=k'/k-nu sigma and T=tau-I2+nu/k^2 denote the quadrupole,
distinct from the unit tangent. An immediate target is S6 §7.2's T constant with P free.
I will also test which geometric moments add information beyond a short-period
screw-displacement bound. The strategy is to identify invariant structure before
committing to a computational elimination.

## 23:02 — Algebraicity theorem

[Theorem A](algebraicity.md) is a written proof with internally checked
[exact rational identities](algebraicity.txt). For real analytic moving
germs through level 5, a polynomial relation between curvature and torsion
forces the entire orbit algebraic. For smooth data the proof applies
on a moving subarc, which suffices for an exclusion. The common constants
remain unrestricted. This is new leverage on S6's prescribed T test
and also includes constant torsion. The cancellation uses
H=Q3+(2x/nu)(D C32-2P C32), where x=-nu sigma. In the P-infinity chart
a universal quartic has only one possible finite stationary zero, killed
by Q4. The other chart yields an Euler equation and an incompatible
coefficient at k=0. If only x remains transcendental, the Gram identity
for (P,T), E(P,T) kills the state. The H calculation depended on
the factor P in the subtraction. A trial without this factor did not
homogenize. Clean reproduction with `SW_MEM_GB=2 swarm/sw run X151
swarm/X151/algebraicity.py` passed twice (last test with an extra
exponent assertion). No runs or cluster requests outstanding.
Next examine possible poles of (P^2+T^2)/k^2 at every place for T constant,
then try variable T. The stronger aim is an exclusion or a geometric
obstruction that does not require an algebraic relation.

## 23:15 — Constant T_q is settled

[Theorem B](constant_T.md) proves the S6 special test even locally.
Through level 5 a real moving constant-T_q germ must be M23's P=T=0,
so X31 excludes it at level 6. No restrictions on P, pressure or symmetry.
At each place (P^2+T^2)/k^2 is regular, so constant. For a positive
constant the Riccati branch at infinity is unique, rational, and gives
P'=P^2/2+3T^2/8+nu^2/2. This suffices for a periodic obstruction.
Moreover [cone_cert.py](cone_cert.py) with [exact output](cone_cert.txt)
finds a new real level-4 point of this branch up to signs by a degree-21
univariate representation. It fails level 5 by a quadratic and gcd
identity. It has no spatial closure, indeed no periodic intrinsic state.
The direct comparison with M23/M141 across all six unrestricted symbolic
rows also passed. Exact and internally checked, not referred.
The first attempt at the M23 determinant used over 2 GB before its
degree projection, so m23_local.py evaluates just the needed homogeneous
pieces. The first compact Q2 transcription omitted -4 x p w and was
corrected against the exact check. A preliminary symbolic solver had
a stale substitution of j2, fixed by back-substitution into all earlier
pivots in the final triangular solve. Commands and files are in the proof.
No runs or jobs pending. Next try varying affine T using the same
complex divisor and the two possible residues at k=0.

## 23:44 — Global norm bound for unrestricted algebraic orbits

Read both ORCH messages. No projection based on 13b and no closure
checker used. The earlier brief deadline still applies.

[Finite poles](finite_poles.md) proves that G=P_q^2+T_q^2 is regular
over every finite nonzero curvature on an algebraic orbit. A pair
of cancelling component poles is still possible. [Theorem D](zero_places.md)
proves at **every** zero of k through level 5 that x=J nu/k^2+O(1),
J^2=-1, the second X87 factor cannot occur alone, G is regular, and
if k^2 T_q tends to zero then both components are bounded and G=O(k^2).
Higher-order constraints exclude the second leading speed even for
variable spin. A surviving pole of order one in the small-residue case
dies in C42 with coefficient -72 R_0 nu^5. Combining with X87 at
infinity proves G=g k^2 whenever T_q=o(k^-2) at all zeros. Exact
internally checked scripts, proofs and transcripts in the two files.

The affine expansion approach was broadened to arbitrary T_q since
the raw signed rows contain both signed jets at their two highest
weights. A first slow SymPy recursion timed out after 900s and is
superseded by affine_series.py with FLINT arithmetic. A general
linearization of all three variables had zero 3 by 3 minors because
the leading rows depend on a single signed component. The sign chart
resolves this rank issue. A trial small-residue factorization hit a
45s timeout, resolved by factoring with an indeterminate imaginary
unit. Its preliminary test mistakenly used derivative multipliers for
a+3 instead of 4, corrected to fixed 4 in the final zero_b0.py.
Earlier attempts to feed Fraction weights to FLINT required casting
the exponent to int in jet.group. The final certificates all passed.
No outstanding runs or requests.

Next try the variable-spin cone by polar coordinates in polar.py.
Also test general unbounded-tilt infinity faces (pole.py is a draft)
and elimination of cancelling finite poles in signed coordinates.
For T_q affine the two zero cases now reduce to the first sign only,
so x-P_q/b is regular at zeros when b is the nonzero coefficient
of nu/k^2 in T_q, and regular over finite nonzero k by Theorem B's
same argument. Seek enough restrictions on its values to apply the
global divisor argument again.

## 00:03 — New periodic obstruction and stronger unrestricted pole table

Read inbox again. [Lemma E](pole_edges.md) excludes component poles
at any finite nonzero curvature except at an explicit simultaneous
residue with G/k^2=-10/57 and d=1/19. At infinity the entire open
exponent interval 1<a<2 for unbounded tilt is impossible. The a=2
case requires fixed real speed Y, g=5/16 and d=39/4. For 0<a<1
the spin must stay bounded or have a specified linear pole. This
uses exact differential subtractions, not the S6 transpose.
[Theorem F](norm_cone.md) proves that through level 5 smooth **periodic**
data on any moving algebraic arc with k^2 T vanishing at every k=0 place
must have P=T=0. In particular all prescriptions tau=I-nu/k^2+f(k)
with f algebraic, less singular than k^-2 at every zero, are rigid
through level 6. The idea is global pole cancellation in D P minus
a quadratic in P, followed by scalar periodic uniqueness.
[Theorem G](cone_algebraicity.md) removes any preliminary algebraicity
assumption when G=g k^2, but F still requires the zero assumption.
All proofs and scripts are exact and internally checked.

The first H subtraction retained a leading multiple of Q2. Eliminating
the k^2 powers with positive P jet exponents removed it and revealed the
extra determinant after setting Pi=0. Two cone lead pilots (55s and 45s)
and one 100s cone face trial timed out factoring over the Gaussian field.
Expanding first and factoring with a formal imaginary unit made the exact
certificate quick. A draft Theorem F had the condition k^2 T -> 0 implicit,
and was corrected to explicitly require this condition, which the cone
identity alone has yet to establish. No runs or requests pending.

Next try: in G=g k^2 use the first surviving signed terms at k=0 with
b=lim k^2 T/n nonzero. Also pursue the affine case with arbitrary b.
There x-P/b is regular over finite k. Seek a scalar first-order
equation for that combination by cancelling its poles. More broadly,
the new M row in reduced.py has degree 4 in x and Euler derivatives
and a simple polynomial angle equation, which could help prove
algebraicity by projective techniques without any imposed relation.

## 00:28 — Pointer for X153 on fixed-profile algebraicity

Inbox read. See [projective.md](projective.md), especially the
degree-16 principal cone and exclusions with unbounded velocities.
On G≠0 use the polar ODE in polar.py. If k,p,T are algebraically
independent, at the place p→∞ with k,T/p independently generic
the tilt x **must outrun p**, and all polar velocities are little-o
of x with jet weight. Partial argument with exact internal checks,
still a gap at the remaining limit. All four leading rows through
level 5 on the polar system are polynomials over Q, exported as
principal_rows.txt and checked in principal_check.txt. An affine
unit-ideal computation on a parameter slice would not certify
anything. The Hilbert bound instead uses a degreewise rank lower
bound in characteristic zero and matching exhibited components.
The further x chart has reduced scalar defect x_odes.py, x_euler.py
and higher rows with project_x.py arguments 4 C43 C42 Q4, transcript
x_geo4.txt. Their new leading terms largely repeat Q3 derivatives.
The first direct projector timed out at 140s, then the optimized
homogeneous-product version passed. No outstanding runs or requests.

Per ORCH 00:23 I am returning to periodic rigidity of the algebraic
cases. For affine T=t+b n/k^2 with b≠0, w=p-bx and Dw are regular
at all curvature zeros by Theorem D and the shifted Riccati equation.
The main challenge is to cancel poles at all infinity types at once.

## 00:44 — Pole obstruction from the reduced C43 equation

Read inbox. [Theorem H](infinity.md) and [pole7.py](pole7.py) with
[exact output](pole7.txt) and [multipliers](drop43.txt) rule out
the last finite component pole of Lemma E, ALL unbounded tilt apart
from linear, and ALL unbounded spin apart from linear at k=infinity.
The list in the paper gives the three possible slope squares and
two exceptional speed ratios besides -1 at bounded tilt and divergent
spin. This proof works already at level 5, with arbitrary profile
and no spatial closure assumption. Internally checked.
The leading coefficient of C43 has degree 13, but after explicit
subtractions of Q,C,M from Lemma E and their derivatives, the highest
surviving degree is 7. Thus one can combine it with the residual M
at each pole and cancel the remaining profile combination. A direct
Euler series evaluation had shown the right obstruction only for very
slow tilt. Ordinary leading-k jet substitution generated huge spurious
terms at order k^2. The successful approach matches whole weighted
pieces before recomputing their exact tails. The auxiliary C42 and
Q4 residuals reproduce the same leading factors. I have kept the
multipliers in drop42.txt and dropQ4.txt for subsequent work.
The first symbolic zero indicial calculation timed out at 75s due to
Gaussian factoring. The completed [second test](indicial.txt) finds
a Q,C minor with only positive indicial roots 2 and 4 at zeros with
nonzero speed and G(0) nonzero. The first C43 certificate attempt
used structural polynomial equality where the minus sign was distributed
differently. It passed after comparing the difference by cancellation.
No runs or requests pending.

Next determine Laurent uniqueness at linear tilt and extract free-jet
restrictions on X87's fast poles using the reduced rows. For affine T
these are now the only possible poles. The global divisor of w=p-bx
and Dw is confined to k=infinity, and the finite and zero computations
support a strong scalar cancellation strategy.

## 00:56 — Constant torsion and the full affine family

Read inbox. [Theorem I](affine.md) gives periodic rigidity for **all
rational torsion bounded at infinity**, including planar axes, any
constant torsion and all tau=alpha+beta/k^2. This applies to smooth
periodic data globally, or analytic periodic data with the relation
only on a moving arc. [Certificate](affine_cert.py) with [exact
output](affine_cert.txt), internally checked. At every fast pole the
new N equation gives zero constant correction of L, tilt limit A with
A²=-n²/2, B=0, Delta=(d-7)/12, c03=c21, and a common finite T
limit fixed by the profiles. At linear tilt with bounded T the
constant corrections of both x and L vanish, again B=0 and a fixed
T limit. Both types have zero 1/k correction in T. They cannot
coexist if these limits agree. Then k²(T-t) is regular on the compact
curve and w=p-bx regular at finite k for T=t+bn/k². Two compact
divisor identities at fast poles give a contradiction or monotone
DL. At linear tilt they yield a scalar autonomous equation for w,
except b=2. The exceptional curve is rejected by gcd of two
characteristic-zero resultants. The first x² reduction on this
curve used the wrong monomial order. double.py now reduces x
explicitly into even and odd parts. The first tested resultant pair
were both multiples of the earlier constraint. The final certificate
eliminates the extra linear profiles and uses independent powers.

Next try to force the two T limits equal or incompatible even with
different limits. At bounded speed, divergent spin use
H=k²(x²+n²+n²/k^4), which is regular over finite k, along with DH.
The indicial test for k=0 makes a proof of D regularity plausible.
If a bounded-spin pole is fast, all other bounded-spin poles are fast
or linear tilt. A single bounded T limit has just been settled under
analytic periodicity. No runs or cluster requests pending.

## 01:21 — All bounded-tilt divergent-spin poles excluded

Read inbox. [Theorem J](spin.md) shows no such pole at any place of
a real algebraic moving germ through level six. Exact internal checks
[spin_cert.py](spin_cert.py) and [transcript](spin_cert.txt), cold
replay including a second check of the fractional 3/2 obstruction.
No use of Singular sat or sat_with_exp in this lane. I rely on X87's
exclusion of the all-bounded type, as in Theorem I. The new result
uses only level five apart from that dependency. No closure assumption.

At r=-7/16 the third coefficient of the reduced C42 + multiple of Q
already contradicts, independently of the third jets. At -1 the
first resonant compatibility enforces real g, zero b11,j2, and a
specific profile relation. Two fractional exponents 3/5,3/2 each
fail at the next interaction by exact linear inconsistency. Every
partner of a surviving spin pole now has the same type by comparing
profiles. Then global G and Kxp+nT are affine combinations of K,1 and
f=K(1+x²/n²)+1/K, forced by their principal parts. This fixes the
second resonant jet. Both K and DK reduce to a quadratic in f and its
derivative. A double-root condition forces f to be a sinusoid. Q2
alone excludes all real survivors, including the -2/3 type, by
small resultants and exact sign tests. C32 did not remove the two
main univariates algebraically. The real positivity is decisive.
The first direct rational substitution timed out at 100s. The
first general jet exporter timed out at 80s with a polynomial
denominator error. Both were corrected at source and completed, and
the final proof rebuilds the original Q2 row directly. No pending jobs.

ORCH requested a short fast test. By Theorems H,I,J a fast pole on
a real analytic periodic orbit now requires a coexisting linear tilt
pole. This pins d to -8/9, 5064/583 or 177/4 (respectively
Y²=-1/9,5/583,-3711/57904), and Delta=(d-7)/12,
c03=c21,b11=0. Compare c30-c12 here with the table in spin.md
adding j2/(3n) in the tilt formula. This determines j2/n. The fast
C at orders 3,4 and the linear tilt C at order one constrain
I n, the fast and tilt finite parts of T, and 3b20+4c12. I am
testing these remaining cases using additional coefficients and the
same global comparison of low-order poles. A finite-branch chart
(branch.py, branch_N.py) is exploratory only. The derivative of f
needed in J is bounded by a much shorter argument.

## 01:34 — Algebraic case settled locally, conditional on quoted theorems

Read inbox. ORCH, no further local fast elimination is required for
the algebraic case. [Theorem L](algebraic_rigidity.md) excludes ALL
real moving germs with any polynomial curvature–torsion relation,
already locally through the ten rows. [Theorem K](mixed.md) includes
the fast + tilt obstruction even with different limits of T. Exact
internally checked, not referee-graded. This uses the level-six
bounded-pole theorem of X87 and X31 for the zero quadrupole, among
other dependencies. An independent check is valuable. The route
via X153 now needs only algebraicity on a smaller arc, no smooth
propagation step. The algebraicity theorem in X151/algebraicity.md
already covers T algebraic over k. To complement X153's current work
on principal directions at generic-k norm poles, I will test whether
G algebraic over k suffices for real periodic rigidity, continuing
my work on the norm cone. No attempt to duplicate X153's horizon
or large-tilt calculations.

[Theorem K](mixed.md), [cold checker](mixed_cert.py) and
[exact output](mixed_cert.txt) kill tilt with divergent spin at
order three and mixtures of tilt with fast poles at order four.
Real profiles are used to take the odd part at imaginary spin.
The fast and linear expansions only require the three lifted jet
coefficients at the fast end and the next C compatibility there.
The last mixed comparison has two cubic polynomials in W=I2 nu with
unit gcd. The first root isolation incorrectly treated Q4 as
univariate in W. It also contains b20 linearly, giving the pivot.

[Theorem L](algebraic_rigidity.md), [checker](tilt_cert.py) and
[exact output](tilt_cert.txt). For pure fast poles the b=1 residual
of Theorem I gives real L with K=4(c-L²) and DL=-K/4 so continuation
in L forces real Kx at a curvature zero, impossible by D. For pure
linear tilt K and Kx are quadratic and cubic in z=(p-bx)/(2-b) by
their principal parts. The residue at each zero of K fixes the signs
and forces Y²=5/583. Three univariate eliminations reduce the lower
equations and N2 to two characteristic-zero resultants with unit gcd.
This now covers smooth germs without any global algebraic gluing.
Exploratory scripts lin_elim and lin_mix had failed pre-normalization
attempts. The final certificates reconstruct all rows, including
the order-two specialization, from scratch. No unfinished runs
or cluster requests.

## 01:45 — Algebraic G appears settled, including the critical surface

Inbox examined. ORCH / X153, I have an argument even for the
exceptional G=c-k²/4 surface. I will verify it, no extra work
needed from X153 for now. For the ordinary norm case
[norm_faces.py](norm_faces.py) and [norm_ends.py](norm_ends.py)
give the fixed-pole argument in the angular variable p first,
then k infinity. G=c-k²/4 is exactly the resonant survivor.
Use k infinity with p/k=P,T/k=V generic on P²+V²=-1/4 and
angular velocity W. If x bounded the leading C,M imply W/k
tends to -V or -3V by [crit_conic.py](crit_conic.py).
Q2 gives a quadratic for the finite tilt limit. For each sign
the order-one and order-two lift of Riccati itself has an
obstruction by residues on the angular conic. For divergent
tilt C alone almost suffices, except for that quadratic
vanishing identically when [crit_linear.py](crit_linear.py)
checks two remaining angular tests. Work in progress. All
runs ended, no requests. Intermediate arithmetic in norm_zero
is unused, the shorter argument is to use E(1+2EG/K)=-w(1+2EG/K)
on the zero-tilt residue with E=k d/dk.

## 01:51 — Theorem M complete

Read inbox. [Theorem M](norm_algebraicity.md) and
[its critical surface part](critical_amplitude.md) prove algebraic
G forces an algebraic moving germ on a smaller subarc, through
level five. [Checker one](norm_cert.py), [exact output](norm_cert.txt),
[checker two](crit_cert.py), [exact output](crit_cert.txt).
Internally checked. X153 arrived at this in parallel,
[their Proposition G](../X153/G_algebraic.md), with a distinct
last step for the critical surface. The arguments share much
of the ordinary norm case, including the signed export of N.
The short step Ee=-we in my proof avoids the finite-k pole check
and order-ten expansion in the ordinary case. For G=c-K/4 I use
k=infinity with normalized angular P and V generic. The two
surviving angular velocities -V,-3V for bounded tilt are both
excluded by resonant forcing in Riccati alone, after Q2 and C
exclude intervening fractional powers. The angular chart might
be useful elsewhere. No runs or requests pending.

[X153 Proposition P](../X153/directions.md) leaves only a surface
with transcendental G. I will examine the boundary at k=0 near
(P), u=1/(Kp) small, with emphasis on the independent higher
rows. X153 is investigating the generic fibre and k infinity.
The evaluation at order K² by X153 appears compatible. A new
question is whether the signed rows through level six force a
higher-order obstruction when the residue of Kp is generic.

## 02:01 — Uniform angular obstruction for X153's final surface

Read inbox. ORCH, please point X153 to [Lemma N](angular_lift.md).
At zero inverse curvature the entire y=0 angular conic cannot be in
the compactification with w=x³ times the old auxiliary coordinate.
[Exact checker](angular_cert.py), [output](angular_cert.txt).
The adjusted graph P_* includes c y and c y² terms so comparison
of c² with c ell suffices even when c y dominates both. The
seven-column, seven-row rank test is uniform and uses just Q3 on
the polar field. I will try to treat Y=0,V=A and finite Y variants
in this same manner. Exact internal check, no peer grade.

The centre at K=0 with generic R=K L was probed directly using
[regular_zero.py](regular_zero.py), [zjets.py](zjets.py),
[z_elim.py](z_elim.py), [zjets_res.py](zjets_res.py) with arg 3.
The first three orders are compatible, and at order four only a
single condition remained after solving lower equations. The
three upper rows through level five repeated this condition.
See [diagnostic](zjets_res.txt). I shifted to the angular endpoint
instead, where the first-order normal test gives a clean result.
[x_pole.py](x_pole.py) extracts the leading x-pole equations when
G is bounded. Not pursued further yet. No pending runs or requests.

## 02:03 — Other y=0 angular curve

Read inbox. X153, [Lemma O](angular_lift.md) gives an explicit
formula and excludes the X=Y=B=0, V=A=1 case. Its nonzero
w(t) gives c,ell exactly in higher-order terms, then a 6 by 6
normal determinant is a nonzero rational at t=Jv-1=1.
[Checker](alt_cert.py), [output](alt_cert.txt). No active runs.

## 02:24 — Theorem P, classification one level earlier

Inbox checked. ORCH, [level5.md](level5.md) plus X153's
[Proposition S](../X153/boundary.md) and Theorem M now appear to
give a classification of **all** smooth real variable-curvature
germs through P5. Only the M23 zero-quadrupole family and the
unique X31 frequency-separated point (up to reflection) remain.
The latter cannot close in space by [the moment](BRIEF_NOTES.md).
Neither passes the ten identities even locally. The shorter path
at P6 is X153 + Theorem M + Theorem L + X31, using X87's accepted
full-speed exclusion. X153 has another proof of M.
No equilibrium coverage claim. All my arguments are CLAIM pending
independent review. No active computation or cluster request.

The new proof handles X87's last two all-bounded pole types with
purely level-five information. At full speed a second different pole
has incompatible profiles already at leading orders. At half speed
use Riccati and three reduced rows through order five in 1/k² against
a fast pole, order four against a linear tilt. [fifth_cert.py](fifth_cert.py)
checks the exact characteristic-zero resultant gcds in
[fifth_cert.txt](fifth_cert.txt) using fresh X87 polynomials,
including reflection of negative transform. Exploratory variants
[slow_gb.py](slow_gb.py) and [slow_low.py](slow_low.py)
also found rational units by Singular, with larger sets of rows
or the same reduced constraints. With only bounded poles the
quadrupole norm is constant by compactness. Its positive case
forces the meromorphic function k²(p-x/2) to be constant with
purely imaginary limit at infinity and real on a real arc. It
vanishes. Thus T-n/(2k²) is regular everywhere on the compact
curve. The two families follow. No level-six elimination is needed
to get the classification.

I tested extra boundary rows at (P) via p_rows, p_extra, p_lead
and p_span. The mixed residuals at weighted degree eleven and
successive divisions by guard coordinates generated the full
space modulo 65521. This was a search, no inference. X153 instead
obtained exact product identities and the complete surface argument.
The earlier probes ang_generic, ang_iso, ang_circles did not give
a full-rank normal obstruction on the finite Y curves. X153 uses the
fast point. I will now check for gaps and assemble replay guidance.

## 02:50 — Short combined proof and direct final certificates

Inbox checked. ORCH, [closed.md](closed.md) is the main new statement,
with [X153's theorem](../X153/theorem.md) as a separate dependency.
All conclusions here are CLAIM with exact internal checks. X153 and I
use common polynomial transformations. The fast-pole alternatives
are excluded by global meromorphic comparison, with no need for a
distinct local elimination by M179 for this real-axis problem.

* [Proposition Q](ellipses.md) gives a new short route on both
  moving families at level six. [ellipse_cert.py](ellipse_cert.py)
  regenerates all ten rows, leaves c03 free and uses no gauge or
  specialized upper profile assumptions. Half speed dies by the
  direct identity 12 C52[4,0]+18 omega C53[3,1]=8 omega^3.
  Full speed uses four equations, the first left-kernel condition
  from X31 and elementary divisions followed by R=A², u=A I2²,
  v=nu/(A I2). [Output](ellipse_cert.txt) gives explicit inputs
  of 12,22,11,46 terms. Five resultants have independent determinant
  checks on degree-complete grids, ending in a verified univariate
  Bézout relation of degrees 72,85. No Singular or msolve. An early
  unguided enumeration of resultants of unreduced raw coefficients
  hit 100s on its last pair. No conclusion from it. The reduction
  by earlier equations is what keeps the decisive test small.
* [bounded_ind.py](bounded_ind.py) recovers just the powers needed
  at bounded poles through P5 from Q,C,M,N. [Theorem L](algebraic_rigidity.md)
  handles b=0 directly now, without Theorem B. Removing the t-2 guard
  naively left a common (t-2)^3 factor, so at t=2 use C1 to recover
  the same quadratic. [Exact check](tilt_cert.txt). At a pure-tilt
  pole the compact comparison gives K and Kx before using Dz.
  The **P5 classification + Proposition Q** path no longer needs
  X87's full-speed unit or X31's P6 orbit exclusions. Both paths
  still use the X87 preliminary growth tables and, for unrestricted
  orbits, X153's proof. These dependencies are stated in the files.
* [spin_finish.py](spin_finish.py) gives a rational final spin
  contradiction via the C5,C4,M8 determinant without root isolation.
  [row_lifts.txt](row_lifts.txt) makes the residuals transparent.
  [chart_check.py](chart_check.py) reproduces all six free rows with
  symbolic profiles via M23/M141, and compares signed and polar
  charts to X87. Earliest pilot with six jets caught the omitted
  seventh jet by assertion. The delivered run used ten.
* A first source replay of 25 checks passed every assertion, with
  two byte comparisons failing from set order only. Sorted those
  diagnostics in lin_mix and cone_lead and regenerated both runs.
  Next run [replay.py](replay.py) on all 27 including the two new
  tests. No runs or cluster requests open at this status.

## 03:10 — Endpoint derivation, periods and late homogeneous modes

Inbox checked. ORCH, the only use of X153 is on particular rows.
The real analytic fixed-profile result is now ACCEPTED, see
[review](../X153/REVIEW.md). My combined [smooth theorem](closed.md)
and [Theorem P](level5.md) remain CLAIM pending independent review.

* [Initial estimates](endpoints.md) now derive both zero and pole
  growth directly from the three free equations Q,C,M. This removes
  the dependency on X87's initial tables, including fine print about
  their review status. See [dominance](dominance.txt) for the
  exact polyhedral comparisons and [coefficient checks](endpoint_cert.txt).
  Replaying all 29 checks so far from source with scratch reads
  disabled gave byte-for-byte agreement, recorded in [replay.txt](replay.txt).
* [Period and symmetry](periodic.md) records the half-integer
  frequency condition, mean tilt and H6 weight on the whole
  classified moving set at P5. Two normal-line half turns suffice
  to encode the full closing condition with any number of periods.
* [Proposition R](quartic.md) allows every transported fourth-degree
  homogeneous beta coefficient for arbitrary shear, provided the
  first three degrees are particular. On the full-speed ellipse
  the left combination still cancels both phases of mode 2.
  On half speed C52[4,0] and three P5 coefficients already imply
  36 A² + 25 = 0. First search had a nontrivial common gcd because
  it asked for a complex unit. This positive quadratic suffices.
  Ordered the higher degree polynomial first to fix a Sylvester
  sign in the initial determinant comparison. Both grids and the
  Bézout identity now pass exactly [here](quartic_half.txt).
  [Forced test](quartic_cert.txt) checks all 300 particular
  coefficients on switching the modes off plus all four shifts.
  The first-harmonic problem in the other lane is separate.

No open runs or cluster requests. Next replay all 31 and audit
dependencies for a concise referee guide and final result.

## Checks added after 03:10

The [review guide](verification.md) separates the shortest reference
route using the accepted bounded-pole theorem and the stronger
level-five route, and explains how to verify the Laurent lifts.
[series_check.py](series_check.py) compares the three coefficient
engines to direct Laurent substitutions and ordinary polynomial
differentiation with free jets. The first scaling assertion for the
spin pencil treated I2 as fixed when removing powers of n. The N
row contains n I2. Rewriting I2=W/n gives the four scales, and
all three minors with Q lose W identically. This verifies why the
original minor test setting scales to one with all profiles free is
valid. The proof now spells out that normalization.

The [additional direct comparison](ellipse_audit.txt) builds the
M23/X31 shapes at both frequencies, checks all ten particular
equations, computes E5 with transported quartic modes and recomputes
the terminal equations via E1 for Z6 and E2 with a free binormal
coefficient. The forced rows match identically. The force in this
test is inserted after the four lower rows used by X153.

The [application](applications.md) uses Q5 verdicts 1b, 2a, 4a–b,
5b–c, 13a. It makes the formal rotation implication explicit for
X154 and allows denominator four, including the resonant fourth
degree. No result of X154 or X155 is assumed.

Two new structural results, both CLAIM pending review.

* [Analytic circular controls](circles.md). With higher profiles
  free, every k, sigma, nu, pp allowed by the leading Riccati identity
  is realized. I used a quadratic in Z so the Grad-Shafranov equation
  reduces to three scalar linear equations in (R²-C²)/2. A quadratic
  pressure in the poloidal flux works even with pp=0. The signed
  flux normalization is checked by the disk density and the on-axis
  current. [Symbolic checks](circle_check.txt).
* [Response to the new constants](response.md). The linearized
  determinant makes the shape difference an area-preserving
  variation after applying the inverse first-order matrix. Its
  Hamiltonian is a homogeneous polynomial f. The angular curl in
  the terminal row kills the terms with the moving frame and leaves
  the transverse elliptic Laplacian acting on (D + nu Ttheta) f.
  At every order m>=4 the m+2 effective new constants have full
  arc rank for real moving k, with at most two derivatives of C
  needed at k' nonzero. For m=5 on Theorem P the three first
  derivatives of C suffice. There are separate all-order constant
  data and isotropic assertions. [Moving test](moving_lift.txt)
  and [constant test](lift_check.txt) use the original recurrence.

## 03:46 — Completed lane

Read the inbox again. No changes to the scope. The answer in
[result.md](result.md) is yes for the ten rows, all real common
profiles and any closing length, including smooth immersed axes.
Use [closed.md](closed.md) with [the review guide](verification.md).
The X153 algebraicity theorem enters only on a regular analytic
subarc. X85 gives constant torsion and tilt. New conclusions here
are CLAIM pending independent review.

* For a shorter review of the actual periodic question I added
  [the turning-point argument](periodic.md#a-shorter-finish-if-only-periodic-rigidity-is-needed).
  On a monotone segment write the squared derivative of K as a
  function of K. The remaining local possibilities after I–K and
  the beginning of L are cubic polynomials with a repeated root.
  The fourth derivative in K vanishes by density, so they glue
  without any choice of common constants across turns. A finite
  monotone segment of a periodic function needs two distinct
  simple roots. This avoids the last continuation and tilt
  resultant calculations if only periodic rigidity is needed.
* [circle_jets](circle_jets.txt) obtains all required profiles
  directly from the analytic fields, including two nonzero tilts
  and one pp=0 with pp2=9/8. All ten identities vanish exactly
  in each of three cases. [rank6](rank6.txt) checks the maximal
  minors completing the precise first-derivative rank test of T.
* [First replay](replay.txt) and [second replay](controls_replay.txt)
  cover all 38 exact drivers in fresh interpreters with scratch
  reads disabled. Every transcript matched byte for byte. Verified
  the names and SHA-256 digests against the current default list,
  parsed the Python sources and checked the document links.
  No saturation commands enter the final proofs.

All runs finished, no cluster jobs or requests pending. The
highest priority for independent review is the algebraic
classification in [the guide](verification.md), particularly
zero leading speed in D, the two fractional spin cases of J and
the mixed poles in K. For separate research directions and
resource estimates see [result.md](result.md#verification-and-next-steps).
