STATUS 01:35 | now: finished with two local named holes in 39 | since last: check.sh PASS on 0553636, no source GAP | next: HighModes and Elimination as in result.md
Worktree X196. Only lean-pressure/QS/Proofs/CoreZero*.lean and ZeroHessianRotation.lean.
See BRIEF.md. Workstation deadline 02:00 EST. No source GAP seen.
CoreZeroShell.near_of_shell uses 33 under positive pairing, order zero, and
the geometric auxiliary lemmas of CircleTubeGeometry, without 40.
dense_of_no_shell uses 32. Tested with SW_MEM_GB=4 swarm/sw lean-pressure X196 lake build QS.Proofs.CoreZeroShell.
Remaining route follows X168/orbit, amplitude, rotation §§1–3. In the last test try
the mixed contraction L,(N−iL) of the shear Hessian. It uses both NL and LL of
the affine-current Hessian. At support dΨ, dx, ds annihilate L, so the same
upper bound works for both, without bounding a profile derivative.

Commit 8c78dee builds QS.Proofs.CoreZeroContact (4 GB). No local sorry.
Theorem Trial.contact_false consumes a sequence of Trial.Law,
Trial.Principal and Trial.ErrorBounds (CoreZeroData), Trial.Contact and
Trial.TraceBounds (CoreZeroContact). It proves the contradiction including
the affine-current step (CoreZeroCurrent.current_hessian) from only these
sequence estimates and the frozen data. Remains to construct these objects.
Changes to X168/rotation §§2–3:
* Normalize the amplitude and remainder by the fixed scalar χ(x) per
  sample. Cross α²dχ=Ωχ+S before division. CoreZeroExterior derives a
  polynomial identity, CoreZeroSample differentiates it in L. The angular
  error uses only the indicated dS(u,K) derivatives, not ∇²G.
* Write y=(N−iL)α, z=Lα, m=D²α(L,N−iL), A=β(K), H=Ω(K),
  c=2H−Aα. Transverse crossing gives y+2iz=O(α). Angular crossings
  give cy=O(α s) and cm+Azy=O(s y). Here s is the derivative size.
* Contracting R8 in N−iL gives y=iμA_pair J_N+O(s) at support and
  m=iμA_pair (J_NL+iJ_LL)+O(|y|) after the transverse crossing.
  Critical-affine minors imply d m=O(s y) for d=Ψ_N, even with slope 0.
  Thus c=o(α), c=O(d), z=O(s), impossible. No isotropy test needed.
* CoreZeroShell covers all zero-speed intervals via 32,33, without 40.
Worktree Git index mounted read-only. Commit named files with the approved
Git commands, then run swarm/sw sync X196 on the clean lane.

21:52. 7ca2d6f and 90188be checked. The explicit fit uses K and
DK K at the base point in place of two first harmonics. The conditions
kill the four limiting rigid modes (CoreZeroFit.fit_kills_rigid);
the limit must be taken strongly for values and the first angular
derivative, available at the low orders of (O3),(O5). This avoids a
parametric fit IFT. CoreZeroChooser fixes Π₁₆, including its normalizing
factor. CoreZeroBounds gives the contact estimates, CoreZeroArcs handles
quantifiers and discarding finitely many orbits.
af7e3b4 is a DRAFT. Needs compilation. Six exact open inputs in CoreZeroOpen.
The new approach to magnetic propagation uses spatial jet induction.
Van.extend recovers one derivative from transport on a C¹ transversal,
first on U then V. Thus all derivatives of [R,B] vanish there. The jets
of a trajectory satisfy the angular rotation ODE since the commutator
of the rotation with the magnetic derivative vanishes to every order.
Apply 31 to the trajectories themselves and use NonzeroJoin.lines_meet_orbits.
No differentiation of the transversal more than once is required.
Workstation imports became very slow at ~21:29 (180–295 s per local
module, 6 concurrent Lean processes systemwide with >100k major faults
each, 900 s wrapper timeout after 5 modules). No X196 OOM. Checking
several files together with lake lean scratch/X196.lean in a single job
with LEAN_NUM_THREADS=1, SW_TIMEOUT=2700. Full check.sh still to run.

22:21. e860065 passed the full pressure audit. Upstream dependencies
33 NonzeroJoin.carleman_unique_continuation and 32 ResonantBand.jet_energy,
jet_moment. The propagation argument above all compiles.
47ede91 subsequently closed fit_recovery (build 39 passed). New proof
of O3 in CoreZero{Kernel,KernelDomain,Coords,IntegralRow,KernelRow,
KernelBound,Recovery}. Fix fit at z and evaluate on X(t)=Φ(Pt,x) for
P=2π. Let a=B·R/A, U=aK−R, L=rotate(0,e,Pt,K(x)), G=∫₀ᵗ L·K(X).
G(1) positive near the core by exact rotation there. Then
Q=L·(X−o)/P+(a(X)−1)G has derivative L·U+P div(U) G and increment
(a(x)−1)G(1), by div U=K a. Integrate the derivative of
(t−1)U_i(X)−K_i(x)Q/G(1) and differentiate in x. This gives the
fitted recovery estimates without choosing a longitude.
Work on differentiated_traces next via moving fields N,L and u=NΨ,
v=LΨ. Put h=K·T. Modulo smooth multiples of dΨ, frozen rotation
errors and current defect, h Re α = −2Nv = −2Lu, h Im α = Nu−Lv,
A J = Nu+Lv. Commuting N,L yields directly the two trace combinations
in CoreZeroContact with multiplier i|B|. Need the error through one
L derivative. Then four remaining large inputs of CoreZeroOpen.

22:53. No INBOX. 1ec2f85 built 39 with 4 local gaps. Replaced cubic
contraction by direct differentiated moving-frame argument, all proved.
CoreZeroFrame through CoreZeroCombine. u=NΨ, v=LΨ, h=K·T, A=B·K,
b=|B|. Use a linear projection DK→E left inverse to e↦cross e.
The errors in DK−cross E, E·K and currentDefect, through two derivatives,
are O(s) by the fit at each point (parameters frozen) and 08. Up to
these errors and smooth multiples of u,v,
 h Re α = −2Nv = −2Lu, h Im α = Nu−Lv, A J = Nu+Lv.
Commuting derivatives on u,v gives
 Nα−iLα = i b (NJ+iLJ)+O(s).
TΨ=0 reduces T derivatives. If s, transverse derivatives of α,J
are O(g), invert the same four equations for the L derivatives of
Nu,Nv,Lu,Lv and get the residual derivative in L also O(g), including
the moving-to-fixed slot corrections. Therefore the same TraceBounds
used for contact hold with k=i|B|, including constant pressure.
316107c built CoreZeroGraph.lean. Finite order at every nonzero
speed point by 31 on F=|γ'|² and NonzeroJoin.lines_meet_orbits.
Extract critical arc near any strength extremum on a nonzero speed
leaf inside any open set. In a two-variable magnetic strip take a
local extremum of least positive order across the strip. IFT on preceding
derivative gives unique root graph, containing every nearby extremum.
Persistence by compact time interval gives graph over open subinterval.
No Baire theorem. Remains wiring to 39.

23:25. No INBOX. 42782d5 built 39 with local_layer replacing
support_records in CoreZeroOpen. New proof of the X154/flat_record
selection with corners and unrestricted speed. CoreZeroEnvelope through
CoreZeroRealize. On small solids take the two positive radii b of
±X, X=1/F−1/F₀. Write r for their sum, j=|mean parallel current J|
on the face, d=max ‖DΨ‖/‖DX‖ there. The left derivative of b is the
minimum ρ=‖DX‖/‖Ds‖ on that face. Every limit of earlier maximizers
attains the minimum. This follows by testing in one fixed outward
direction from earlier supports. Use the 06 secant estimate extended
by density to see DJ parallel Ds there and bound the left growth of j
by min ‖DJ‖/‖DX‖ on the minimizing subset times the growth of b.
Maximize d/(b+r₀) on smaller surfaces to control d, then (j+Kd)²/r
globally on both ends. A one-sided upper test of slope A for d in b
implies A ≤ C(j+d) and size ≤ C(j+d+|A|) on all minimizing supports.
This gives the desired derivative ratios there and persists strictly
on all earlier supports close enough, so choose a nonzero speed leaf.
No Baire, measurable selections or total variation. CoreZeroMinorant
built with the touching quadratic test. At a minimizing support x,
σD²Ψ ≥ d D²side + A Dside ⊗ Dside where |σ|=1, σa=|a|. It remains to
derive the two scalar inequalities by the trace bound, using
|tr D²Ψ| ≤ C(|J|+‖DΨ‖) + size/100 and |J| ≤ C size.

23:40. 4b6d4ea built 39 with support_records fully proved. Three open
inputs in CoreZeroOpen. Trying an alternative to O5 for SmallFit, independent
of the harmonic pressure calculation. New argument below is work in progress.

Fix fitted rotation at z. In its cylindrical frame use X=ρ∂ρ, Y=ρ∂y,
D=∂φ, so [X,Y]=Y. Write K=(ρu,ρ(1+h),ρw) in orthonormal slots. Six
strains of K are A=(X+1)u, B=(Yu+(X+1)w)/2, C=Yw,
E=u+Dh, F=Xh+Du, G=Yh+Dw, the last two doubled. A+C+E=0.
Let Q=XE−DF, P=YE−DG, L=−Q−E, R=DP+(X−1)G−YF.
Exact commutations give Xu=D²u+Q, Yu=D²w+P, Yw=−(1+D²)u+L,
DXw=D(1+D²)w+R. Cross YDXw=D(X−1)Yw to obtain
  2D(1+D²)u = D(X−1)Q + D(X−(2+D²))E + YR =: Z.
  2D³(1+D²)w = Y Z − 2D(1+D²)P.
By strain (80), if g=Bρ/Bφ, k=By/Bφ then F=−2(g A+k B),
G=−2(g B+k C), E=−(gF+kG)/2 modulo errors bounded through all fixed
spatial orders by any fixed positive power of ‖dΨ‖ (08).
Goal: all fixed fitted jets o(size^n) successively for n=1,2. Contradict
by normalizing on a bad sequence z approaching one core point. Norm H
is maximum of |h| and of |X^iY^jD^p (u,w)| through odd weight J≥11
where weight=2i+2j+p, over one K period. Suppose H dominates size^n
up to a constant. For n=1 all higher derivatives of the departure are
o(1) by smoothness and flatness. For n=2 they are o(size) by the n=1
result at J+4. Thus size times higher derivatives gives o(H). The size
and ‖dΨ‖ are comparable to their own values at z along the orbit.
In ratios g,k derivatives of weights 0 through 2 are O(H+size), by
dΨ=B×K and differentiating KΨ=0 angularly. Their derivatives through
weight 5 are o(1) including all angular prolongations of the 2nd
transverse derivatives (core Ψ cubic vanishes and K formally rigid).
Terms in D^p F,G and other derivatives thereof of weight b≤J+1
are o(H) provided the u,w rows below weight b−1 are already o(H).
Indeed, ≤2 weight on ratio uses size+H times unnormalized higher
derivative of strain, weight 3 gives o(1) times a normalized row,
and at weight ≥4 the remaining row has weight ≤b−2. For E derivatives
through J+2 use two ratios. At weights through 5 the F,G derivatives
are o(H) unconditionally. At weight 6 only third transverse derivatives
of g,k times A,B,C can survive. Thus Z=o(H), YZ is a real linear
combination of A,B,C up to o(H), and coefficients tend to constants
on the orbit by rotational core jets (no vacuum agreement through three).
D on normalized jets means time derivative modulo o(1) by W=O(H) and
all higher derivatives of raw W tending to zero. Mean of u,w,h and
pure X^i w through i=floor(J/2) is o(H), by return and differentiated
return using angular and vertical shifts. Only derivatives of flow of
order one must approach the rigid ones if proving means successively.
D(1+D²)u=o(H) gives (1+D²)u=o(H) by periodicity and mean. Dh=−u+E
then h=Du+o(H) by the mean. Fit u(0)=h(0)=0 kills u,h and A,C.
Remaining D³(1+D²)w=c B+o(H), DB=D(1+D²)w+o(H), real constant c.
Skewness via derivative of B(D²+D⁴)w−((D+D³)w)²/2 gives c B=o(H)
by periodicity. Thus w reduces to one harmonic, killed by w(0)=Dw(0)=0.
Iterate the four commutations and crossed equations in weight to
eliminate all jets. For pure X^m w use DX^m w within J (odd J) and the
mean. This yields the contradiction and avoids Fourier series and
a lower power bound on shear. Need formal proofs of these steps.

00:00. No INBOX. d5558b6 built CoreZeroStrain through the normalized
weighted induction, including the low periodic argument. CoreZeroSignals
defines the quotient ring Q of bounded real signals on the periods by
uniformly vanishing signals. Diff is an existential periodic derivative
relation in Q. CoreZeroShadow uses an additive projection onto bounded
signals to transport identities even when the highest slots being
cancelled need not be bounded separately. CoreZeroStair vanishes by
strong induction, with odd final weight. CoreZeroStrain applies the
weighted Leibniz rule to the six strains modulo negligible errors and
proves the hypotheses for that induction. In fact it suffices to
know all pure radial means of w vanish and that h has zero mean.
Operators, Reorder, Samples give actual differential operators applied
on pairs (z,x) with first argument frozen. The cylindrical route is
still in progress, not yet connected into CoreZeroOpen.

00:37. No INBOX. CoreZeroReturnFit built at 726a692. Proved the
two-pass argument on actual cylindrical jets under the input
estimates. Challenge is any bad sequence with H the peak of all
three components through odd weight M on the whole orbit. The first
pass gives weight M+6 at power one. It supplies the extra five slots
for the second pass at power two. Both are uniform in the reference
phase by differentiating Ψ∘Φ twice. The proof of the same loss
through five ordinary derivatives uses M=11. See CoreZeroChart.square.
Patch is the explicit frame of the fit used in CoreZeroOpen. Its
domain is the open set of pairs (z,x) with z in the fit domain, x
in the positive region and ⟨B(x),R_z(x)⟩>0. It includes every pair
of core points. The chart, trace law, initial conditions, exact
six strain formulas, three rows and defect estimates, and flatness
of fitted velocity jets are proved through CoreZeroDefectRows and
CoreZeroJetZero (combined check passed, separate build ongoing,
current imports 268 s per module due to paging systemwide).
Drafts in lean-pressure/scratch/CoreZero{Clock,ClockMean,Pullback,
AverageHeight,Vertical,TiltProduct,TiltTime,ShortRows}.lean.
For mean w use y = height minus its action mean, Z = y/ρ. All spatial
jets of y vanish on core pairs by writing y as the integral of
time times vertical velocity. Thus w = K Z + u Z, and X^i w
is an angular derivative up to negligible terms even after
normalization. For h use the periodic primitive
⟨Rot(t)K(z),Φ(t,z)−o_z⟩/r². For inclinations d = ⟨B,D⟩,
g = u−gh+ YΨ/(ρd), k = w−kh−XΨ/(ρd) from ∇Ψ=B×K.
Differentiate up to two meridional slots for vanishing by 07 and
any further angular slots by KΨ=0. D(ρd) vanishes on the core
by K(B·K)=0. This suffices even for a third transverse slot and
one angular slot. The intended integration in CoreZeroOpen uses
c = Cylinder.Patch.mk b T ht after fit_recovery and
Cylinder.Chart.square ht c.flat c.vertical c.clock c.inclinations c.errors.

00:52. No INBOX. CoreZeroFitMeans, CoreZeroFitTilt, CoreZeroModal and
CoreZeroOpen compiled and build 39 passed (6513 jobs). first_descent
is gone. Full proof of the needed consequence square_fit by the two
normalized cylindrical passes. The means, commutations on the primitive
and two inclination rows all worked as described above. No preliminary
lower bound on any M_j or nonzero flux assumption in this part.

Only two local named holes. critical_gain now asks for Modal only,
at any one phase t_j per active orbit in the chosen sequence.
CoreZeroModal takes a minimum of the shear modulus and a maximum of
the ratio of shear to size separately. It derives the upper bound on
the second using Frame.along_R and along_I. From M14 it proves the
uniform estimate for fitted jets through 13 by O3. Amplitude and
shear continuity along the orbit follow from the regularity already
required in the other open step pressure_elimination.

01:19. Read 01:15 INBOX, using the slot lock for all subsequent Lean
commands. Build of 39 passed (6517 jobs). CoreZeroHighModes now shifts
all comparisons of the shear at different phases into the proved part.
Assume only HighModes, the three undivided inequalities for the maximum
shear and dominance in degree 16. Use the last index 16 to exclude zero
maximum. Frame.JetCost.spinBound controls the action derivative of the
physical shear and its L derivative at an arbitrary scale, via commutation
with B and approximate covariance under the axial projection of DK.
Use the O3 recovery with M14 and the uniform bound on M16. Even for
arbitrarily small positive maximum a the oscillation is O(a²).
CoreZeroResponse changes the pressure input to a local field identity
and pointwise bounds on a tube. See Background.Elimination. There is
no selected sequence or gain in this input. SpinRow is the exact
angular expansion by two smooth multiples of NΨ and LΨ. Response
is a bound on the action Lie derivative of the principal form and
one L derivative in units of the fitted error through 13. Remainder
is in unscaled Cartesian jets 14,15,16. The drift estimates, Cartan
formula, normalization, relative bounds and contradiction are proved.
No source GAP identified. Two holes in CoreZeroOpen.lean only.

01:35. Read INBOX again. Full audit passed with the shared slot lock.
See result.md for the exact local and inherited holes and continuation.md
for possible approaches to relative descent and dual pressure tests.
Only critical_gain, pressure_elimination and exclude have sorryAx in
the CoreZero modules. Upstream holes are in 32 and 33. All runs ended.
Git commits are by named paths, followed by sync, as noted above.
