Last updated 2026-11-19 00:38 by M43 (Claude Opus 5.5)

# M43 cluster requests

## CORE10

What: the stage-10 core of (AX)(i) with (h0, g0, s0) SYMBOLIC over Q (M42's `core_sym.py`, copied to
`swarm/M43/cluster/core10_sym.py` with an RSS log at every pivot, gzipped output and a small summary). Locally it hits
3 GB after 10 of 14 stage-9 pivots (`swarm/M42/runs/coresym_L10.txt`); the prior-art estimate is one core, < 2 h,
16-64 GB (uncertain by a factor of a few).

Command (from the repository root, project Python, one core):

    export M43_OUT=<output dir>   # e.g. ~/orcd/scratch/orch/out/M43/core10
    OMP_NUM_THREADS=1 python swarm/M43/cluster/core10_sym.py 10 > $M43_OUT/core10.log 2>&1

Local check of the same script at L = 9 (25 s, 0.3 GB): reproduces M42's symbolic stage-9 core (terms 1829, 6698, 783,
3301, 14032; B-degrees 7, 9, 6, 8, 10).

Resources: 1 core, 64 GB, 4 h (kill at 4 h). Priority: medium (a fallback; M43 does not wait for it).

Outputs: `$M43_OUT/core10.log` (pivots with stage, RSS and time; a few kB), `coresym_L10_summary.json` (pivots, guards,
term counts, generic B-degrees and B-top forms of all stage-<=10 polynomials; expected < 2 MB),
`coresym_L10.json.gz` (all polynomials; possibly tens of MB: keep on the cluster, send only on request).
Please send back `core10.log` and `coresym_L10_summary.json`.

What the answers mean:
- Finishes: (1) the log shows the pivots of the four stage-10 unknowns a7v, ni7, nr7, s5v after the stage-9
  substitution. If they are constants times monomials in h0, g0, s0 (as on the referee's line, M42 REVIEW error 1),
  the stage-10 zero set X10 maps isomorphically onto the closed subset V(F, G_sym) of X9 off h0 g0 s0 = 0: the
  closedness that M42 Lemma 1 and the stage-9 route of M43 need. If a pivot is not parameter-only, that step needs
  another argument (say so in the OUT row). (2) The summary gives the generic B-degrees of the 13 stage-10 polynomials
  (M42 open end 3) and their B-top forms with p symbolic, for the analysis at infinity (at p0, stage 10 removes the
  component C1 in one round, stage 9 does not).
- Out of memory or time: report the last pivot line of the log (stage, RSS); M43 then works from stage 9 and lines.
