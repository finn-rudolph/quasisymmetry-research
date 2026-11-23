Last updated 2026-11-23 01:02 by X41 (Codex)

# Finiteness of the full normalized stage-11 parameter failure set

Evidence: complete written proof, with EVERY component independently replayed
in exact arithmetic and its mathematical argument reviewed. The final gates
are `A18_finiteness_audit.md` and `offT_finiteness_audit.md`. This is a LEMMA
with exact certificates, not a final lane report. Point location and the
stage10 specialization problem remain active work.

Write h=h0, g=g0. Over an algebraically closed field of characteristic zero,
let Gamma11 be the set of parameter pairs with g!=0 for which there exists a
symmetric background and a vector v satisfying the ORIGINAL stage11
linearized equations J11*v=0 and v_s0=1.

**Theorem (independently checked exact proof).** Gamma11 is
finite. It contains at least1612 distinct algebraic parameter pairs. There
are at least68 distinct real pairs in Gamma11, including38 in the
elliptic region g*(g-4h)>0. These are the real points of the explicitly
located constructed component; they are included in the1612 lower bound.

The finiteness statement concerns this normalized incidence. It does not
claim that every homogeneous kernel has a nonzero s0 coordinate, nor that
the full nonlinear stage11 equations are rigid at the finitely many pairs.
In particular h=0 has a universal s0-zero tail kernel, despite having no
normalized resonance. No uniform assertion about backgrounds escaping to
infinity is inferred.

## Exhaustive proof of finiteness

The h=0,g!=0 locus is empty by the original-source rank and finite/proper
proof in `hzero_independent_audit.md`. For h!=0, the four original parameter
guard lines g/h=-16,-8,2,8 are empty by `guard_boundary_empty.md`, independently
checked in `guard_boundary_audit.md`. Their earlier independently checked
finite-projection statements would already suffice for this theorem.

On the complementary original chart set

    r=g/h, z=1/h^2, A=a2/h^3, B=a3/h^5,
    z*r*(r+8)*(r+16)*(r-2)*(r-8) != 0.

Every (r,z) has at most two lifts (h,g), so it suffices to prove finiteness
of the scaled parameter projection. The exact original-source elimination
and invertible low-normal change give the44-row system in
`runs/scaled_offsets_full.json.gz` (the precise source path and hash are
recorded in the component manifests). All its normalization guards are
among those displayed above. Split according to whether the three offsets
(U,V,W) are zero.

When all offsets vanish, the incidence is the constructed four-core family.
Its parameter projection is finite by the two explicit26-by26 determinant
identities, proved global degree bounds and exact coprime pencils in
`conditional_container.md`. The original-to-four-core equivalence on this
chart and the g-only forward maps are independently checked in
`conditional_audit.md` and `regular_reconstruction.md` and their audit files.
Free top-background coordinates do not change the parameter projection.

When the offsets are nonzero, the exact14-by3 necessary linear matrix M
has rank at most two. Its whole rank-drop locus is covered by the following
cases. Here T and A18 are the explicit linear-A polynomials in the named
proofs, and H=7r+z-24.

| Case | Finite parameter projection proof | Independent audit status |
| --- | --- | --- |
| T=0 | `scaled_offset_T_finiteness.md` | `T_finiteness_audit.md` passed |
| T!=0,A18=0 | `scaled_offset_A18_finiteness.md` | `A18_finiteness_audit.md` passed |
| H=0 or r=3 | `content_curve_finiteness.md` | `content_curve_audit.md` passed |
| T*A18*H*(r-3)!=0 | `offT_finiteness.md` | `offT_finiteness_audit.md` passed |

The T proof retains the q=0, leading-coefficient, kernel-chart and rank-one
cases; the A18 proof retains the vanishing A-leading coefficient; the
content-curve proof uses full minors and a finite rank-three T quotient.
Thus the displayed cases introduce no unhandled chart boundary.

For the last case, four explicit Sylvester determinants in(r,z) are
necessary parameter equations. The first has global z-degree379, proved
by `bfree_leading_degree.md`. Their r=5 pencils have gcd1, with that degree
preserved. Their z=1 pencils have gcd a nonzero scalar timesr^6*(r-2)^2.
The K65 degree-preservation argument excludes every positive-z common
curve; the latter gcd confines vertical common curves to already excluded
original guards. Their common zero set on the chart is finite. The exact
row-operation traces divide only factors displayed in this case.

This is a finite union of finite parameter sets, and each scaled pair has
at most two original lifts. Together with the original guard cases, it
proves finiteness for every g!=0.

## Established locations and open enumeration

The constructed component is now completely located and counted. Its exact
rational description, irreducibility and original-source identities are in
`rational_rur.md`. An irreducible degree806 polynomial P(t), t=g^2, and three
explicit derivative-coordinate numerators give all1612 parameter pairs.
`constructed_norm_completeness.md` and its independent audit prove this is
exactly the constructed parameter set. `constructed_background_uniqueness.md`
proves there is exactly one constructed lower background per pair, with a8
free; its independent proof/seed audit has passed.

There are exactly68 real constructed pairs, of which38 are elliptic and30
nonelliptic. The independent native-integer isolation and sign proof is
`rur_real_count_audit.md`; `real_constructed_points.md` lists34 positive-g
representatives and explains the simultaneous sign partners. These facts
replace the earlier weaker Hensel and contraction-box lower bounds.

The entire constructed component is locally nonlinearly rigid at each of its
backgrounds and every finitea8, including moving and ramified arcs, by the
separate quadratic/Galois/product proof. This is a local statement at those
identified backgrounds; it does not exclude additional backgrounds over the
same parameters or establish full nonlinear rigidity at every other point.

The full normalized Gamma11 can still have additional points on the finite
nonzero-offset cases in the table above. Their implicit determinant
containers are explicit and finite but can include parameters with no actual
original resonance. No exact total count or exhaustive point list for full
Gamma11 has been established. See `result.md` for the final scope and retained
cluster requests, and `T_rank3_same_sheet.md` for the completed exact circuit
that could resolve the main remaining branch.
