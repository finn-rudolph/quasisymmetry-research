# M31 cluster job LD: (AX)(ii-b) on the line 16 h0 + g0 = 0, exactly over Q

Why. `swarm/M31/theorem.md` Theorem 1 proves (AX)(ii-b) over Q (certificates checked by two programs) for all complex
(h0, g0) with g0 (16 h0 + g0) != 0, and on the line 16 h0 + g0 = 0 it proves "s_1 = 0 => n_3 = 0" (chart D2). The only
missing piece of (ii-b) is: on the line (h0 != 0), at nominal stage 10, every solution has s_1 = 0. Mod 65521 and in
msolve's characteristic-0 mode this is the unit ideal in seconds; a certificate needs a lift over Q(h0), which exceeded
the lane's 3 GB after 8 minutes (Singular `liftstd`, both variable orders).

The system: five polynomials E1, E2, F3, F4, F5 (18, 37, 57, 59, 98 terms) in (a2v, nr3, s1v) with coefficients in Q[h0]
(a minimal subset of the 18 polynomials left after the linear eliminations; three of nominal stage 9, two of stage
10), plus the Rabinowitsch polynomial 1 - tt*s1v.

## Commands (repository root, branch swarm; python-flint and Singular)

    python3 swarm/M31/cluster/lineD_gen.py                    # 2 s; prints EXPORTED for lineD_system.json, lineD_A.sing, lineD_B.sing
    Singular -q < swarm/M31/cluster/lineD_A.sing              # lift of 1 over Q(h0), variable order (tt, a2v, nr3, s1v)
    Singular -q < swarm/M31/cluster/lineD_B.sing              # the same with order (tt, s1v, nr3, a2v)
    python3 swarm/M31/cluster/lineD_verify.py A               # exact check; prints EXACT_PARAMETER_IDENTITY_PASS
    python3 swarm/M31/cluster/lineD_verify.py B
    python3 swarm/M31/cluster/lineD_gcd.py                    # gcd of the two targets

Each Singular run is single-threaded and prints `PARAMETER_LIFT_DONE`; it writes the multiplier terms to
`swarm/M31/cluster/lineD_<tag>_<i>.terms.txt` (one "numerator|denominator|monomial" record per line; delete old record
files before a rerun, the script appends). Resources: unknown; locally 3 GB were exceeded after 8 min. Suggested:
64 GB (128 GB if it fails), 12 h, one core each. The analogous X34 lift (three variables over Q(k3v0), ten equations)
took about one hour.

## Expected answers and what they mean

- `lineD_verify.py <tag>`: `EXACT_PARAMETER_IDENTITY_PASS` with a target D_<tag>(h0) (written, with its factorisation
  pattern, to `lineD_<tag>.target.txt`): an identity sum_i (D c_i) f_i = D in Q[h0][tt, a2v, nr3, s1v], checked by exact
  multiplication. It proves: for every complex h0 != 0 with D_<tag>(h0) != 0, the stage-10 system on the line has no
  solution with s_1 != 0. (The eliminations before the five polynomials only divided by powers of h0 and s_1.)
- `lineD_gcd.py`: expected `GCD_IS_H0_POWER` (the two targets have no common root except possibly h0 = 0). Then s_1 = 0
  on the whole line, and with chart D2 of Theorem 1 this completes (AX)(ii-b) over Q for ALL (h0, g0), g0 != 0.
  If it prints `REMAINING ROOTS`, please send the gcd: its roots are finitely many algebraic values of h0, to be decided
  by one more slice certificate each (or by a third variable order, e.g. (a2v, nr3, s1v, tt)).
- A Singular run that does not finish is no decision. Please post time and peak memory.

The verifier was tested on a toy system of the same shape (five polynomials over Q(h0) plus the Rabinowitsch polynomial):
`EXACT_PARAMETER_IDENTITY_PASS`.

## Job H9 (optional, small): the plane h0 = 0 at nominal stage 9, mod p

Observation (`swarm/M31/theorem.md` Sec. 5, slices mod 65521): on h0 = 0 both (i) and (ii-a) are decided at stage 9, one
stage earlier than at h0 != 0. So the guard locus h0 = 0 of M25's AX and of M27's AXP2 (queued as AXh0 / AXP2h at stage
10) can be run at stage 9 with much smaller inputs. Generators (repository root; python-flint; seconds; every input has
coefficients reduced mod p, the coefficient first, no parentheses):

    # (i) on h0 = 0, (g0, s0) free: 21 conditions <= 6161 terms, 13 variables
    python3 swarm/M31/qexp.py --L 9 --h0=0 --s0 sym --tag i_h0
    python3 swarm/M31/elim_explore.py swarm/M31/runs/i_h0_L9.json --with-a --high-first
    python3 swarm/M31/ms_from_elim.py swarm/M31/runs/i_h0_L9_elimA.txt swarm/M31/runs/H9i_p65521.ms 65521
    # (ii-a) on h0 = 0, g0 free: 24 conditions <= 625 terms, 15 variables; two targets
    python3 swarm/M31/qexp.py --L 9 --h0=0 --tag iia_h0
    python3 swarm/M31/elim_explore.py swarm/M31/runs/iia_h0_L9.json
    python3 swarm/M31/ms_from_elim.py swarm/M31/runs/iia_h0_L9_elim.txt swarm/M31/runs/H9iia_nr2_p65521.ms 65521 nr2
    python3 swarm/M31/ms_from_elim.py swarm/M31/runs/iia_h0_L9_elim.txt swarm/M31/runs/H9iia_s1_p65521.ms 65521 s1v

(`ms_from_elim.py` prints EXPORTED <file>; the last arguments are extra factors of the Rabinowitsch polynomial; run the
scripts with `PYTHONPATH=swarm/M31`, or through `swarm/sw run M31`.) Then `msolve -g 2` on each file; the same at 32009.
Expected `[1]` for all three. Meaning: mod p, for all (g0, s0) off the guards g0, s0, g0 + 8 s0, g0 + 16 s0, g0 + 24 s0 there is
no stage-9 jet with s0 != 0 on h0 = 0; and for all g0 != 0 every stage-9 jet with s0 = 0 on h0 = 0 has nr_2 = 0 and s_1 = 0
(then ni_2 = 0 by the stage-5 condition g0 s_1 - 32 nr_2^2 + 2 g0 ni_2 - 4 nr_2 = 0, i.e. U(x0) = 0). A non-unit answer for (i)
is not excluded by the count (six independent conditions for four unknowns and two parameters): it would exhibit finitely
many exceptional (g0, s0), to be rerun at stage 10. Locally each input exceeded 2.9 GB after 4 minutes.

## Note on msolve inputs (all lanes)

msolve 0.11.0 in prime characteristic truncates a LEADING coefficient >= 2^31 to 32 bits (example in
`swarm/M31/NOTES.md`); it returned a wrong `[1]` here. Inputs whose coefficients are reduced mod p (python-flint nmod
polynomials, as M25 / M27 write them) are not affected. Any msolve input written from integer or rational polynomials
without reduction should be regenerated before its answer is used.
