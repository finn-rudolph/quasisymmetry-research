Last updated 2026-11-19 14:08 by the orchestrator (Claude Opus 5.5)

# M57: (AX)(ii-a) second target (X37's chart B) exact over Q for ALL (h0, g0) with g0 != 0, by three two-parameter certificates (round 8)

You are lane M57 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md` (shape of requests). Read also
`PRIOR_ART.md` in this directory (it re-targeted this lane and computed the certificates mod p; its scripts in
/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M57/, e.g. `biv.py`,
`bivN.py`, `crt.py`, `res2.py`, `inf.py`, `local.py`, and the D_*.npz files, are your starting point: copy what you need),
`swarm/M53/` (`cert_line.py`, `verify2_sing.py`, `result.md` "Method", `REVIEW.md`, `PRIOR_ART.md`), X37
(`swarm/X37/result.md`, `REVIEW.md`: chart B, its exact certificate on h0 = 0, the stage-5 row), `rounds/R8/STATUS.md`
row (AX)(ii-a), `KNOWLEDGE.md` K23, K40, K56, K57, K64, K65.

## Question

(AX)(ii-a) at stage 10, second target (chart B: nr2 = 0 forces ni2 = 0): mod p for all (h0, g0) (X37); exact over Q on
h0 = 0 (X37) and g0 = 6 (M53). The prior-art check computed the full two-parameter certificates
D_k(h0, g0) = sum C_i F_i mod p in four column orders: degasc 0.28e6 coefficients, nat 0.66e6, degasc_rev 0.93e6, rev
2.2e6, about 1 min per prime each; the non-guard part of D_degasc is one curve of degree 161 (irreducible mod p); two
orders leave 29,110 points off g0 = 0 (mod p); THREE orders (degasc, nat, degasc_rev) have no common zero with g0 != 0
mod p. Task: chart B exact over Q for ALL (h0, g0) with g0 != 0, i.e. the second target of (ii-a) exact; on the way,
exact validity off the explicit curve D_degasc = 0.

## What to do

1. Engine (PRIOR_ART, not OCERT's point interpolation): series on vertical lines, Pade per line, one horizontal line to
   fix the scale, interpolation in h0; the same scale at every prime; rational reconstruction by CRT (about 40-80 primes);
   run locally (about 4 core-hours for the three orders; one order at a time on your cores).
2. Exact checks of each identity D_k = sum C_i F_i in Q[h0, g0, x]: python-flint, and a second, independently written
   checker (Singular, as M53's `verify2_sing.py`); negative controls (faults at non-free monomials, K65).
3. Exact validity off the explicit curve D_degasc = 0 (a theorem on its own: factor D_degasc over Q).
4. The closure: show that D_degasc, D_nat, D_degasc_rev have no common zero with g0 != 0 over Q-bar (the mod-p fact does
   not lift by itself: points may reduce onto g0 = 0 or to infinity). Two routes (PRIOR_ART): (a) local intersection
   numbers at the shared points (the origin, four points on g0 = 0, the point at infinity [0:1:0] by a Newton polygon);
   (b) exact resultants over Z by CRT (about 40 core-hours: the lane's only cluster request, with a driver and README in
   `swarm/M57/cluster/`). Write the closure as a lemma for the referee.
5. h0 = 0 by X37's certificate; 16h0 + g0 = 0 from the stage-5 row; state every locus.
6. Controls: K64 mod p (on the stage-9 chart-B plane every D must contain E_q, M40's curve); K57 (one slice through a
   second engine). Step 7 (the FIRST target with M52's system) only after the closure, and only after measuring its D.

## Deliverable and stop

`swarm/M57/result.md`, `theorem.md`: the second target of (ii-a) at stage 10 exact over Q for all (h0, g0) with g0 != 0
(or off an explicit set), with content hashes and a rerun script. Stop rules: degrees differ between primes or the
spare lines are non-zero; no stable reconstruction at 2x the estimated primes; an identity fails with a fixed pipeline;
the closure lemma not done within the lane (then report the exact status off the curves and the finite set); stop when
your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. Delete large
local files after use (the /tmp quota is shared). Singular may hang under the 3 GB ulimit at start-up (M53): test first.
Avoid order rev (2.2e6) and the pair degasc_lex / degasc_rev (a shared factor).
