# M31: the finite statement (AX) exactly over Q

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M31. Your cores are 0-5
(`swarm/sw run M31 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a `timeout`; msolve
never under `ulimit -v`, use an RSS watchdog like `swarm/M27/msrun.sh`). Memory: at most 3 GB per process (four lanes share
a 15 GB machine). Large computations go to the MIT cluster: a standalone job in `swarm/M31/cluster/` (inputs, or generator
commands that run from a clean checkout of branch swarm with python-flint / sympy / Singular / msolve and print
`EXPORTED <file>`), a README (commands, expected answers, what each outcome means) and an ASK line on the bulletin. The
orchestrator submits them (up to 380 GB on ordinary nodes, ~1.5 TB on a few preemptable ones). **The cluster is in
maintenance until about 21:00 US Eastern on 17 Nov**; nothing runs there before then.

Parallel lanes in this round (read their bulletin lines; post at once anything that changes another lane's work):
M32 ((AX) parts (i), (ii-a) by structure: why the strain vanishes at the crossing), M34 (Lemma F at a crossing with
W = 0), M35 (the pressure line system and its Lemma F). M32 attacks the same statement as you from the conceptual side;
you are the exact / computational side. Exchange results, do not duplicate.

## Read

`reports/guide.tex` (the whole guide; Sections 5.5-5.6, 6 and Question 2 of Section 7 are your problem);
`swarm/M27/result.md` and `swarm/M27/theorem.md` in full (Sections 3-4: the parts of (AX), the adapted variables, the
generators, what was decided where); `swarm/M27/cluster/README.md`; `swarm/ORCH/referee_round3.md` sections M25, M27, X34
and the cluster addenda; `swarm/X34/result.md` (how exact Q certificates and parameter lifts were made and verified:
Singular `lift`, python-flint verifiers, the gcd trick); `swarm/ORCH/cluster/JOBS.md` (last 30 rows: the (AX) runs that
ran out of memory, and the ones queued after maintenance). Generators: `swarm/M25/par_pt.py`, `swarm/M25/tower.py`,
`swarm/M27/ax8_lazy.py`, `swarm/M27/ax9_post.py`.

## Where things stand

(AX) at an axis-type point (a = 0, k = 1, parameters (h, g, s), g != 0), real invariant jets of nominal stage 10:
(i) s = 0; (ii-a) then U(x0) = 0 (n_2 = 0); (ii-b) then s'(x0) = 0 and U'(x0) = 0 (s_1 = n_3 = 0). With Lemma F it implies
the elliptic-axis stellarator-symmetric vacuum theorem (guide Theorem 1). Mod p: (ii-b) decided for ALL (h, g) at two
primes (one unknown s_2 left after linear elimination, every condition = s_2 x cofactor; guards g, h, 16h + g, 8h + g,
C3 = 192h^3 - 72h^2 g - 17hg^2 - g, each decided separately). (i) and (ii-a): slices only (34 and 21 points; one exact
point for (i)); every parametric run so far exceeded 64-128 GB in msolve (F4 matrices grow ~3x per degree). At (h, g) = (1, 6)
the stage-10 ideal of (ii) IS the linear ideal of the symmetric jets (reduced, isolated). Nothing is exact over Q except
one point of (i). Queued on the cluster after maintenance: AXP1, AXP2, AXP2b, AXP2h, AXh0, AXm2h, M25's AX (380 GB,
`msolve -m 2000`).

## Task

1. **(ii-b) exactly over Q, both parameters symbolic.** Write a characteristic-0 exporter (M27 result.md Sec. 4, last
   paragraph: evaluate M25's generators over Q(i) at the adapted jets, 1/g0 the only inverse) and cross-check it against
   the mod-p systems. Then prove: the 11 conditions (at most 535 terms, unknowns a_2, a_3, a_4, s_2) force s_2 = 0 for
   all real (h, g) with g != 0, guard loci included. Preferred form: either a hand proof that the cofactors have no
   common zero off explicit loci (the structure "one unknown divides every condition" suggests it), or a Bezout
   identity sum_i c_i f_i = s_2 * P(h, g) (or a power of s_2) over Q[h, g, ...] verified by exact multiplication
   with an independent program (python-flint), plus exact treatment of the loci P = 0. This is the first item of the
   guide's Question 2 and should be within reach locally.
2. **Map (i) and (ii-a) over C at random parameters.** HomotopyContinuation.jl (Julia 1.12, installed) is light on
   memory: solve the reduced (i) / (ii-a) systems at random complex (h, g, s), with monodromy or a total-degree /
   polyhedral start system, and classify the solution components (positive-dimensional ones by witness sets or by
   adding random linear slices). Question: over C, is the symmetric linear component the ONLY component, or are there
   others (complex exceptional components, components that live only on a parameter locus)? If the symmetric component
   is the only one at random parameters, (i) and (ii-a) hold over C on a Zariski-open set, and the exact problem becomes
   "find the exceptional parameter locus and check it has no real points". If not, describe the extra components and
   whether they have real points with s != 0 (a real point would be a counterexample candidate to (AX): first-order
   finding, verify exactly and push to higher stages). HC results are evidence, not proofs; say so.
3. **Exact results on (i) / (ii-a) beyond slices.** Using what 2 shows, aim for the smallest exact statement that is
   already a theorem: (AX) over Q on an OPEN set of axis parameters (guide Sec. 6.4: this gives Theorem 1 for an open
   class of fields), or on one-parameter lines with a parameter certificate and the gcd trick (as X34 did for B(9)), or
   a local statement "the symmetric component is reduced and isolated for all parameters off an explicit discriminant"
   (an exact Jacobian rank over Q(h, g, s)), combined with whatever excludes other components. Think carefully about
   which combination of local and global statements yields a real theorem (properness, constructible sets,
   specialisation of Groebner bases over Q(h, g, s)); write the logic down in theorem.md before computing.
4. **Better formulations for the cluster.** If a reformulation (other variable order, fraction-free elimination by
   levels with guards recorded, weights / homogeneity, splitting by the factors of the cofactors, adding known radical
   members first as M27 did) makes (i) or (ii-a) with free parameters fit in 380 GB or 1.5 TB, prepare it as a cluster
   job with a README and an ASK. Measure the F4 growth on a one-parameter line locally first; say what you expect.

Whatever is decided only mod p is a CLAIM; a Q certificate verified by exact multiplication, or a hand proof, is needed
for LEMMA. Final: `swarm/M31/result.md` (each claim with its evidence level), `swarm/M31/theorem.md` (statements and
proofs), `swarm/M31/NOTES.md` (status line at top). Jets are not fields: say so where it matters.
