# X22 result: two higher-contact gaps closed; pressure rotation remains open

Lane finished. All computations and delegated tasks ended. No FOUND,
nonsymmetric field germ, or compact toroidal equilibrium was constructed.
The remaining hyperboloidal pressure problem reached a documented impasse.

## Established results and evidence

1. **LEMMA: vacuum log and P2 directions exclude arbitrary contact.**
   At chi=phi+asinh(z/R), stage11 has no nonsymmetric-low solutions
   approaching in either remaining log or P2 projective normal direction.
   This is a second projective division theorem, not just a quadratic
   tangent obstruction. It uses an explicit persistent27-dimensional
   rank-drop family across the full exceptional-tail family.

   Evidence: complete written proof and independent geometry audit;
   exact Q ranks **951/970/972/973/974** in both directions. Every
   Jacobian and relevant Hessian column agrees independently modulo
   32009 and40009;20 nonzero maximal minors with hashes/indices saved.
   Log at the next stage12 gives1207/1228/1230/1231/1232 overQ.
   `theorem.md` Theorem1, `geometry.md`,
   `vacuum_profile_geometry_audit.md`, `constrained_curvature.py`,
   `runs/constrained_{pitch,p2}_L11.json`, `constrained_pitch_L12.json`.

2. **LEMMA: all formal parameter families through that vacuum seed
   are symmetric.** Combined with X19's other direction exclusions,
   formal spatial dilation over R((tau)) eliminates the final
   zero-base-strain combination. This holds even for wholly formal
   spatial coefficients; jointly analytic families are included.

   Evidence: written formal-algebra proof in `formal_dilation.md` and
   `theorem.md` Corollary2. It does **not** assert a uniform finite-jet
   neighborhood theorem for unrelated nearby vacuum germs, or
   Z11=N11 in the zero-base-strain finite-jet direction. Those stronger
   neighborhood formulations remain open.

3. **LEMMA: Gaussian TRANSLATION pressure seed is completely locally
   nonlinearly rigid.** At X20's mu=1 pressure seed, **Z11=N11** in
   an ambient neighborhood. Nearby actual and formal solution germs
   are magnetically Euclidean-symmetric, with the pressure witness a
   flux-function multiple of a Killing field. Every contact order is
   covered, and both current/pressure profile functions remain free.

   Evidence: full two-division proof, independently audited finite lift
   and tail geometry, and exact Q rank chain **1173/1195/1196/1197**.
   The symmetric screw curve passes every equation through parameter
   degree2; the full coefficient [h^2 epsilon] retains the MHS third
   derivative. Entire Jacobian, mixed Hessians, and all six polynomial
   coefficients agree independently at32003/32009 for the actual
   rational vectors. `theorem.md` Theorem3, `pressure_geometry.md`,
   `pressure_geometry_audit.md`, `pressure_screw_curvature.md`,
   `pressure_screw_curvature_q.py`,
   `runs/pressure_screw_curvature_Q_L11.{json,txt}`.

4. **LEMMA: universal first screw continuation.** Every translation
   symmetric MHS background carrying an invariant divergence-free
   strain-kernel mode has an explicit first screw background/mode
   continuation. It allows arbitrary flux/current profiles and has
   a finite-error version. Extending it over dual numbers supplies
   the missing incidence tangent across X20's entire45-dimensional
   pressure family, including its additional finite pressure coefficient.

   Written proof: `pressure_reduction.md` Section5; independent checks:
   `pressure_reduction_audit.md/.py/.txt`. This is a first-order
   incidence statement, not an actual family of exceptional screws.

5. **LEMMA: analytic first P2 continuation under angular-ratio drift.**
   The needed first correction contains log(rho) and an explicit
   analytic ODE solution; its harmonic full lift is proved.
   `vacuum_profile_first_order.md/.py/.txt`. Exact low-jet identification
   of X19's previously saved P2 tangent through degree9 is in
   `vacuum_profile_identify.py/.txt`.

## Remaining pressure-rotation question and negative results

At X20's hyperboloidal axisymmetric pressure seed, no arbitrary-contact
rigidity theorem or nonsymmetric branch was obtained. Its finite
incidence still has two extra LOW directions beyond the known actual
six-parameter family. At stage14, both primes32003/32009 give low
projection dimension8 through levels2-10; screw pitch and D(0) each
have rank1 and their joint rank is1. One low direction therefore couples
pitch and current; the other has neither projection. This is **CLAIM,
exact mod p**, not a rational upper-rank theorem or an actual family.
`pressure_rotation_low.py`, `runs/pressure_rotation_low_L14.json`.

The tested quadratic-surface background family with a homogeneous
invariant mode (even allowing its homogeneity to vary to first order)
does not supply a new shape drift: only the original scaling family
survives. This is a **restricted written LEMMA**, not a classification
of general nonhomogeneous corrections: `pressure_rotation_surface.md`.
The older fixed-hyperboloid stream ansatz was already excluded by X20
and was not repeated. A separate **restricted LEMMA** excludes saving
the next high pressure coefficient by arbitrary invariant harmonic CK
freedoms (`pressure_reduction.md` Lemma1, `pressure_profile_check.py`).

No persistent family or reduced higher-order ideal for the rotational
low drifts was established. Further progress needs a new construction
for these general directions or an explicit reduced ideal. More sampling
of the existing linear ranks or repeating these ansatzes is insufficient.

## Corrections, reproduction and final audit

An early pressure draft incorrectly excluded the screw continuation by
omitting a z derivative. Independent audit found it; the no-go was
withdrawn and replaced by the positive universal first-twist lemma.
The correction is explicit in `pressure_reduction.md` Section4 and its
audit. No false pressure no-go was promoted to the final theorem.

All runs used `swarm/sw run X22`, with outputs under X22. No package
installation, network, direct git operation, or write to another lane.
`final_audit.py` verifies all sources/artifacts, rank/audit summaries,
and the2MB cap; `runs/final_audit.{json,txt}` passes. The central proofs
build on the accepted X15/X17/X18/X19/X20 family and transfer lemmas;
their hypotheses and finite-stage limitations are retained.
