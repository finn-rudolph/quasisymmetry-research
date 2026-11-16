# X30 target completed

**LEMMA (computer-assisted exact characteristic-zero proof).** For each
n=3,4, all three saved eta=+/-1 nonzero-curvature charts are unit ideals
over Q: generic x*w*(w-1)!=0 and boundaries w=0, w=1 with x!=0.
Every source reduction and all six certificates have been independently
replayed. No process remains active.

- Generic: four exact p-resultants; three integer Sylvester determinants
  in x, each with an exact rational Toeplitz-kernel degree certificate;
  degree-preserving modular resultant identities and coprimality. The
  proof is characteristic zero, not a two-prime heuristic.
- Boundaries: literal Q Bezout identities. w=0 uses 1563 multiplier terms
  per mode; w=1 uses 4016. Exact independent multiplication verifies all.
- Written proof, guards and physical hypotheses: `theorem.md`.
- Complete replay: `bash swarm/X34/x30/reproduce.sh` from repository root.
- Certificate files: `x30/runs/resume_modes_eta1_n*`, plus the chunked w=1
  manifests and multipliers `swarm/X34/runs/x30_n{3,4}_w1*`.
- Logs: `x30/runs/source_audit{3,4}.txt`, `verify{3,4}.txt`,
  `boundary_source_audit{3,4}{0,1}.txt`, `boundary_verify.txt`.

Together with X30's already accepted pure-torsion result, this excludes
all nonzero **pure** n=3 or n=4 first axis variations about the unit
circular base at eta=+/-1, sigma0=0, real nu!=0, stellarator symmetry,
particular beta branch through radial degree3, at quadratic order in
axis amplitude in the retained finite formal P5 system. Scalar profiles
and doubled second-order axis corrections remain free. This does not
prove a general field nonexistence theorem and leaves mixed modes,
other eta, asymmetric and resonant branches open.

The first w=1 output attempt hit the intentional per-file cap after its
lift completed. Partial files were removed; the chunked rerun succeeded
and its exact identity was independently verified. No mathematical
conclusion relies on the failed output attempt.
