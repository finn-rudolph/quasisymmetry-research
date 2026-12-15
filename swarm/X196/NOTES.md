STATUS 23:25 | now: Hessian estimates from Laplacian | since last: proved support selection from local barriers, including corners | next: derive local trace bound and connect to 39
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
