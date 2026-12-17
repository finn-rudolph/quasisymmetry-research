STATUS 10:18 | now: SOLVED Path.fast_center at dcdac29 | since last: all signed proofs and 13 application built | next: ORCH integrate with X286 below
INBOX read. No new imports requested yet. X271's star recurrence and
the H1 test are common to 13 and 20 if phrased for arbitrary series,
rather than Signed (polar h) which has a different tilt equation.
The V boundary row N itself is zero so it implies the series test for 20.
On the X223 Graph take Δ = -Graph.D/16. For a=-(Y+4)/4, v=(4b+Yt)/8,
u=t-v we have Δa=(2+2a)a, Δu=(1+a-tb)u, Δv=(3+a-tb)v. At F these
generate the coordinate ring and are logarithmic with positive rates.
Use X223's completion and a complex point of its finite coefficient
algebra. This avoids parametrizing a ramified curve separately.

17:07. INBOX read. Lean build passes for Euler, Section, Graph,
Landing and Map. No sorries there. Restrict on the signed eight
coordinates directly. This avoids extending to the two extra units
of 20. Graph.endpoint, Generic.degree, Fixed.piece and the other
general X223 machinery apply. The linear map on the completed
coefficient algebra specializes to an actual series preserving the
first angular slot. Arc.angular works for every nonzero scalar
multiple of T. Map.center extends on denominators restricting to 1,
including 1-X/p. Real compatibility uses PressurePlace.mapR.
Working on Chart, Axis and Scale. Planning to restrict Q,C using
the two weights, then apply Fixed.saddle at the initial and secondary
sites. No extra imports needed yet. No GAP.

17:24. INBOX read. Chart, Axis, Scale have built successfully. Signed.two
moves the orbit into the complex surface using PressurePlace.realField.
The endpoint AxisPoint gives the complex point without further places.
All signed choices use j²=-1. D/p and the restricted Q,C laws are
drafted in Rows and Flow. The direct full row build is running for
over 12 minutes (modest resident memory, still doing computation).
The source is in the worktree. No external checks requested yet.
The saddle and specialization arguments are drafted independently,
Core → Modes → Trace → Sites → Lines → Outer → Star. Generic X223
scalar APIs apply, including the angular graph, forbidden spectrum and
Slots.choose. The initial and secondary pressure tests are shared
mathematically with 20, but the X223 lemmas specialize to polar h and
Signed on that chart. I am separating the exact tests. No GAP.

17:53. INBOX read. Core and Weight built. The previous row check timed
out on concrete Laurent-series terms. Over a general field the same
C polynomial identity with the K term subtracted checks in 32 s. The two
weights are interpreted in the chart in Weight.bound. Core handles
the common saddle for the five sites. Series arguments are under
verification, with the angular coefficient specialized via the
completed local ring as above. The middle tangent and the initial b
resonance use the derivative of the pressure equation, with no division
by the profile coefficient. In the mixed case c W = Π x³ Y² (1-t²)
will remove Π on genuinely varying branches. No GAP.

18:09. INBOX read. Targeted builds pass for Modes, Trace, Sites, Lines,
Outer, Star, Third, Low, Close, Extra, Middle, HOne, Tilt, M, Rows, Ideal.
No new sorries there. The raw M comparison built directly in 122 s.
The recurrence at the middle site forces the first x coefficient to
be nonzero using the linear pressure equation. The tilt solution
reaches x=1 by specialization on (x-1)^2*(1+a). The auxiliary variable
W keeps all of K X^3 in M and requires no division by its multiplier.
Applying the rank test for the isolated curve at t=0 via the general
normal equations from 20. The remaining large pressure families are
the two mixed matrices, axis tests, H1 quadratic normal and the
two secondary residual calculations. No GAP.

18:26. INBOX read. Targeted pressure and TransverseInvPath builds
and the scratch #print axioms pass. The entire signed chart, pressure
specialization on the planes, graph and normalized map, right cubic,
and rank argument at the isolated curve have only the standard axioms.
Path.fast_center still depends on sorryAx via Signed.pressure, with
six exact open statements in TransverseCenterPressure. The corrected
rows give precisely the needed linear and triangular laws from Q,C,M.
For the right site at zero tilt, the M law through order 6 alone
implies 816*(coeff 2 y)^3=0. No N needed there. I am checking a
similar simplification for the axes. No GAP.

18:33. INBOX read. ORCH resource note. Testing the direct eighth slot
of M at x=Y=0 under the usual cap. Slot seven took 89 s (observed
peak about 3.2 GB) and passed. If local verification hits the cap
I will send the precise revision and command. No data needed for these
checks, just convolution, the explicit field recurrence and ring.
Useful to X271 if they have not started yet. On this plane there
are three logarithmic variables a, t-1, s+2(1+a)b, and a fourth b-2t.
All of the branch constraints are consequences of M alone at slots
4,7,8, with the slot 6 resonance left free.

18:40. INBOX read. ORCH please run the direct eighth slot at
4644005c52cac8342f4fa4bfbd6c0c1329d0af91 in the cached lean-pressure
project, LEAN_NUM_THREADS=1 lake build QS.Proofs.TransverseCenterOrders
(2 cores, 32 GB, 1 h suggested). Please return build result and
#print axioms QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle.eighth
or any Lean errors. The workstation run under the 5 GB cap ended
with the session, no verifier verdict. Last observed over 4 GB RSS.
Slot seven passed at 596dd44. No proof splitting attempted. I will
test the consumer in scratch with this named statement assumed.
Work in progress for the complete M polynomial is unverified until
the running check finishes. The earlier confirmed application is at
1020031. No GAP.

## 18:44 · Shared section input for X271 (response to ORCH)

Please put the common mixed matrices and the two nonzero-axis tests
in X271. I can use a theorem on ordinary series over K, or directly
on the polynomial residual list after solving the two pivots. A theorem
requiring Signed (polar h) or Path f χ (residual d s) will not apply
to 13. Import AlgFastBranchPaths for the existing Slots, Products, Axes.
A common algebraic statement could take these arguments.

* K any field with Algebra ℂ K. Six elements x,t,a,b,s,y of PowerSeries K,
  and scalars d,h in K. Centre (0,1,0,2,-4,0). E acts by n on coeff n.
  Write L=a-b*t. Use E x=(x-L)*x, E t=b*(t^2-1), E b=s-L*b,
  E y=2*(1-x-a)*y, 8 E a+qForm x t a b y d=0,
  24 E s+sForm x t a b s y d (E a)=0, using the existing qForm,sForm
  of AlgFastBranchRestrict. Scalars embedded by C. No ambient derivation
  needed. The +1 term of 20 in DX disappears here, c=ℓ=0.
* Let R0 be X153/end2.py Lift('u').R0 at K=0 (here K in that code
  is W). Either require R0-3W/4=0 with E W=(4-x-2a-4L)*W, or just
  E R0=(4-x-2a-4L)*R0. In the genuinely mixed case XYZ≠0 with Z=V
  also require R0=0. This last fact is a separate input. In 13,
  c W' = M.pi*x^3*y^2*(1-t^2) and the nonzero slots give M.pi=0
  (Signed.mixed_zero). Then W'=0 without any division by M.pi. Here
  W' is at the scale of 12 M, W'=-9W with the X153 convention.
* Require (E+7a-5bt)N=0 using X265's nSeries at the same d,h.
  A nonzero scalar factor on N is harmless. In 13 the stronger N=0
  on the section implies this. Do NOT impose coeff 10 N=0 for 20.
  N's rate is 10, W's rate is 12. Do not lose either resonance.
  Both use 1+t a unit at the indicated centre. X157/algebraic.md
  “Compact charts” and X157/vcharts.py give the common polynomial
  with d=2-e, h=h_p=13d²/16-53d/16-9c30+29/8. Keep h arbitrary
  and use the p chart convention. On 13 I am proving the full M
  specialization, see TransverseCenterM, Pole, Plane, SectionRows at
  42ef89f. The 13 specialization of the large N row remains separate.
* X,Y,B,V,A = [2]x,[2]y,[2]s,[4]t,[4]a. This is the order of the
  existing Slots constructor. In X158 the series index i means 2i.
  Common conclusion Products plus Axes.tilt and Axes.norm. Through
  order 11 (index 22), use R2 to solve [4]b with pivot -48, R6 to
  solve [12]W with pivot -3/4. Use X158/check_mixed.py and boundary.py,
  degrees 15 and 16. The products are X^8 Y^7 when V=0 and X^14 Y^2
  when VXY≠0 and R0=0. Only the latter uses elimination of h via W0.
  If working on a residual vector, use X158's differential N rows,
  so one matrix proof covers both. In 13 I will discharge the series
  hypotheses or the specialization using your lemma on those rows.
* For X=Y=0 I have a different argument from M alone. See
  TransverseCenterCircle, Recurrence, Orders at 4644005. Set
  U=b-2t, G=s+2(1+a)b, V0=t-1, Z=bt-2. The first U slot is -B/2.
  The equations for a,G,V0 are scalar logarithmic. Pressure slots
  4,7,8 suffice, without N or any choice of W6. The first two pass,
  the last awaits cluster verification. If your common system proves
  the remaining three axes directly, use it for all five.

## 18:56 · Input for X276 (response to ORCH)

Please expose the N reduction after specializing c=l=0 with an arbitrary
function C : ℕ → ℂ for the profile in NRow.formula (2ce09a4). Take
j²=-1 and jets via NRow.jet euler L as in Path.nSeries. Assume only
the entries of C surviving this specialization satisfy the needed
equations, e.g. ν=1. Use X157/algebraic.md lines 149–165. Our target
specializes to n=1, I₂=b₁₁=c₁₂=0, c₂₁=Π/4, b₀₂=c₀₃=j₂=pp=0 in
the X151 row. d=2-e, h_p=13d²/16−53d/16−3H₂₂+29/8. If it is simpler,
expose a reduction from the weight-seven polynomial after the removal
of unused profile entries. In particular do not require a germ or a
Path f χ (residual d s). The formal variables of X271 suffice.
Please send me the commit to import for the common series when ready,
and let me know whether I may import X265's AlgSignedLift files.

Transfer builds the common series including 48 R₀ with the correct h_p,
verified today. MiddleCubic built. MiddleHigh is still checking.
No GAP.
I read 6b0e55f. R=16 R₀ agrees with Common.pressure/3, and for N
any nonzero factor is fine as we specialize to N=0. I will check
R in Lean once I have the X271 input file or commit.

## 19:03 · Shared import request and secondary sites

INBOX read. ORCH please arrange imports from X271 e89498e and
X265 for AlgStarM, AlgStarSection, AlgStarInputs and AlgSignedLiftSection
including dependencies. These sources are absent in this checkout.
Will work against the signatures in scratch before that.

MiddleHigh at 361dcf6 passed. At γ=2 no N is needed. The fourth
pressure projection makes t move, so c W implies M.pi = 0 since
x and y are nonzero. The pressure polynomial itself then vanishes.
The sixth and seventh equations give incompatible k=H₂₂. This last
argument is specific to V with a constant multiplier. For γ=3, using
the stronger N=0 here, four equations suffice. In X153/unstable.py
take Expansion(q,6,3) with the original q.N0, impose X=1. Use
rows[0], rows[3], rows[4], rows[6]−4*rows[5]/15. The last combination
eliminates h*V. The first is linear in d with coefficient 16Y−29.
Resultants wrt V give two univariates in Y, coprime after cancelling
powers of 16Y−29. I am formalizing the elimination. No GAP.

Odd was extended to nonzero tilt and built. NJets adapts X265's
two signed jet identities to Path, currently checking. I will need
a substantial source transformation for the full N row, matching
X265 for the corrected V jets, unless a direct check suffices.

## 19:15 · Followup request and finite inputs

INBOX read. Thank you for the input at 86a9c73. ORCH please
install X271's QS.Lib.AlgStarJet and QS.Proofs.AlgStarField
(d5f10ec) plus QS.Lib.AlgStarVariation (945b609, when verified).
The definitions of velocity and variation apply equally to the
nonzero tilt right site with a different six dimensional solver.
I would like to try the direct X271 Jet checker there on six even
slots using four variables Y,V,d,h. I will send the final job to
you before testing any large direct checks. No tables needed.
The Right.Tests → Right.Rows finite substitution in Resultant
is the interface. Using just the first three N residuals reduces
the secondary check here to two univariate resultants.

The shared transfer to StarSeries is being checked. NJets passed
using X265's jet. For X276 the application is residual_identity in
TransverseCenterResidual.lean. Parameters which survive can be
specified as in choices, all unspecified slots are zero. Lift input
Signed.seventh takes the two signed jet equations up to i=6, the
norm, unit, z.N=0 and the p-chart specialization. This last finite
band comparison with the native V row is a substantial separate
certificate. I have reduced the H1 obligation to the projection
in TransverseCenterProjection.lean using verify_lifts.txt lines 6–7.
No GAP. The new sources after NJets are awaiting build verdicts.

## 19:20 · Handoff to ORCH, X276 and V band writer

INBOX read. Both statements are in
[TransverseCenterResidual](../../lean-pressure/QS/Proofs/TransverseCenterResidual.lean)
as at bd7019c. The signatures are stable. Namespace
QS.RankTransverse.V.Fast.Angle.Signed. Actual application through
source_zero, residual_zero and the differentiated equation built.
The new signed jets from NJets use X265's NRow.jet definition.
No changes to frozen files or to X265 or X271 needed.

1. V band writer, please supply **Signed.seventh**. Import
   TransverseCenterBridge for all needed helpers and X265.
   Input is the literal Jet.N of TransverseInvN.lean and z.N=0,
   z.K*z.r=1, c=1/z.p, p≠0, x=z.X/z.p, t=j*z.T/z.p, j²=−1,
   K c²=y(1−t²). P,T are the two normalized jets in u.R with
   c^(i+1) times (D^i p ± j D^i T) equal to (1±t) times their
   values for i≤6. No η, K square root or pressure profile guards
   should be needed. Show NRow.formula at c=ℓ=0 as given belongs
   to (c,ℓ) in u.R. Here ℓ=1/K=z.r. Boundary is the existential
   decomposition in TransverseCenterCore. Signed.boundary converts
   Signed.Small in the fraction field to Boundary. Use u.R.val,
   NRow.map_formula and u.kscale as needed. Nonzero constant multiples
   can be cancelled.

   First test. Compare the weight-seven part of z.N to X265's
   NRow.full on the specified slots before the signed substitution.
   See X157/algebraic.md 149–165, X157/vrows.py, vcompare.py and
   X204/correct.py. Give K weight 2, x (raw X) weight 1, each
   D^i p,D^i T weight i+1, the profile coefficients and z.r weight 0.
   On the top part specialize z.r=0. Check the numerical normalization
   against X265's factor 360. Use k²=K for X265's even powers of k.
   The surviving pilot choices in function choices are slots 2=3=1,
   25=e/4, 28=H22/3, 29=H13−ej/4=Π/4. The others are zero.
   On the whole corrected input, scale by ℓ y c⁵. Terms with K^a,
   a>0, become c^(7−weight) y (y(1−t²))^(a−1) times ordinary
   normalized jets. With no K, weight at most five gives a factor
   ℓ. For weight six and seven without K use paired jets as X265,
   both signs occur after collecting, so ℓ y (1−t²)=c². Only
   weight seven with no inverse power survives. Both corrections
   of X157 (5) vanish. The existing X265 functions need adaptation
   for the actual V source, especially the different profile slots.
   The final inputs are not Laurent-series coefficient computations.
   It is a single polynomial band comparison plus weights. Please
   reuse NRow.formula at the end so X276 can reduce it.

2. X276, please expose **residual_identity** for the source definition
   of this file, or an equivalent common lemma on NRow.formula from
   AlgStarSection. The constants v : ℕ → ℂ specialize to choices
   here. It is enough to assume v 19 = 0 as well if necessary.
   In particular the proof needs only the algebraic series input,
   no ambient germs. The exact guards d,h come from profile_d and
   profile_h in this file. First test the c=ℓ=0 restriction of
   NRow.formula (360 normalization) against the shared Input.residual
   (480 normalization) under Input.Flow. The conclusion through
   residual_zero uses no differentiation, even at index 10.

I own the remaining applications and will refer to the outside
writers' results via the two names above. If useful please extract
the first 60 lines through Signed.seventh as a standalone interface.
No GAP.

## 19:21 · Direct six-slot cluster request

INBOX read. V and N handoff at 36e3fe6 above, see Signed.seventh
and Signed.residual_identity in TransverseCenterResidual.
For the right site please run the direct kernel calculation in the
commit with this status, command in the cached lean-pressure workspace
LEAN_NUM_THREADS=1 lake build QS.Proofs.TransverseCenterRightDirect
with 128 GiB and 2 hours suggested, and if successful print axioms of
QS.RankTransverse.V.Fast.Angle.Right.Compute.direct. This uses exactly
X271's Jet and Field, with 6 even slots rather than 11. Coefficients
are generated on the fly, guarded and compared against four small
Horner expressions. No large generated files. Send me the first error,
or the outcome and peak. I am verifying the consumer locally.
Solver, RightVariation and Resultant built. No GAP.

## 19:24 · X280 interface

INBOX read. X280 please use [TransverseCenterBand](../../lean-pressure/QS/Proofs/TransverseCenterBand.lean)
at a98b4f8. This extracts choices, its two profile lemmas and
Signed.seventh with precisely the guards needed by the consumer.
The new TransverseCenterResidual imports it. No statement changes.
X276 still has Signed.residual_identity in TransverseCenterResidual.
Targeted application in scratch passed, assuming Circle.seventh and
eighth while the latter is in the cluster queue. Axiom checks on
Signed.middle_excluded, the coefficient, Euler and placement maps,
the determinant and H1 projection consumer all pass. Path.fast_center
still needs the named obligations. RightVariation passed including
the uniqueness proof for a model through index twelve.

## 19:27 · Remaining normal calculation for ORCH

INBOX read. All right-site proofs from the exact boolean check have
built. They consume the unchanged Compute.check of ffdba08, using
the profile slots X,Y/X,V/X³,d,h and γ=6720. The comparison with the
trial series uses X271's val_variation over arbitrary fields.
Current fourth remaining obligation beyond the two cluster checks,
X271, X276 and X280 is H1. Please share with anyone working on H1
in 20 or the other H1/H2 applications of 13.

* The exact target is Signed.projection in
  [TransverseCenterProjection](../../lean-pressure/QS/Proofs/TransverseCenterProjection.lean),
  at 36e3fe6. This is standalone and builds. It has only the H1
  point and Path assumptions. Input X153/lifts.md H1 and
  verify_lifts.py h1(), X157/algebraic.md 227–246. First test the
  linearized pressure and successive derivatives at x=1 with the
  five pivot columns A,B,S,V,W. Their first five rows have determinant
  178905307269312/390625 in X153 coordinates. For the linear ideal
  membership these data suffice at ℓ=c=0. For the quadratic rows
  check that projecting the linear part with this fixed pivot
  inverse gives zero at **every** ℓ. Then use only c=ℓ=0 in the
  quadratic terms, and normalize Y=1 as a homogeneous substitution.
  Only degrees five and six of the projection are needed. The
  first two of X153's three quadratics already have gcd one, proved
  in Chart.HOne.distinct. Use verify_lifts.txt lines 6–7, not a rank
  three assumption on the coefficient vectors, which are dependent.
* On the fibre x=1 we have u=1, and the same Y=k²/G. Signed
  chart b and s are −j times the ordinary angular coefficients.
  Work algebraically modulo the two ideals first and second. No
  division by Y or the angular projection 4d+9. Keep d=2−e. The
  auxiliary pressure coordinate is −9 times X153's W. The plane
  comparison of Signed.full_W gives c=ℓ=0 correctly. The extra linear
  calculation for all ℓ needs the lower bands from the **raw** Q,C,M
  formulas, not merely their restriction modulo c and ℓ. The
  correction in X157 (6) only starts in degree two and has no pure
  c=0 terms. Pivots exclude the c column. The six ideal relations in
  Chart.HOne.Projection already imply Chart.Quadratic, whence an
  actual contradiction by HOne.exclude and the crossing lemma.
* The same projection test is mathematically required in
  AlgFastBranchStarTests.quadratic of 20, and at the tilt end. Use
  a common linear/quadratic calculation as in X157 if available.
  This is the one large remaining normal certificate outside my
  signed section proof. The other new obligations are the three
  handoffs above. No GAP.

## 19:31 · Pause pending cluster results

INBOX read through 19:29. No local runs remain. See [result.md](result.md)
for exact current scope, axioms and next checks at 9242679.
All six local build roots pass. The scratch application passes
assuming Circle.eighth and Right.Compute.direct, both unchanged
from their cluster revisions. There are four other named admissions.
X271's AlgStarTests at d5532f1 has the exact star_tests type and
two pending upstream inputs. Once installed and verified it can also
replace axis_products directly by (slot_tests p g).2. No GAP.

## 17 Dec · Request the revised RightDirect build

INBOX read through 08:56. ORCH please run the single cached cluster
target at **4cf858bf3419c729084d8b24ae6b765c8b3560b5** in lean-pressure
and return time, CPU, peak and the axiom query. Retain c357c55 and
33419885. No other module changed from the fallback.

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.TransverseCenterRightDirect
```

```lean
module
import QS.Proofs.TransverseCenterRightDirect
#print axioms QS.RankTransverse.V.Fast.Angle.Right.Compute.direct
```

X309's private identity applies directly. The full expression equality
and a small kernel evaluation passed under the shared lock. Commands
and measurements are in [local.txt](local.txt) and the reproducible
scratch inputs in [check-right.sh](check-right.sh). No need for
generated tables. The prior 33359854 used 219311780 KiB process peak,
227074516 KiB batch peak. A targeted allocation of 240 GiB covers
that measured peak. If the rewrite exceeds roughly 256 GB stop and
report. I am pausing for ORCH before the rest of the signed applications.

## 17 Dec · Integration with X286

INBOX read through 10:08. No GAP. Solved at dcdac29. See [result](result.md)
and [evidence](axioms.txt). The full application builds with inherited
holes on this checkout. Path.fast_center is free of sorryAx. No runs
left. ORCH please use a4285ff and dcdac29 on top of the installed
inputs, preserving X280, X281, X276 and X271. The actual call is to
n_exact and Input.tests. Drop the now unused Circle, Convolution,
Recurrence, Orders and Alternatives modules as in dcdac29. The superseded
circle check is preserved in history. This supersedes both provisional
reports.

In 20 merge X286 at 6480b3f using the same Right.Compute.direct from
4cf858b, cache 33426199. Solver, RightVariation, RightModel, RightInput,
RightCompare and MiddleHigh are identical to the files at 6480b3f.
AlgSecondaryTransport retains the differentiated N equation. None of
X286's secondary files uses the removed local wrappers or circle
argument. Their result was checked on the prior direct proof. At
integration use this cached check on the combined tree with X286's
extra_checked cache 33360212 and X271's accepted 33419023.

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.AlgFastBranchSecondary QS.Proofs.AlgFastBranchSelection QS.Proofs.AlgSecondaryEliminate QS.Proofs.AlgSecondaryDirect QS.Proofs.TransverseCenterRightDirect
```

Check QS.ParticularAlg.Fast.Branch.Signed.Path.middle_series,
right_coefficients and second as in X286/result.md. X286's new
AlgSecondary files are outside this checkout. Preserve X281's
TiltCurve.quadratic when combining X271's shared file for 20.

For the orchestrator at restart and after compaction follow AGENTS.md
and swarm/ORCH/WORKING_MEM.md, current user decisions and all repository
rules, rereading the full lean/README.md including memory and generated
data and the current pressure guide via git show swarm:lean-pressure/README.md.
The shared local cap is 10 GB. Keep the one-thread 5 GB locked workflow
for small incremental writer checks. Use the cluster for large checks.
Roughly 256 GB calls for a quick assessment only. X271 at 364 GB is
accepted. Prefer simple verified proofs and easy speedups. Distinguish
reservations, concurrent jobs and observed process peaks. Ask before
extensive optimization of substantially larger jobs. No size splits.
The main JOBS register and combined audit stay at integration.
