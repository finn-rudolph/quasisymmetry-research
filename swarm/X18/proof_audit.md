# X18 independent proof audit

Audit scope: `theorem.md`, `symmetric_geometry.md`, `tail_geometry.md`,
`germ_rigidity.md`, `seed_geometry.md`, and the transfer-check script and
saved output. This audit did not rerun rank certificates; their independent
artifact and determinant audit is performed separately by the root agent.

**Result: no substantive mathematical correction required.**

1. The full symmetric locus must retain u=a(p)K. Its dimension 4m+5,
   the strict Killing-witness dimension 3m+6, and the profile cutoff counts
   agree. Recovery of the affine K from u1 and dp0, then of a,P,psi,I,
   establishes an actual embedded image and removes possible scaling
   redundancy. The analytic extension section is valid also near
   translations and rotations with K0!=0.
2. I independently expanded every term of transfer equations (5)-(10).
   The delta terms cancel because (A u0)_2=U23; the flux-scaling strain
   contribution vanishes because (u0.grad)b3=0. The final w and the
   gamma/delta coefficients agree. The image is exactly the B0-invariant
   homogeneous space and has rank L-3. The sixteen saved modular controls
   test all symbol columns and agree with this hand calculation.
3. The exact two-level fiber has dimension 9+(L+7)=L+16, giving
   dim N_L=5L+13. This is an actual affine construction over symmetric
   lower data, so its tangent supplies the required characteristic-zero
   rank upper bound. The equal-dimension implicit-function argument is
   valid and does not mistake tangent rigidity for nonlinear rigidity.
4. The equations/columns/rank/nullity table is arithmetically consistent:
   at L=9,10,11 the nullities are 58,63,68 and Sym dimensions 41,45,49.
   The obstruction derivative ranks are 12,13, with normal kernel five.
   Nine penultimate directions modulo four symmetric extension directions
   gives these five exact tails; it does not produce a lower nonsymmetric
   jet or an all-orders field.
5. The earliest-stage argument is universal, not a sampled-rank inference.
   The triangular independent linearized divergence syzygies total
   binom(L,3). Equivalently the exact symbol/cokernel recurrence gives
   lower nullities 51,55,55 at L=6,7,8, exceeding 43,48,53. Hence none of
   those stages can meet the stated criterion; the certified stage 9 is
   the first allowed one.
6. The intrinsic tensor H and the profile integrating factor yield one
   consistent affine K on a spatial neighborhood. The pressure/profile
   recentering is necessary and correctly included. C0!=0 makes beta
   regular. The formal argument uses an analytic local ideal identity,
   whose composition with a formally translated jet is well-defined; it
   does not presume convergence of the formal magnetic field.
7. The exceptional-set language is appropriately restricted: properness
   follows from certified points, while density is claimed only on each
   connected analytic symmetric component containing such a point.
   Failure of all rank criteria is left open and is not called flexibility.
8. The analytic seed formulas prove exact field solutions independently
   of modular checks. They have pressure and nonzero C. The scaled
   translation example correctly demonstrates nonzero witness strain on
   U despite magnetic symmetry. All examples have Euclidean symmetry
   and are explicitly excluded from FOUND status.

No computation was launched for this audit. The root agent should retain
its separate check of stored minor indices, residues, hashes and outputs;
this written audit is not a replacement for that certificate audit.
