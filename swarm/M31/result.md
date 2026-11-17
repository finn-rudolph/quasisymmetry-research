# M31 result: the finite statement (AX) exactly over Q

Status (17 Nov 2026, 09:45 workstation time). **One part of (AX) is now a theorem over Q with machine-checked
certificates: part (ii-b) for all complex axis parameters off the line 16 h0 + g0 = 0 (stage 9), and on that line the
implication s_1 = 0 => n_3 = 0. Parts (i) and (ii-a) are NOT proved for all parameters: exact slices only (150 and 79
random rational points in characteristic 0), with a description of the stage-9 solution varieties. No counterexample
candidate was found.** Statements and proofs: `theorem.md`; log: `NOTES.md`; cluster job: `cluster/README.md`.
Jets are not fields: these are statements about the pointwise line system (Taylor coefficients at the axis crossing).

## 1. Proved (certificates checked by exact multiplication with two independent programs)

| Statement | Where | Evidence |
|---|---|---|
| **Theorem 1.** s0 = 0, n_2 = 0 (i.e. s(x0) = 0, U(x0) = 0), (h0, g0) complex with g0 (16 h0 + g0) != 0: every solution of the stage-9 conditions has s_1 = 0, n_3 = 0 (s'(x0) = 0, U'(x0) = 0: the hypothesis of Lemma F). No exceptional parameter, no reality needed, no guard loci 8 h0 + g0, C3. | theorem.md Sec. 3 | three straight-line certificates (charts h0 = 0; g0 h0 (16 h0 + g0) d != 0; the conic d = 12 h0^2 - 5 h0 g0 - 2 = 0) from the raw conditions over Q; `verify_iib.sh` -> `runs/verify_iib.txt`: python-flint checker AND Singular checker, all verified |
| **Theorem 1'.** On the line g0 = -16 h0, h0 != 0: s_1 = 0 => n_3 = 0 (stage 9). | theorem.md Sec. 4.1 | certificate `cert/cert_iib_D2.slp`, both checkers |

What these proofs trust: the exporter `qexp.py` (raw conditions over Q; it agrees with M25/M27's mod-p engine: same
F_p-span at every stage for symbolic parameters, same ideal at numeric points, `cmp_m27.py`; the adapted variables are
the strain and u_c on the line, `check_dict.py`), and M25's Lemma 1 / M27's Theorem A for the link to fields. No Groebner-basis
program is trusted.

## 2. Decided by computation (CLAIM)

| Statement | Result | Files |
|---|---|---|
| (ii-b) on the line 16 h0 + g0 = 0: s_1 = 0 at stage 10 | unit ideal with s_1 h0 inverted: mod 65521 and msolve char 0 (3 s); minimal subset of 5 polynomials (3 of stage 9, 2 of stage 10); no certificate locally (Singular lift over Q(h0) > 3 GB): cluster job LD | theorem.md Sec. 4.2; `cluster/` |
| (i) on slices, pure stages | stage 10: `[1]` at 150 random rational (h0, g0, s0), mod 65521 and char 0; stage 9: zero-dimensional of degree 536 (142 points), dropping on the planes h0 = s0, 4 h0 + 5 g0 = 0 (by 1), g0 = 2 h0, 2 h0 + s0 = 0 (by 2); at (1,6,1) the 535 points are one Galois orbit over Q | `slices.py`, `runs/sweep_i_s11.txt`, `param_factor.py` |
| The plane h0 = 0 | both (i) and (ii-a) are decided at stage 9 there (slices (0,6,1), (0,-3,5/2), (0,2,-7); (0,6), (0,-5/2); mod 65521): no non-symmetric stage-9 jets. Parametric systems at h0 = 0, stage 9, are small but exceed 2.9 GB in msolve locally: cluster job H9 | theorem.md Sec. 5; `stage_unit.py`; `cluster/README.md` |
| (ii-a) on slices, pure stages | stage 10: exactly the linear ideal of the symmetric jets at 79 random rational (h0, g0) (non-symmetric part `[1]` mod p and char 0); stage 9: symmetric component + 338 isolated non-symmetric points (337 on g0 = h0, 331 at (1,3)) | `slices.py`, `runs/sweep_iia_s12.txt` |
| Chart g0 h0 (16 h0 + g0) != 0 of (ii-b), stronger form | after eliminating n, a_3, a_4 the four remaining polynomials generate exactly the prime ideal (h0, 16 a_2 - 9 g0) of Q[a_2, h0, g0] (Singular std, exact, not certified) | theorem.md Sec. 3, item 6 |

## 3. Tools (reusable)

- `qexp.py`: characteristic-0 exporter of the (AX) conditions (real Cartesian Taylor series over Q; adapted variables;
  the only inverse is 1/g0; options for numeric / symbolic h0, g0, s0, lines g0 = c h0, n_2 = 0). Seconds:
  (ii-b) stage 9: 0.7 s; (ii-a) stage 10: 9 s; (i) with (h0, g0, s0) all symbolic: 30 s (55 conditions <= 12305 terms).
- `slp.py`, `slp_verify.py`, `slp2singular.py`: straight-line certificates of ideal membership and two independent
  checkers; `iib_cert.py`: the charts of Theorem 1.
- `elim_explore.py` (fraction-free linear elimination with guards, symbolic parameters), `slices.py` (stage-pure exact
  slices; every point in a memory-capped subprocess), `core_line.py`, `proper_i.py`.
- **msolve caveat** (theorem.md Sec. 7): msolve 0.11.0 mod p truncates a leading coefficient >= 2^31; it produced a
  wrong `[1]` here. Reduce coefficients mod p before writing inputs.

## 4. Negative results

- Homotopy continuation is the wrong tool for these systems: HC.jl finds 396 of the 535 stage-9 points at (1,6,1)
  (solutions of norm up to 1e6); exact slices cost 0.1 to 3 s and are complete.
- Generic validity of (i) from one exact slice by properness: the two cheap sufficient tests fail (weighted top
  forms degenerate for all weights in {1..4}^5; mixed volume 628 > 536). theorem.md Sec. 6.
- The fully eliminated parametric core (5 unknowns, 3 parameters) is a worse msolve input than M25's variables
  (one-parameter line (1, 6, s0): > 2.85 GB after 9 min, against 650 MB / 191 s). No new cluster formulation for (i) / (ii-a) is proposed.
- Flat Bezout identities are large when a low-degree element is produced from high-degree generators (16000-digit
  coefficients for d^4 in (Q_1, Q_2, Q_3)); a naive tracked Buchberger (`gb_slp.py`) is worse (10^5 digits).

## 5. Open

1. (ii-b) on the line 16 h0 + g0 = 0 over Q: cluster job LD (`cluster/README.md`); then (ii-b) is complete over Q.
   Optional job H9: (i) and (ii-a) on h0 = 0 at stage 9 (smaller than the queued stage-10 guard-locus jobs).
2. (i) and (ii-a) for all parameters. What is known exactly: the stage-10 variety is empty / the symmetric linear
   space at every point tried; the stage-9 varieties are finite covers of degree 536 / 338 of the parameter space with
   solutions at infinity over explicit planes. A proof needs either the cluster Groebner runs (M25's AX, M27's AXP),
   or the structure at infinity (toric analysis of the stage-9 cover) to turn one exact slice into a generic theorem,
   or M32's mechanism (det M != 0 on the stage-9 cover).
3. The four planes h0 = s0, 4 h0 + 5 g0 = 0, g0 = 2 h0, 2 h0 + s0 = 0 (and g0 = h0, g0 = 3 h0 for s0 = 0) have no
   interpretation yet; (i) still holds at the sampled points on them.

## Files (swarm/M31/)
`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md` (+ `lineD_gen.py`, `lineD_verify.py`, `lineD_gcd.py`);
exporter and checks: `qexp.py`, `cmp_m27.py`; certificates: `slp.py`, `slp_verify.py`, `slp2singular.py`, `iib_cert.py`,
`verify_iib.sh`, `cert/` (raw dumps, certificates A (xz, two parts), B, C, D2); exploration: `elim_explore.py`,
`slices.py`, `core_ms.py`, `core_line.py`, `core2julia.py`, `stage9_julia.py`, `hc_i_slice.jl`, `hc_mv.jl`, `hc_mv9.jl`,
`proper_i.py`, `proper_search.py`, `param_factor.py`, `lineD_struct.py`, `lineD_lift.py`, `gb_slp.py`.

Reproduce the central items (repository root):

    swarm/M31/verify_iib.sh                                         # Theorems 1, 1': raw dumps regenerated, both checkers (5 min)
    swarm/sw run M31 swarm/M31/qexp.py --L 9 --n2zero 1 --tag iib   # raw (ii-b) conditions over Q (0.7 s)
    swarm/sw run M31 swarm/M31/cmp_m27.py swarm/M31/runs/iib_L9.json 65521     # exporter against M27's engine
    swarm/sw run M31 swarm/M31/iib_cert.py A                        # regenerate a chart certificate (A: 5 min; B, C, D2: seconds)
    .venv/bin/python swarm/M31/slices.py i point 3 5 7              # one exact slice of (i) by pure stage
    .venv/bin/python swarm/M31/slices.py iia point 1 6
