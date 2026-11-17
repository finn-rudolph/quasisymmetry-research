# M36: the general vacuum case at an axis point, as a question about the components of one variety

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M36. Your cores are 6-9
(`swarm/sw run M36 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-9` and a `timeout`; msolve
never under `ulimit -v`, use an RSS watchdog like `swarm/M27/msrun.sh`). **Memory: at most 3 GB per process, one heavy
process at a time** (four lanes share a 15 GB machine; the machine nearly ran out of memory this morning). Large
computations go to the MIT cluster: a standalone job in `swarm/M36/cluster/` with a README (commands from a clean
checkout of branch swarm, expected answers, what each outcome means) and an ASK line on the bulletin; the orchestrator
submits it (32-64 cores, up to 380 GB). The cluster is in maintenance until about 21:00 US Eastern on 17 Nov; jobs queue
until then.

Other lanes now: M31 ((AX) exactly over Q: the stellarator-symmetric statement; it works on properness / slices of
(AX)(i)), M34 (degenerate axis), M35 (pressure; paused until its cluster results arrive). M32 (which found what you build
on) has ended; its referee report will be posted in `swarm/ORCH/referee_round3.md`.

## Read

`reports/guide.tex` (Sections 2.4, 4, 5, 6.2-6.5); `swarm/M32/result.md`, `theorem.md` (all: axis lemma, near-axis
dictionary, Theorem G, the statements (AXG_L), (AXG'_L), re-centring Lemma 5, (TR_9)), `swarm/M32/NOTES.md`,
`swarm/M32/cluster/README.md` (the slices G9a-e, I9, I10 queued on the cluster: jobs 29430041-49), and the exporters
`swarm/M32/gx1_export.py` (copy of M21's exporter, model A63, axis-type second jets, numeric second jet),
`gx2_reduce.py`, `gx7_export_sym.py` (parity-adapted kernels). For background on the exporter: `swarm/M21/result.md`.
M31's latest findings on (AX)(i) (stage 9 is zero-dimensional of degree 536 over generic (h, g, s); points at infinity
over the hypersurfaces h = s, 2h + s = 0): `swarm/M31/NOTES.md`.

## The question

M32's Theorem G (implication, being refereed): if (AXG'_L) holds for some L, no vacuum field with a normalised witness
has a closed elliptic axis, without stellarator symmetry. (AXG'_9): every real stage-9 jet at an axis-type point
(u(0) x B(0) = 0, kappa = 1; second jet (P, T, u11, u12, u21)) with W(0) != 0 has S(0) = 0, or P = u11 = 0 (second jet
of stellarator-symmetric type). After M32's constant-pivot elimination there are 9 unknowns and 11 equations of stage 9
over each second jet, so in the 14-dimensional total space (5 parameters + 9 unknowns) every irreducible component of
the stage-9 variety Y has dimension at least 3 (Krull), and the invariant jets (535 per fibre over the 3-dimensional
symmetric-type locus) already form a 3-dimensional family. Random slices with the parameters FIXED see only
components whose image in parameter space is dense; they cannot exclude a component lying over a proper subvariety of
the parameter space. That is the gap.

**Concrete AG question:** determine the irreducible components of Y (with the guards W0 != 0, S != 0 saturated away), and
decide whether every one of them lies in {P = u11 = 0}. If yes over C, (AXG'_9) holds; if not, describe the other
components and decide whether they have real points (then reality / positivity must enter, guide Sec. 6.2).

## Suggested route (the orchestrator's; refine or replace it)

1. **Symbolic second jet.** Build Y with the five parameters as variables (M32's next step: in `gx7_export_sym.py` only the
   level <= 2 constants depend on the second jet), over Q or mod p, with the elimination pivots that become parameter
   polynomials recorded as guards. Cross-check against M32's numeric slices (same reduced systems after substitution).
2. **Witness sets by slicing in the TOTAL space.** Intersect Y with k random affine hyperplanes of the 14-dimensional
   space (not with parameter-fixing equations). k = 4: expected empty (no component of dimension >= 4). k = 3: a
   zero-dimensional system whose points are generic points of EVERY 3-dimensional component. Then test whether P and
   u11 vanish at all of them (radical membership, or msolve's parametrisation and an explicit check), and count the
   points: compare with the degree of the closure of the invariant family (computable separately, on the invariant
   locus). Exact mod p with msolve; numerically with HomotopyContinuation.jl (monodromy over moving slices, numerical
   irreducible decomposition) as a cross-check. Write down precisely what "random" buys (Schwartz-Zippel, points at
   infinity, components inside the guard loci) so the conclusion is a correctly stated CLAIM.
3. **If extra components appear:** their dimension, degree, image in parameter space, a generic point, and whether they
   contain real points with W0 != 0 and S != 0 (critical-point / real root methods on a low-dimensional image; a sum of
   squares if they are complex-only, as the known exceptions are). A real point would be a first-order finding: verify it
   exactly and push it to stage 10.
4. **Then stage 10**, the same way, if stage 9 leaves anything.

The orchestrator's view of why this angle (17 Nov): general AG theory cannot by itself prove these statements (the
systems are maximally non-generic and partly false over C; certificates are the bottleneck), but this is a place where
an AG reformulation changes the computation: generic linear sections in the total space replace the parametric
elimination that ran out of memory, at the price of probabilistic genericity. If you find that the reformulation does not
pay (e.g. the zero-dimensional section has a degree beyond reach), say so with numbers, and say what would.

Whatever is decided only mod p or numerically is a CLAIM; a hand proof or an exact identity verified independently is
needed for LEMMA. Final: `swarm/M36/result.md` (each claim with its evidence level), `swarm/M36/theorem.md` (statements and
proofs), `swarm/M36/NOTES.md` (status line at top). Jets are not fields: say so where it matters.
