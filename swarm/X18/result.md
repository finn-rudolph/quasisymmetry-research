# X18 result: local MHS rigidity near regular symmetric equilibria on U

**Lane complete; mission outcome (a) established.** All runs and delegated
computations ended. There is no FOUND and no global nonexistence theorem.

The setting is M19's full Cartesian one-system with free profiles C(p),D(p),
regular pressure dp(0)!=0, C(0)!=0, and
U={G(0)!=0, dF(0) wedge dG(0)!=0}, F=|B|^2, G=B.grad F.

## Established and evidence level

1. **LEMMA, complete hand proof:** the full symmetric stage-m germ image
   has dimension **4m+5**. Magnetic symmetry on U means u=a(p)K, where K is
   Killing; pressure-normalized u need not itself be Killing. The strict
   u-Killing subfamily has dimension 3m+6. Parametrization, immersion and
   analytic extension sections: `symmetric_geometry.md`.

2. **LEMMA, complete hand proof:** at every such symmetric second jet,
   including nonzero flux-scaling strain, the MHS transfer has rank **L-3**.
   The exact family N_L of stage-L solutions with symmetric (L-2)-projection
   has dimension **5L+13**, with fiber dimension L+16. This proves the
   characteristic-zero Jacobian upper bound. `tail_geometry.md`.

3. **LEMMA, complete proof plus exact Q ranks:** if

       rank J_L=n_L-(5L+13),

   every nearby stage-L solution has symmetric (L-2)-projection. Every
   actual smooth or formal solution germ in this neighborhood is therefore
   Euclidean-symmetric. For the germ conclusion normalize K=u/a(p) with
   a'/a=(C'-D)/C. Stage **9 is the first possible stage** for this rank
   criterion, by the proved universal syzygy bound. Main statement and
   proof: `theorem.md`; smooth/formal details: `germ_rigidity.md`.

4. **Exact over Q:** the criterion holds at four rational seeds on U:
   rotation, two nonzero-pitch screws, and a flux-scaled translation with
   nonzero witness strain. At stages 9,10,11 the ranks are respectively
   **673,901,1174**, with kernel dimensions **58,63,68**. Each rank has a
   nonzero minor at two primes; the written family provides the matching
   real upper bound. These are exact rational ranks, not numerical estimates
   or modular-only upper-bound guesses.

5. **LEMMA, exact dimension consequence:** at these seeds the full genuine
   stage10/11 condition derivatives have rank **12/13**. Their normal
   kernels have dimension five and consist of highest-level tails. The
   older directions contribute five here; M19's generic nonsymmetric
   seven-direction count does not apply to this symmetric locus. These
   tails do not supply a nonsymmetric low jet or an all-orders branch.

6. **LEMMA, exact analytic example:** with psi=e^x+2e^y,

       B=(-2e^y,e^x,1), p=(9-psi^2)/2,
       C(p)=-sqrt(9-2p), D=0, u=-psi partial_z,

   the full one-system holds, G(0)=4 and grad F cross grad G=(0,0,24),
   but S_u(0)!=0. This corrects the brief's unqualified identification of
   magnetic symmetry with a Killing pressure witness; it has translation
   symmetry and is not a FOUND. `seed_geometry.md` proves this and the
   axisymmetric/helical seed formulas exactly.

## Reproducible files and audits

- `seeds.py`, `seed_geometry.md`: exact analytic fields and rational Taylor
  coefficients; all equations and regularity guards checked.
- `linearize.py`, `certify_ranks.py`: exact modular Jacobians, independent
  dual-number derivatives, selected nonzero minors and affine-column checks.
- `runs/rank_certificates.{json,txt}` and
  `runs/scaled_rank_certificates.{json,txt}`: all 42 saved certificates,
  including the 24 proving the stage9-11 table. Minor indices, residues,
  hashes, parameters and guards are retained.
- `check_transfer.py`, `runs/transfer_check.{json,txt}`: 16 exact modular
  controls of the written transfer formula, every symbol column, zero and
  nonzero flux-scaling strain, two primes. All passed.
- `audit.py`, `runs/final_audit.{json,txt}`: all 42 minors replayed; two
  independent full Jacobians checked column by column (1462 columns).
  All passed; every artifact is below 2 MB.
- `proof_audit.md`: separate independent mathematical review, with no
  substantive gap or correction found.

Reproduction commands and exact arithmetic bounds are in `theorem.md`.
Only X18 research files were written; git and bulletin operations used
`swarm/sw`. No package installation or network was used.

## What remains open

The theorem covers the ambient neighborhoods of symmetric points satisfying
the explicit rank criterion. The exceptional locus is exactly the common
zero set of all minors of size n_L-(5L+13); it is proper at L9, but is not
classified or proved empty. Relevant all-orders exceptions must fail the
criterion at every L. Rank failure alone does not imply a nonlinear branch.

The strata C0=0, dp0=0, G0=0 and invariant rank one are outside the stated
hypotheses. Far-from-symmetry germs on U and the global nested-torus problem
remain open. Finite jets are not fields. The requested near-regular-symmetry
MHS result is complete; an exceptional-stratum classification is a separate
next problem, not an unfinished rank certification in this lane.
