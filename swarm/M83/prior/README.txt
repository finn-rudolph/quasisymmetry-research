Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)

M83 prior-art check: scripts and logs of the first test (where the escaping sheets of the (ii-a) stage-9 cover go,
and whether the stage-10 rows exclude them there). Everything mod p = 65521 on the line (h0, g0) = (t, 6), one engine
chain (M31's qexp -> M52's core -> swarm/M72/prior/chart72.py -> msolve / Singular / python-flint), cores 12-15, every
process under 3 GB (msolve under a 3 GB cgroup cap: it reserves more virtual memory than ulimit -v 3 GB allows).
Measurements, not evidence for the graph: CLAIM level, unrefereed.

Inputs (scratch, regenerable; sha256 in runs/inputs_sha256.txt), from the repository root with M72_SCR=<scratch>:
  python swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 9  --p 65521 --line 0,1,6,0 --out g6_N9  --json <scr>/g6_N9_65521.json
  python swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p 65521 --line 0,1,6,0 --out g6_N10 --json <scr>/g6_N10_65521.json
  (stage 9: 9 rows c0, c1, c3, c4, c5, c8, c9, c10, c11 in a2v, a3v, s1v, nr2, nr3 (ratio s1v, nr3) + the inverse row
  zt*nr2*h0*g0*(8h0+g0) - 1; a5v (row c6) dropped, a4v eliminated through c2, whose pivot is a guard monomial after
  the ratio substitution (pivots.py). Stage 10: 23 rows + the inverse row.)

Scripts:
- pivots.py        factorisation of the a4v (c2) and a5v (c6) pivots after the ratio substitution (a4v: 720 g0^2 h0^3
                   (8h0+g0)^3, a unit; a5v at stage 9: a non-unit factor linear in s1v, nr2).
- dest_sample.py   samples V9 at random t: msolve DRL basis, Singular normal forms, multiplication matrices, python-flint
                   characteristic polynomials of 14 functions (top 24 coefficients; M83_MODE=low: bottom 24 of 6 others).
                   M83_SCR=<scr> python swarm/M83/prior/dest_sample.py <scr>/g6_N9_65521.json 65521 0,1,6,0 <scr>/g6_s1.npz 1400 11 4 24
                   (997 s on 4 cores; 1399 points of length 338, one of length 335: t = 32763 = 5/2, on 5g0 = 12h0)
- recon.py         rational reconstruction in t of e_1..e_24 (1359 points, checked at 40 held-out points), then for
                   every irreducible factor q of the denominators: the number of sheets with a pole at q, their total
                   pole order and the Newton-polygon slopes (= pole orders per sheet group). --low: zeros instead.
                   python swarm/M83/prior/recon.py <scr>/g6_s1.npz 65521 0,1,6,0 40 10   -> runs/recon_top_g6_p65521.txt
- initial_forms.py eps-initial forms (t = t0 + eps, x_i = eps^(-w_i) y_i) of the stage-9 and stage-10 rows at an escape
                   place, with w the measured pole orders: torus zeros (generator-level test).
- lengthE.py       M46's Lemma E with L0 = 0 in the weighted chart at infinity (x_i = y_i tau^(-w_i), x_k = 1/tau):
                   c = rad(I10 + tau), where L0 > 0 = V(I10 : c) n V(c), restricted to the torus.
- s1chart.py       chart s1v of the blow-up of L (s1v = sig, nr2 = sig n, nr3 = sig m) for the escapes with finite raw
                   coordinates and nr2 -> 0, and Lemma E (L0 = 0) at its boundary n = 0.
- linecheck.py     stage-9 length at a few points of a line (the drop lines through the origin): runs/droplines_p65521.txt.
- raw_boundary.py  the raw stage-9 scheme (L not removed) and its part off L at a point: did not finish its first point
                   in 6.5 min (Singular std of the positive-dimensional raw ideal); killed, no result. Use the blow-up
                   charts (s1chart.py) instead.

Logs (runs/): sample_top_g6_p65521.txt, sample_low_g6_p65521.txt (sampler), recon_top_g6_p65521.txt (all escape
places with pole counts and slopes), recon_low_g6_p65521.txt (the low coefficients have degree > 680: NOT reconstructed
from 1359 points; needs about 2800), local_tests_g6_p65521.txt (initial forms, Lemma E tests, blow-up chart; the
commands are in its section headers).
