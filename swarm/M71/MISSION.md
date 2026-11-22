Last updated 2026-11-22 13:14 by the brief writer of M71 (Claude Opus 5.5)

# M71: the trust base of Theorem 1: M25's line system, read to proof level where Theorem 1 uses it

You are lane M71 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Model: Opus at maximum effort. This is a verification lane: a referee-grade read with exact symbolic checks, not a
structural question. Cores: as written by the orchestrator into `swarm/.state/M71.cores`; 3 GB per process; no
cluster. Kind: **short target lane** (about 4-6 hours). The deliverable is a verdict per step. The lane's referee
then upgrades the graph.

Read `PRIOR_ART.md` first. Its first test changed the question, and this brief is built on what it measured.

## Working style

- Create `NOTES.md` at once, with a status line at its top, and write results into it as they come (each with its
  file and evidence word). A successor must be able to continue from `MISSION.md` and `NOTES.md` alone.
- Run `swarm/sw sync M71 <TAG> "<one line>"` after each notable result.
- The items are a map. If you see a shorter honest route, take it and say why.

## The question

As agreed by the orchestrator and the user (22 Nov), narrowed by the prior-art check.

Theorem 1 [c288533e] and every exact (AX) result rest on M25's line system [7a77245e], which was accepted only "in
outline (exact checks rerun)" (referee_round3 M25). That is why Theorem 1 is "proved in outline". The task is to
read, to proof level, **exactly the parts of M25 that Theorem 1 and the exact (AX) facts use**, and to give each a
verdict: proved / gap / needs X.
- Lemma 1, the chi-only form;
- Sec. 2.1, the harmonic expansion of an odd chi;
- Lemma 3 (a)-(c), with M27 (1.1) and U;
- the five polynomials (L13) = R1, T11_re/im, D11_re/im that Lemma F reads (`swarm/M25/runs/stage6_real.pkl`, made
  by `t13_stage6.py`);
- Fact E's necessity direction for the exporters.

Record Props. 2 (all n), 4 (b) and 5 (a)-(c) as "not used by Theorem 1" (they served Theorem L / (P_G)), with one
sentence each on who uses them. Read them in full only if time is left.

## What the prior-art check found (`PRIOR_ART.md` Sec. 1-5, `prior/`)

- **Lemma 1 is proved** (M25's own proof is complete; M26 Prop. chionly (a); M64 REVIEW v1 re-derived its (b) off
  shell). Record the verdict; do not redo it at length.
- **M64's identity** gives Lemma 1 (b), Lemma 3 off shell (T, D vanish on l by parity, so [u, B] = div u = 0 on l for
  u = N/W and every odd harmonic chi with W != 0) and Re E1 = 0 (the syzygy's degree-0 part on l). It does not give
  Lemma 3 (b) or the explicit (L13).
- **(L13) was never compared with an independent Cartesian computation at normal degree 3** (`t2_validate.py` ran
  with NT = 1). The prior check did it:
  - R1: **exact symbolic identity** in an independent engine (`prior/symb_R1.py`, all jets of stage <= 7 symbolic,
    5 s): Im E1 = -g R1, Re E1 = 0, E1 free of c_5, c_7, W(0) = 2 k0 g0.
  - T11, D11: exact at 5 random general points x 10 variants (`prior/cart_L13.py`). The factors do not depend on the
    seed: T11 = -2i k^2 (1+a^2)(a+i)^2 (Delta T)_{1,0} and the analogue for D11, on Th_{1,0} = Th_{1,0}' = 0. Only
    powers of k, g and constants were stripped, as M27 states.
  - Size: T, D to degree 3 with all jets symbolic take 3 s (`prior/symb_probe.py`).
- `stage6_real.pkl` is git-ignored, and no hash was recorded before this check (sha256 d49b230d6ac3...cd6a2828,
  `prior/*.txt`).

## Items

1. **Lemma 1 and Sec. 2.1 (short).** A paragraph each.
   - Lemma 1 (a), (b), (c): verdict with the three sources.
   - Sec. 2.1: the expansion is the general odd harmonic formal series near l (the recursion
     f_{p+1,q+1} = ((Delta f)_{pq} - f_{pq}'')/(4(p+1)(q+1)); odd = odd total degree; c_1 = B_y - i B_z). This is the
     model qexp and e50 share.
2. **Lemma 3 to proof level.** Write (a), (b) and (c) by hand from the 3-jet of chi at a point. M26 Lemmas linefn,
   nf and third give (a) and (c); (b), the gamma_3 dictionary, has no hand proof yet. Then check them as **symbolic**
   identities (extend `prior/symb_R1.py`: all jets symbolic, k, h, a, g, s from their definitions):
   - `realvars.py`'s images (lambda = k + ih, u_c c_1 = 1 - ia, Om00 = 2ikg, V00 = -2gk(a+i), 24 gamma_3 = ...);
   - qexp's parametrisation (c_1 = (1 - ia)/m, (E0), c_3 from gamma_3) as x-series identities to the orders the
     (AX) stages use;
   - U = (1 - ia) m''/m (M27 (1.1)).
   State the off-shell reading via M64 (parity on l) and what it gives: the parametrisation is onto {W != 0}, which
   the existence-type facts need and Theorem 1 does not.
3. **(L13), symbolic (the main item).** Extend `prior/symb_R1.py` to T11 and D11:
   - solve T_{1,0} = T_{1,0}' = 0 (affine in the four real coordinates of c_5(0), c_5'(0), block triangular)
     fraction-free: multiply by det^deg and substitute numerators;
   - prove, as identities in Q[jets, 1/k0, 1/g0]:
     Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k^2 g^4 T11_re, T11_im (jets), and
     Re, Im of aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k^3 g^4 D11_re, D11_im (jets);
   - show that (Delta T)_{1,0} and (Delta D)_{1,0} are free of stage-7 jets after the substitution;
   - with negative controls;
   - write the gauge reduction to c_1(0) = 1 as a short argument: rotation about l and scaling of chi; k, h, a, g are
     invariant, T and D are covariant; the base point is a general point of l (a0 free).
   Also make (L13) reproducible from git: regenerate `stage6_real.pkl` with a copy of `t13_stage6.py` that writes into
   `swarm/M71/` (never into `swarm/M25/`), compare its hash with the stored one, and dump the five polynomials to a
   `.txt` in git (under 2 MB) with its sha256, for the facts to cite.
   Fallback, if the substitution is too large: exact checks at many seeds plus a written code read of `linesys.py`,
   `realvars.py`, `t13_stage6.py` as a derivation. Say which you did; the referee grades it.
4. **Fact E.**
   - Write the necessity direction as a short proof. Every exported row of qexp (and e50) is a
     Q[h0, g0, s0][1/g0]-combination of the Cartesian Taylor coefficients of T, D: polynomial elimination; only
     powers of g0 stripped, and e50's h0 on D[1,1,0] off h0 = 0.
   - Check the stripped contents from the stored logs or a rerun of one call per export.
   - This closes Fact E for Theorem 1 and every unit-ideal fact.
   - In scope (the user, 22 Nov), after the necessity direction: Fact E in full (equivalence), by Prop. 2 (i) for all
     n (the symbol argument, `PRIOR_ART.md` Sec. 4) or by the per-call pivot logs. The existence-type facts need it
     (stage-9 covers, E_T points, X40's closure, the "fails at stage 9" claims).
5. **Verdict table and graph proposal.** One row per M25 step (Lemma 1; Sec. 2.1-2.2; Prop. 2; Lemma 3 (a), (b),
   (c); Prop. 4 (a), (b); Prop. 5 (a)-(c) and the T11/D11 construction). Columns:
   - used by Theorem 1? used by which other facts: M34's Lemma F0 (Theorem A0), M35, X40's e6dbe69f, M27's engine;
   - verdict (proved / gap / needs X);
   - evidence and files.
   Then a graph-ready proposal for [7a77245e], [c288533e], [8da8c3b8]: what the referee could upgrade, and whether
   7a77245e is to be split into the part Theorem 1 uses and the rest (the user, 22 Nov): give the two statements.
6. Not in scope (the user, 22 Nov): the same symbolic Cartesian identity for M35's line system with pressure
   [992e4afc]; a suggestion for `rounds/R10/IDEAS.md`.

## What is known (pointers; read the files)

- M25: `swarm/M25/theorem.md` (all), scripts `linesys.py`, `realvars.py`, `tower.py`, `t13_stage6.py`,
  `t2_validate.py`, `t3_level1.py`; NOTES 01:20-02:20.
- How Theorem 1 uses M25: `swarm/M27/theorem.md` Sec. 0-3 (l. 21-28, 166-180); `swarm/X40/REVIEW.md` v13; facts
  c288533e, 71997388.
- M26: `swarm/M26/stellarator_vacuum.tex` Sec. "The symmetry line" (Lemmas linefn, nf, third), "The chi-only
  formulation" (Prop. chionly), App. "Independent checks"; `swarm/M26/checks/c05_jets.py`, `c06_chionly.py`;
  referee_round3 M26.
- M64: `swarm/M64/result.md` Sec. 1.1, 4; `swarm/M64/REVIEW.md` v1, v5; fact d3987f71.
- qexp and Fact E: `swarm/M31/theorem.md` Sec. 1 (1.2 Fact E, 1.3 `check_dict.py`); referee_round3 M31; fact 8da8c3b8;
  M62 `REVIEW.md` v1, v4; facts 4031ca90, 73a41666.
- The standard for an upgrade: `swarm/M35/REVIEW.md` v2 ("the Cartesian identity with all jets symbolic").

## What is wanted

- `result.md` with items 1-5: per step a verdict and its evidence; the symbolic identities with their scripts and
  logs (`.txt`, in git); the reproducible (L13) file with its hash; the graph proposal.
- A `theorem.md` only if you write a new statement (e.g. Lemma 3 (b) with proof, Fact E's necessity).
- Suggestions for `rounds/R10/IDEAS.md` (e.g. the same check for M35's line system; the Count of Prop. 2 from M64's
  syzygy).

## What we learn

- **If it works:** the parts of M25 that Theorem 1 uses go from "in outline" to proved: Lemma 1, Lemma 3 and (L13)
  as symbolic identities in a second engine. Fact E holds for every nonexistence fact. A referee can then upgrade
  [7a77245e] (or its Theorem-1 part) and [c288533e]: Theorem 1 holds modulo (AX) on D_ell alone, with no "in outline"
  in its footing.
- **If it fails:** a concrete discrepancy (a wrong coefficient, convention or factor) in the basis of every exact (AX)
  result, found before more is built on it, with its scope: which facts it touches (`swarm/sw facts revoke 7a77245e
  --dry-run`).

## Standards

- Evidence words of `rules/COMMON.md`. "Proved" here means a written argument a referee can read, with every
  computational step an exact symbolic identity (not samples) or a short hand computation.
- Second engine (K57): the checking code must share no code with `linesys.py`, `realvars.py`, `tower.py` or qexp.
  Read their stored polynomials only, and print the hash of every file you read. `prior/symb_R1.py` and
  `prior/cart_L13.py` are such code; reuse or extend them.
- Every identity gets a negative control (one coefficient changed must fail). Show that every jet that can enter (up
  to stage 7 for degree-3 coefficients of T, D) is a variable, and which drop out.
- Cited files in git (K69): no `.pkl` as evidence; dump to `.txt`; check with `git ls-files` before citing.
- Do not write outside `swarm/M71/`. In particular, never run `swarm/M25/t13_stage6.py` in place (it overwrites
  `swarm/M25/runs/stage6_real.pkl`).

## Limits and stop criterion

- No cluster. 3 GB per process. About 6 hours of work.
- Stop when items 1-5 are done (6 only if asked), or when your context is nearly used. Then write `result.md` and
  sync with a final line.

## Required reading

- `PRIOR_ART.md` (this lane) and `prior/`.
- `swarm/M25/theorem.md`; `swarm/M27/theorem.md` Sec. 0-3; `swarm/M26/stellarator_vacuum.tex` (sections above);
  `swarm/M64/result.md` Sec. 1.1, 4 and `REVIEW.md` v1, v5; `swarm/M31/theorem.md` Sec. 1.
- `swarm/ORCH/referee_round3.md` sections M25, M26, M27, M31; `swarm/X40/REVIEW.md` v13; `swarm/M35/REVIEW.md` v2;
  `swarm/M62/REVIEW.md` v1, v4.
- Facts (`swarm/sw facts show <id>`): 7a77245e, 8da8c3b8, c288533e, 71997388, d3987f71, 73a41666, 4031ca90, 992e4afc,
  e6dbe69f, 881d8f5d.
- `knowledge/INDEX.md` and K23, K38, K57, K69 in full; `knowledge/attempts.md`, section "Trust base of the exact (AX)
  and (AX0) results".
