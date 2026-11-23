Last updated 2026-11-23 01:07 by X41 (Codex)

# X41 continuation result: all-parameter finiteness, explicit constructed locus, and open special fibres

This report closes the continuation at the user's wrap-up request relayed by
the orchestrator in the R10 bulletin at00:00 on2026-11-23. The request was
seen at the next sync; local runs have been completed or checkpointed and
reaped. No new cluster request was filed after that instruction. The original
first-turn report is retained as `result_turn1.md`; its short resource stops
were not mathematical negative results and did not limit this continuation.

**Main outcome.** The FULL normalized Gamma11 is finite over Qbar for every
admissible pair with g0!=0. A completely located component has exactly1612
parameter pairs, exactly68 real and38 elliptic; its constructed lower background is unique
at every pair. The full stage10 scheme is generically the nine-sheet family.
The complete locations/count of possible additional Gamma11 points and the
full exceptional-parameter stage10 classification remain OPEN. This is not a
claim that full Gamma11 equals the1612-point component, nor a solution of the
MHD existence/nonexistence problem.

“LEMMA” below means a written exact proof with the stated independent internal
arithmetic/proof audit; it is not formal ACCEPTED status from a round referee.
Primary exact calculations without that audit remain explicitly marked CLAIM.

## 1. Full Gamma11: the all-parameter theorem

Put h=h0,g=g0 and define Gamma11 as the projection of ORIGINAL normalized
linearized solutions

    J11(h,g,a)*v=0,  v_s0=1,  g!=0,

with finite symmetric background coordinates. This is the brief's normalized
first-order failure set. It is distinct from unrestricted homogeneous rank
failure: h=0 has an s0-zero tail kernel even though its normalized incidence
is empty. No assertion concerning g=0, escaping backgrounds, or arbitrary
higher-weight nonsymmetric arcs follows merely from this normalized theorem.

**LEMMA, exact and independently checked:** Gamma11 is finite. It is empty on
h=0 and on the four original guard lines g/h=-16,-8,2,8. The exhaustive proof
is `gamma11_finite.md`. On the remaining chart use

    r=g/h, z=h^-2, A=a2/h^3, B=a3/h^5,
    z*r*(r+8)*(r+16)*(r-2)*(r-8)!=0.

Its44 equations are equivalent to the original normalized system. The proof
covers zero offsets, T=0, T!=0 with A18=0, H=7r+z-24=0 or r=3, and the
remaining open chart. Every introduced leading-coefficient/kernel/rank-one
boundary is retained. The component proofs and independent audits are linked
in `gamma11_finite.md`; notably `hzero_independent_audit.md`,
`guard_boundary_audit.md`, `T_finiteness_audit.md`,
`A18_finiteness_audit.md`, `content_curve_audit.md`, and
`offT_finiteness_audit.md` all passed.

The final open-chart step uses explicit necessary Sylvester determinants,
a proved global z-degree379, an exact r=5 pencil gcd1, and a z=1 gcd supported
only at excluded r=0,2. This is the K65 degree-preserving line-certificate
argument, not inference from random slices. Weighted coordinates and leading
forms provide the global degree bounds. The finite containers can contain
false candidates; they establish finiteness, not full actual-point enumeration.

## 2. The constructed component is completely located

**LEMMA, exact and independently checked:** the zero-offset constructed
Gamma11 component has exactly806 sign-orbits, hence1612 distinct parameter
pairs. It has exactly one constructed lower stage11 background per pair,
with a8 free. All points form one Galois orbit over Q.

The exact description is `rational_rur.md`. Let P(t) be the primitive integer
polynomial of degree806 in `runs/rur_candidate_P.json.gz`, let L be its leading
coefficient and p=P/L. Explicit rational numerators NX,NY,NH are in
`runs/rur_smooth_NX_k1024.json.gz`, `...NY...`, and `...NH...`. For every root t
of P and either root g of g^2=t,

    X=NX(t)/p'(t), Y=NY(t)/p'(t), H=NH(t)/p'(t),
    h=H*g, a2=X*g, a3=Y*g.

The regular reconstruction supplies the remaining background and normal
coordinates. P and P(g^2) are irreducible, of degrees806 and1612 respectively.
All four source identities were checked over Q by exact integer-polynomial
division and multiplication replay (1528.7s, peak4.67GB). That large arithmetic
run was independently reviewed, not rerun in full; independent-prime and
original37-adic seed checks provide additional arithmetic controls. The
irreducibility, sign-extension and seed audits are `rur_irreducibility_audit.md`
and `rur_galois_audit.md`.

Completeness is proved in `constructed_norm_completeness.md`, with independent
`constructed_completeness_audit.md`. Ten EXACT parameter norm polynomials were
computed and all1840 interpolation determinant pencils independently replayed.
Newton faces exclude p-adic escape; the full integral algebra has closed length
828, with both source-ideal inclusions, all820 S-pairs and all41 transformation
columns independently checked. Exact boundary quotients contribute at least22
lengths; the806 known interior points force equality, no remaining interior
point, and a reduced interior parameter scheme. The three boundary points
are artifacts of the unguarded norm model, not extra Gamma11 points.

The reduced local norm ideal also proves uniqueness of the background: two
common-background blocks in the completed rank-nine algebra would force every
norm coefficient into m^2, contradicting the local ideal m. This works with
nonreduced F/G fibres. See `constructed_background_uniqueness.md` and
`constructed_background_audit.md`. Exact37-adic units T=28,E=13 imply that all
constructed backgrounds avoid T=0 and E=0 by Galois conjugacy.

**Real locations.** Independent native-integer root isolation gives34 positive
and38 negative real roots of P. The positive roots give68 real parameter
pairs. Exact interval signs give38 elliptic pairs with g(g-4h)>0 and30 with
negative sign; none lies on the boundary. `real_constructed_points.md` lists
all34 positive-g representatives, with simultaneous sign partners. Exact
intervals and independent checks are referenced in `rur_real_count_audit.md`.
These real pairs are included in the1612 count; they are not additional points.

**Local nonlinear conclusion, exact/internal audit passed.** At every one of
these unique reconstructed backgrounds and every finitea8, the FULL nonlinear
stage11 equations are locally rigid against nonsymmetric arcs, including
moving h,g/backgrounds and ramified arcs. The original37-adic quadratic rank
obstruction transfers through the irreducible field, and the exact M64
product transports it along a8. See `rational_rur.md`, `rur_galois_audit.md`,
`quadratic37_control.md`, and `structural_analysis.md` Section7. This does not
exclude unrelated backgrounds over the same parameters or control infinity.

## 3. Stage10 over the parameters and motion of the nine

**LEMMA, exact/internal audit passed:** over Q(h,g), the FULL normalized
stage10 scheme, after its known free a7 factor, equals the reduced degree-nine
constructed F/G scheme. This is scheme equality, including elimination of
nilpotent offsets, not just nine sample solutions. The exhaustive T/E,
J/L and R/S cases use finite background covers and projective scalar models;
properness plus whole closed-fibre certificates justify passage to
characteristic zero. Candidate T*E is a unit and an adjugate then forces all
three offsets zero. Proof/audit: `stage10_generic_completeness.md` and
`stage10_generic_audit.md`.

The constructed algebra is explicitly free of rank9 over

    Q[h,g,1/(g*(6h+g)*(2h-g))]

with basis(1,X,X^2,X^3,X^4,X^5,Y,XY,X^2Y), here X=a2,Y=a3. The exact weighted
relations and both genuine obstruction multiplication matrices are checked
in `candidate_free_basis.md` and `candidate_basis_audit.md`. Their determinant
pencil tests a common background, including nonreduced fibres; it never
substitutes unrelated zeros of separate norms. The old E41 graph denominator
is unnecessary.

The constructed special fibres are also described:

| Parameter locus, g!=0 | Constructed stage10 fibre length |
| --- | ---: |
| g*(6h+g)*(2h-g)!=0, including h=0 | 9 |
| g=-6h, Delta=314876h^4+9833h^2-207!=0 | 8 |
| g=-6h, Delta=0 | 7 |
| g=2h | 8 |

These are F/G lower-background lengths with multiplicities, not always counts
of distinct points. Free top-background and homogeneous normal tails are
separate and are not included in these lengths.
Proofs: `parameter_structure.md`, `guard_minus6.md`, `guard_ratio2.md`;
independent core/source checks are recorded in `candidate_basis_audit.md` and
`exceptional_lines_audit.md`. The detailed minus-six infinity calculation is
written exact work; its full escape expansion has not received a separate
independent replay. `guard_escape.md` gives one a3 simple-pole branch when
Delta!=0 and two square-root-pole branches when Delta=0, explaining the lost
sheets. These classifications concern the constructed family; necessity at
all exceptional parameters remains open.

The nine at(1,6) belong to a connected cover with arithmetic and geometric
monodromy S9, proved in `nonic_motion.md` using independently checked exact
factorizations, irreducibility and real-root signs. They move analytically
locally off the discriminant, but have no globally fixed labeling. Exact real
counts include1at(1,6),3at(1,5),7at(1,3),5at(2,3). The smooth stage9 cubic has
genus1; the stage10 function has pole divisor5P+4Q, explaining degree9 and
the sum of its zeros as4Q in the elliptic group law. Proof/audit:
`resonance_curve.md`, `resonance_geometry_audit.md`. The smoothness and branch
guards are distinct.

## 4. Unfinished classification and retained exact work

The central open question is whether full Gamma11 has any additional
nonzero-offset points. Its finiteness is proved; its exact total count and
complete locations are not. The entire constructed component is exact over
Q, so rational reconstruction is no longer an obstacle for that component.

The completed T-branch model is `T_rank3_same_sheet.md` and
`T_rank3_status.md`: a cubic finite algebra, exact Q inverse/forced scalar/all
three offset maps, and ALL44 original source rows as explicit matrix circuits.
The main calculation completed1559.5s/1.45GB and is fully checkpointed. A
rank-three norm of a degree43 matrix pencil gives an exact common-background
criterion of degree at most129. Its130 values have NOT been expanded or
solved. The new forced maps/circuit arithmetic has not yet received independent
replay. Complements q=0,Lambda=0,Res(P,Q)=0 remain necessary; Norm(L) and an
extra Norm(pi_U) are correctly avoided. Two finite-field censuses found no
points on the specified rootwise chart; these are CLAIMs, not Q exclusions.

For full stage10, special-parameter necessity is still unresolved. The
T-branch noncandidate projection is independently proved finite away from
Qc320; the Qc graph/double-graph identities are exact retained work, with
remaining full-source classification open. The E1099 branch also remains.
See `structural_final_status.md`, `stage10_T_finiteness.md`, and its completed
independent `stage10_T_audit.md`; the new graph proof is
`stage10_Qc_graph.md` and remains pending independent graph replay.

On h=0, both nonzero-offset charts return unit over Q and65521/65519. On the
other four original guard lines, all13 charts return unit over Q and65521.
These are solver CLAIMs only. The h0 source-identity lifts hit auxiliary
memory scheduling limits (304s raw,493s after exact redundant augmentation)
and were escalated before wrap-up. The fresh independent h0-source replay
stopped on a generated-input syntax rejection; it is NOT a passed source
check and no new zero-offset F/G link is claimed. The independently checked
stage11 h0 emptiness theorem is unaffected.

At q=T=0, the full stage10 system over the exact cubic parameter field has
solver dimension9 and zero offsets. Its source-membership lift was
checkpointed and stopped at the wrap-up request after about4864s, peak220MB;
this remains an exact solver CLAIM; see `stage10_qzero_stop.md`. It was not
stopped by a short timeout.

All local jobs are closed or reaped. The completed independent checks and
explicitly unfinished h0 replay are listed in `independent_audit_status.md`. The earlier general Q(h,g) exact lift
used its full10500s local budget and has a48h cluster continuation. Resource
interruptions are recorded as such, never as evidence of emptiness or as a
mathematical reason to abandon a branch. The stop reason for this report is
the requested wrap-up, not exhaustion of the promising routes.

## 5. Cluster state at wrap-up

The table gives the last recorded state from `swarm/sw jobs X41`; “SUB, no OUT”
means no result has been received, not independent live scheduler verification.
No jobs were canceled by this lane. Frozen commands and exact inputs are in
`cluster/README.md`; returned files are under the named R10 cluster-out folders.

| Request / job IDs | Last state | What the answer would decide |
| --- | --- | --- |
| sigma11_plane_dp:30118761,30118762 | SUB, no OUT; earlier preemptions/restarts reported | Full normalized plane over two primes; possible complete modular projection, still requiring a Q argument. |
| sigma10_affine_Q:30118763 | SUB, no OUT;16GB48h | Explicit generic original stage10 transformation certificate/guards; generic theorem now independently proved by another route. |
| sigma11_candidate_plane:30118764 | Q SUB, no OUT; two prime jobs complete | Alternative constructed projection; mathematically superseded by the exact RUR/completeness proof. |
| sigma11_ratio_Q:30118767,30118768 | SUB, no OUT | Full/constructed Q(r) certificates and explicit parameter multipliers; finiteness now known independently. |
| sigma11_hzero_q:30118770 | SUB, no OUT | Direct original h0 stage11 unit certificate; emptiness already independently proved. |
| sigma11_guard_lines_q:30118771–30118774 | SUB, no OUT | Direct four-line original stage11 certificates; emptiness already independently proved. |
| sigma10_affine_modular_certificates:30124347,30124348 | SUB, no OUT;16GB48h | Generic function-field basis/membership supports at two primes, possible explicit guard refinement. |
| sigma11_module_Q:30145239 | SUB, no OUT;16GB48h | Full14-row extra-offset rank module; exact background supports/certificates. |
| sigma11_T_actual_plane:30145241,30145242,30145243 | Q/two primes SUB, no OUT;64GB25h | Actual full44-row T solutions on the recorded guarded chart, not only necessary core equations. Highest direct point-location relevance. |
| sigma10_hzero_unit_certificates:30155817(U),30155818(V) | SUB01:01, no OUT; two16GB12h jobs | Exact source identities for both h0 extra-offset charts; prerequisite to uniform h0 stage10 necessity. |
| stage10_Qc_full_source:30155819(RS),30155820(JL) | SUB01:01, no OUT; two16GB48h jobs | Full Q(r) RS/JL source certificates on Qc320, where a naive properness argument failed. |

Completed useful returns: the regular constructed Q plane30118775 (56 basis
rows,10752s; huge untracked answer not used as our proof), both regular prime
planes, T actualnorm4 job30128791 (88203terms, degrees442/323,1053s, bounded
parts), rank_cover9 job30145240 (degree24 residual after T^3), and recovery
RUR30145237 (65521^1024, all source/Newton checks true, bounded checkpoint).
The original RUR serialization failure was repaired. Bounded rational
reconstruction failure did not imply anything negative; the structured exact
reconstruction and Q verification succeeded locally. sigma11_norm9_exact
was fulfilled locally and withdrawn before submission.

## 6. What this says about the structure

**Established:** “nine” comes from an explicit finite algebra and a divisor on
a genus-one curve. Stage11 adds two genuine constraints on the same nine-sheet
algebra; their norm pencil has a reduced finite parameter support with one
background per point. Thus first-order resonance can occur at many algebraic,
even elliptic real, parameter values without producing a nonlinear branch:
the entire located component is quadratically obstructed.

**Established mechanism:** the top background is an exact product coordinate,
so tuning it cannot remove the intrinsic obstruction. Changing affine charts
can fake or lose components: E41 is only a graph issue, g=-6h genuinely loses
affine sheets at infinity, and the old h0 obstruction carried a spurious h^2
factor. Whole finite algebras, original-degree homogenization, and explicit
unit audits were essential to distinguish these effects.

**New usable ideas:** weighted order/leading-corank bounds with degree-preserved
pencils; a global free-nine basis; finite-O control that includes both
nilpotents and vertical torsion; independent integer-polynomial RUR source
verification after clearing derivative denominators; structured common-
denominator reconstruction; reduced norm support implying unique background;
and the rank-three all-row common-root circuit for the residual T branch.

**Unexplained/open:** why all constructed points form this particular
irreducible degree1612 orbit; whether any noncandidate Gamma11 point exists;
whether full stage10 ever differs from the constructed cover at exceptional
parameters; what the remaining T/Qc/E cases represent geometrically; and
whether the genus-one structure yields a uniform nonlinear argument beyond
the local finite-background results. No claim of global(AX)(i), an exact MHD
field, or a global nonexistence theorem is made.
