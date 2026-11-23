Last updated 2026-11-23 01:10 by the prior-art checker of M74 (Claude Opus 5.5)

# M74: no lane; the question is answered by the prior-art check

**Status: not to be launched.** The question agreed for M74 was R10 IDEAS I42: the odd stage-10 block of M40's
engine, reduced by M70's staircase. Either it is square again, or a jet-independent row isolates (dP, du11) and gives
(AX)(i) at stage 11 on h g s != 0 by an identity. `PRIOR_ART.md` answers it (exact mod p, one engine, CLAIM):
- the block is overdetermined by nine rows (M66's nine odd functionals, eed8cb38). After 22 + 7 monomial pivots
  (integer x h^a s^b) a 15 x 6 core is left on (o3_0, o3_2, o3_3, o4_2 | Pp, q11), and every row sees all six columns;
- no constant (jet-independent) combination of the core rows kills the C columns, and explicit points of the
  coordinate space have v in Pi10 (verified on the unreduced 44 x 39 matrix). So no identity of this kind exists, and
  the kill criterion of I42 is met;
- Pi10 ⊂ Pi9. Over E_T, "v in Pi10" is a 9 x 2 affine system in the free coordinates (e7_4, e8_6): 7 conditions on a
  curve. It is inconsistent at both known E_T jets (mod 43, 53).

No brief is written around the identity question. A structural lane on "why nine" would re-derive M66's count.

## The one remainder (an add-on to I44, not a lane)

If I44 (one plane section of E_T, gated on M70/ET_PLANES P31) is briefed, or ET_PLANES' answer gets its
cluster-result check, add this step at every E_T point of the section:
- the even stage-10 affine system of M63 (`Slice.system`: A_free f + A_9 e9 + b, cokernel F1..F5);
- the odd stage-10 system of `swarm/M74/prior/odd10_ET.py`: w from the six stage-8/9 core rows, then the nine
  stage-10 core rows at (w, v), affine in the free coordinates;
- record the consistency of each system separately and of both jointly.
An invariant stage-11 jet over the point needs both systems consistent for one common value of the free coordinates.
The joint system is consistent or not by linear algebra, and it gives the stage-11 back-up of the stage-10 decision
on the same section. Expected: the odd system is inconsistent at every point (7 conditions on a curve; heuristic).

Cost and prerequisites. `odd10_ET.py` handles F_p-rational jets at an F_p-rational slice only. A plane section has
points over extension fields with (g, s) not in F_p. It therefore needs the symbolic core
(`odd10_staircase.py p sym`, 300 s, < 3 GB at a 26-bit prime) evaluated in the orbit's field. M40's engine is run at
primes below 2^26 (its numpy int64 matrix products); for P31's prime 2^31 - 1 the core would come from a CRT lift to Q of the stage-10 odd rows, as M56/M70 did for stage 9 (`swarm/M70/qmodel.py`), or from a 26-bit
prime section. If it is run separately: kind target (pipeline), model Opus at maximum effort, cores 4-7, 3 GB per
process, local, a few hours; standards of `rules/COMMON.md` (a second prime or a second engine before anything
changes a fact).

Required reading for that step: `PRIOR_ART.md` (all), facts dd5bb762, e5f61417, f306189d, 29d8475f, c437be02;
`swarm/M73/PRIOR_ART.md`; `swarm/M70/cluster/README.md` (ET_PLANES).
