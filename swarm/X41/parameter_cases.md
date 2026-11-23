Last updated 2026-11-22 22:58 by X41 (Codex)

# Current all-parameter case table

This is an active-work scope ledger, not a final result. Here Gamma11 is the
projection of the ORIGINAL normalized incidence J11*v=0,v_s0=1. It is not the
projection of arbitrary homogeneous kernels: at h=0 a homogeneous tail kernel
exists universally and is irrelevant to this normalization. All statements
below are over Qbar unless a finite field or the reals are explicitly named.

The FULL normalized Gamma11 is now proved finite for EVERYg!=0 by the
independently checked exhaustive case cover in `gamma11_finite.md`. Complete
point location and stage10 specialization remain active work.

Put D=h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h). On h!=0 use
r=g/h,z=1/h^2,A=a2/h^3,B=a3/h^5. K denotes the explicit691-term polynomial
from `scaled_offset_necessity.md`, not an additional parameter-only guard.

| Parameter/background case | Full original normalized stage11 status | Evidence and next gate |
|---|---|---|
| g=0 | Outside the requested AX domain | No exclusion claimed |
| h=0,g!=0 | EMPTY | Complete independent exact rank, coverage, W22 and W47 properness chain; `hzero_independent_audit.md` |
| D!=0 and K!=0 | Full incidence equals the constructed four-core family, times freea8 | Three explicit linear-offset identities and parameter-unit reconstruction; `scaled_offset_short_audit.md` |
| D!=0 and K=0, with zero offsets | Constructed family; its parameter projection is finite | Global g-only forward maps and finite-container proof; `regular_reconstruction.md`, `conditional_container.md` |
| D!=0, nonzero offsets, T=0 | FULL parameter projection finite; exact locations OPEN | Independent full chart/curve/infinity proof, `T_finiteness_audit.md`; actual44-row point-location cluster request prepared |
| D!=0, nonzero offsets, A18=0,T!=0 | FULL parameter projection finite; exact locations OPEN | Four implicit resultant quotients, independently checked in `A18_finiteness_audit.md` |
| D!=0, r=3 or7r+z-24=0 | FULL parameter projection finite; exact locations OPEN | FiniteO background algebras, exact closed length3 and T quotient, independently checked in `content_curve_audit.md` |
| D!=0, K=0, nonzero offsets, outside all preceding cases | FULL parameter projection finite; exact locations OPEN | Original row traces, globaldegree379 and8 complete resultant pencils independently checked in `offT_finiteness_audit.md` |
| h!=0,g/h=-16,-8,8 | EMPTY | All original-source finite/proper models and finalQ forcing identities checked in `guard_boundary_audit.md` |
| h!=0,g=2h | EMPTY | Separate original four-offset model, all branch cases and finalQ forcing identity checked in `guard_boundary_audit.md` |

The constructed family itself has finite parameter projection for every g!=0.
Its exceptional lines h=0, g=2h and g=-6h are empty at stage11 by separate exact
proofs. The last line is inside D!=0 and therefore needs no extra full-system
case beyond the K cases in the table. The linear-ratio lines -16,-8,8 are also
empty for the constructed family. None of these constructed-line exclusions
has been silently promoted to a full original-line exclusion.

## Located points and what is still uncounted

At least1,612 distinct parameter pairs belong to the full Gamma11. This is a
characteristic-zero theorem from the independently replayed squarefree806
sign-quotient RUR, source/Jacobian checks and Hensel lifting, not merely a modular
count. Every lifted background lies on D*K!=0, and its local full normalized
incidence germ is a smooth freea8-line. See `parameter_lifts.md` and
`modular_chart_audit.md`.

The constructed parameter count is at most2628, by the independently checked
weighted finite-cover Bezout bound in `constructed_degree_bound.md`. This does
not bound unresolved full extra components.

The finite-field coordinate polynomials at65521/65519 are explicit. Simultaneous
p-adic coordinates at65521 are checked through p^128. Exact rational RUR
reconstruction and total characteristic-zero degree remain open. The1,612 lower
bound does not imply that the full Gamma11 has exactly1,612 points, or that
any of those points is real. Full finiteness has its separate proof. Independently checked rational
contraction boxes now locate TEN real parameter pairs, FOUR elliptic:
`real_gamma_points.md`. No identification with the806p-adic sign orbits is
asserted, so this is not an addition to the1,612 count. A local incidence statement at one background
does not rule out a different background over the same parameter pair.

## Stage10 over the parameters

| Constructed stage10 case | Exact description |
|---|---|
| g(6h+g)(2h-g)!=0 | F=G=0 is finite locally free of rank9 over the guarded parameter ring; no E41 graph guard needed |
| g=-6h,h!=0, Delta_minus6!=0 | Finite flat rank8 |
| g=-6h,h!=0, Delta_minus6=0 | Length7; four parameter values, with two sheets escaping in a square-root scale |
| g=2h,h!=0 | Finite flat rank8 |
| h=0,g!=0 | Included in the rank9 case; free top-background transport and homogeneous normal-tail freedom must be distinguished |

Here Delta_minus6=314876h^4+9833h^2-207. See `parameter_structure.md`,
`guard_minus6.md`, `guard_ratio2.md` and `guard_escape.md`. The stage9 cubic is
generically an elliptic curve; the stage10 divisor has poles5P+4Q and nine zeros
whose group-law sum is4Q (`resonance_curve.md`). Generic arithmetic and geometric
monodromy of the nonic is S9 (`nonic_motion.md`). Over the real rank9 base,
odd finite length forces at least one real constructed background. The rank8
minus6 line can have no real background, as exact examples show.

The equality of this construction with FULL Sigma10 over all parameters is
still open. The long unconditional Q(h,g) certificate run and its cluster
counterparts address that gap. The stage10-only cubic offset module now gives
six linear consequences; its maximal minors retain a nonunit factor T times
another polynomial. A finite-flat theorem for the constructed component is
not used as a theorem about all normalized resonances.

## Remaining work, not stopping criteria

1. Resolve the full nonzero-offset rank-drop locus, including its lower-rank
   charts, and the four original guard lines.
2. Obtain exact characteristic-zero point coordinates and an upper bound or
   reverse inclusion establishing completeness of the finite constructed set.
3. Establish full stage10 low-normal necessity and handle every parameter
   denominator arising in that proof.
4. Determine real/elliptic points and higher-order behavior where new actual
   resonances are found. The existing nonlinear rigidity results concern an
   open neighborhood of the nine(1,6) stage10 backgrounds and the previously
   checked37-adic stage11 point; they are not a global nonlinear theorem.

Resource interruptions do not decide any row of this table. Main local and
cluster runs, their exact settings and current statuses are recorded in
`NOTES.md`, `cluster/README.md` and the authoritative output of
`swarm/sw jobs X41`.
