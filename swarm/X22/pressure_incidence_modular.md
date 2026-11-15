# Higher-stage pressure incidence: the axial screw direction survives through 14

Evidence: **CLAIM / exact arithmetic modulo two primes**, 32003 and 32009.
This is a bounded finite-jet calculation; it supplies neither characteristic-zero
upper rank bounds nor an actual spatial mode-preserving family. No process remains
running. The requested bounded test stops at stage 14.

The background is X20's translation pressure seed with mu=1. Let J be the
Jacobian of the cleared polynomial equations and TN the zero-normalized-strain
subspace of ker J. Choose the unique extra kernel direction e modulo TN.
The infinitesimal symmetric-background incidence is

    I = {t in TN : H(e,t) belongs to im J}.

The calculation projects I onto the gradient at the base point of the normalized
Killing witness. At the translation background that gradient is zero. Therefore
its linearization can be obtained by differentiating its polynomial numerator:
changes of the nonzero normalizing denominator only rescale the answer.

`pressure_modular_ad.py` is an X22-owned copy of X20's independently derived
second-order AD, extended with the full nonsymmetrized gradient numerator.
`pressure_incidence_modular.py` uses modular nullspaces and an exact quotient of
[J,H(e,TN)] to compute I. It checks the seed and kernel residuals, and verifies
that the resulting gradient matrices are skew at the translation seed.

| Stage | rank J | dim TN | mixed rank | dim I | gradient projection rank |
|---|---:|---:|---:|---:|---:|
| 11 | 1173 | 68 | 22 | 46 | 1 |
| 12 | 1495 | 73 | 25 | 48 | 1 |
| 13 | 1870 | 78 | 28 | 50 | 1 |
| 14 | 2302 | 83 | 31 | 52 | 1 |

Stage 11 at p=32003 reproduces the root's independent exact-Q computation.
Stages 12,13,14 give identical rank data at both primes. In every case only the
xy skew entry survives: the projected rotation vector is parallel to the
background translation axis. Hence the axial screw direction has not disappeared
at any stage tested. There is no observed finite-stage obstruction through 14.

This does not prove all-order persistence, and finite-field consistency is not
silently promoted to rational or analytic consistency. In particular it does
not refute an all-order obstruction that first appears at a higher stage. It
does show that restricted analytic continuation ansatzes should not be treated
as a general first-continuation exclusion on the evidence available here.

Reproduction, sequentially and with outputs redirected inside X22:

    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X22 swarm/X22/pressure_incidence_modular.py --level 12 --primes 32003,32009
    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X22 swarm/X22/pressure_incidence_modular.py --level 13 --primes 32003,32009
    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X22 swarm/X22/pressure_incidence_modular.py --level 14 --primes 32003,32009

Artifacts: `runs/pressure_incidence_modular_translation_L{11,12,13,14}.{json,txt}`.
JSON records include exact skew projections, seed/kernel checks, and SHA256 hashes
of the assembled Jacobian and mixed matrices. Stage-14 runs took under seven
seconds per prime and stayed within the specified 4 GB limit.
