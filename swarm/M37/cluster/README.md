# M37 cluster job BS10: (AXG_10) over a base point of the second-jet space, velocity symbolic (exact, mod p)

Why. M36 has shown that (AXG'_9) is false: besides the invariant family there is a second real 3-dimensional family Y'
of stage-9 jets with strain at axis-type points (W != 0), over a 3-dimensional set V' of second jets of high degree.
Slices with a FIXED second jet (M32's jobs G9*, G10*, I9, I10) cannot see Y': a rational second jet is not on V'. In the
invariant coordinates of `swarm/M37/theorem.md` (Lemma H) the second jet is (c; z, z'): a BASE point (x, y, t) =
(P + u11, T + u12, T + u21) (z = x + i y the conformal structure, det Q = -y t - x^2, W0 = -4 y) and a velocity. Y' is finite
over the base: a multivalued vector field. So a slice with the base point fixed and the velocity (q11, Tt) = (u11, T)
SYMBOLIC meets Y' (and every other component that is finite over the base) in finitely many points, and for x != 0 it
contains no invariant jet (those have P = u11 = 0, i.e. x = 0). M36 found 3 real jets of Y' over one base point
numerically (M36/e8_base.py); none extends to stage 10.

The job: over a rational base point, with the two guards below, the stage-10 system should be the UNIT IDEAL. That is
(AXG_10) for ALL second jets over that base point (a 2-parameter family), all components at once, over the algebraic
closure of F_p. The stage-9 system over the same base point should be zero-dimensional and NOT unit; its number of
solutions is the degree of the stage-9 variety over the base (not known).

Guards. W0 = -4y != 0 and x != 0 are built into the slice. Jets with S(0) = 0 lie over the single velocity
(q11, Tt) = (0, (y+t)/2) and DO extend (e.g. jets of helically symmetric fields), so the strain must be saturated away:
two runs, `--sat q11` (adds 1 - zz*q11: jets with u11 != 0) and `--sat s2` (adds 1 - zz*(2 Tt - y - t): jets with
s2 != 0). Together they cover S(0) != 0.

All commands from the repository root of a clean checkout of branch `swarm`; python3 with numpy and python-flint (as for
M32's jobs: the exporter is a modified copy of M32's gx7_export_sym.py and imports swarm/M21/gen21.py, lib21.py and
swarm/M16/vj.py by path); msolve NOT under `ulimit -v`. Coefficients are reduced mod p and written first in every
monomial; no parentheses.

    # base point B = "x y t" (integers, x != 0, y != 0), prime p, e.g. B = "1 2 -3" (elliptic: det Q = 5), p = 65521
    python3 swarm/M37/gb1_export_base.py $B --p $p --L 10 --tag bs_$TAG      # see "Sizes" below
    python3 swarm/M37/gb2_reduce.py bs_$TAG --maxstage 10 --sat q11           # writes swarm/M37/runs/bs_${TAG}_red10_satq11.ms
    python3 swarm/M37/gb2_reduce.py bs_$TAG --maxstage 10 --sat s2            # writes ..._red10_sats2.ms
    python3 swarm/M37/gb2_reduce.py bs_$TAG --maxstage 9  --sat q11           # stage 9: expected NOT unit, zero-dimensional
    msolve -g 2 -t 32 -f swarm/M37/runs/bs_${TAG}_red10_satq11.ms -o swarm/M37/runs/bs_${TAG}_red10_satq11.ms.out

| Job | base point (x, y, t) | type | stage | guard | primes | Expected |
|---|---|---|---|---|---|---|
| BS10a | 1, 2, -3 | elliptic (det Q = 5) | 10 | q11, then s2 | 65521, 32003 | `[1]` both |
| BS10b | 1, 2, 1 | hyperbolic (det Q = -3) | 10 | q11, then s2 | 65521 | `[1]` both |
| BS9a | 1, 2, -3 | elliptic | 9 | q11 | 65521 | NOT unit, dimension 0; please report the number of solutions (msolve without `-g 2`, or `-g 2` and the size of the staircase) |
| BS10c | 2, -1, 3 | elliptic (det Q = -1*... see below) | 10 | q11, s2 | 65521 | `[1]` |

(For BS10c: det Q = -y t - x^2 = 3 - 4 = -1: hyperbolic; replace by (1, -1, 3): det Q = 3 - 1 = 2, elliptic, W0 = 4.)

Meaning of the outcomes.
- BS10* = `[1]` (both guards): no stage-10 jet with strain over ANY second jet with that base point, over the algebraic
  closure of F_p: (AXG_10) on a 2-parameter slice that contains points of Y' (CLAIM, mod p).
- BS10* NOT unit: stage-10 jets with strain exist over that base point: please send dimension and degree; the same
  slice at stage 11 (`--L 11`, if the exporter is feasible) is then the next job. This would be a first-order finding.
- BS9a: the degree of the stage-9 variety over the base (Y' and whatever else is finite over the base).

Sizes: see the section "Local experience" at the end (filled in by M37 after the local generator runs).
