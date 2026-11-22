Last updated 2026-11-21 20:20 by X40

# X40 working notes

Status: active; reading and structural analysis of the full jet closure before choosing a computation.

The prior-art computations are retained in `prior/` and are CLAIMs at one prime. The initial question is whether retaining eliminated top coordinates makes the full stage-9 variety smooth over a at a crossing sheet. If the full crossing fibre is reduced and has the expected dimension, a local implicit-function argument may answer closure sheetwise without the costly low-projection saturation. Against this route: crossing sheets may be nonreduced or have rank loss; dimension counts alone do not prove smoothness. A small exact finite-field Jacobian check can test it at the specified parameter point.

Parallel reading will inspect (1) the Fuchsian line equations and analytic versus finite implications, and (2) the moving-image limit and its relation to the full affine system. All writes remain in X40. No cluster, network, package installs, or direct git operations.

Next: finish required readings; inspect M25 elimination records to retain polynomial top equations; investigate a full-jet smoothness criterion and a cheap sheetwise test; keep finite-stage closure distinct from contact-compatible line transport.

## Full-jet closure and U11: first notable results

- `cover_check.py` / `runs/cover_check.txt`: at (h,g,s)=(3,5,7), p=65521, the crossing ideal has length536 and a squarefree degree536 eliminant in g2, factor degrees1,4,10,13,81,197,230. Explicit linear-shape verification is being added. One-prime CLAIM. Rational root (k1,h1,k2,g1,g2)=(-5071,-14401,-19003,-31682,-27849).
- `closure_audit.md`, independently hand-reviewed in `closure_review.md`: the full stage9 ideal has at most37 local generators in43 fixed-a variables (18 harmonic pivots plus19 residuals after the T-D syzygy), uniformly near a=0. A smooth dimension6 crossing fibre therefore implies smooth projection to a and bounded formal/analytic continuation of every sheet/top point. Complete conditional proof, unrefereed. This replaces the costly low-projection saturation with a reducedness test.
- `full_jet_arc.py`: at the rational sheet, two choices of all six top coordinates have raw56-row fibre Jacobian rank37 and rank37 including the a column. Bounded arcs solve EVERY raw stage9 T,D coefficient through a^4; original untruncated engine independently checks the arithmetic truncation. Computation passed but output serialization hit a flint integer type; correcting and rerunning to save the arcs. Earlier coefficient-access API error also fixed. Failure logs retained.
- `moving_analysis.md`, `bounded_image.py`, `runs/bounded_image_L10.txt`: the bounded-input image is contained in the intersection of the crossing and saturated-output images. On X39's (2,3,5) stage10 low-four-jet family its rank is5, whereas both other images have rank7; Smith valuations are0,0,0,0,0,1,2. Output saturation hides O/(a)+O/(a^2) torsion. Exact sample/same-engine CLAIM, not an actual stage9 family and not a proof that F5 is a first residue.
- `fuchsian_analysis.md`: analytic (i) can replace only finite (i), retaining (ii-a),(ii-b). Closure catches all finite vanishing orders of a, but a negative fixed-(h,g,s) slice result does not exclude a genuine recentering with moving parameters. Under the definite flux Hessian a1 is nonzero; strict-extremum geometry excludes a identically zero. On h=s,g!=0, a1=g/2, so U10 is not line tangency.

Next: finish saved arc and shape checks; test whether the U11 lattice distinction can be measured on the actual arc without a new costly rational-function campaign; examine special-plane consequences through the smoothness criterion. Ordinary stage9 closure does not impose contact identities and cannot itself decide stage10.
