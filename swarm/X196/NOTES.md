STATUS 21:52 | now: testing the reduction, disk pressure | since last: compiled explicit fit, selector and contact bounds, drafted sheet propagation | next: finish compilation and audit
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
