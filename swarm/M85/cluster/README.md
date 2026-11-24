Last updated 2026-11-24 12:44 by M85 (Claude Fable 5.2)

# M85 cluster requests

All commands run from the repository root through `swarm/ORCH/cluster/shell_job.sbatch M85 '<command>'` (conda env
qs: python-flint, sympy, Singular; msolve 0.11). One driver: `swarm/M85/cluster/job.sh` (usage at its top). It
regenerates its inputs through `swarm/M83/cluster/job.sh gen` (needs `swarm/M52/work/core_iia_L10_nr2_top_allow.json`
in the checkout) and prints the input hash. Scratch: `$M85_SCRATCH` (default `swarm/M85/scratch`). **The result of
every job is its stdout**; please copy the logs to `rounds/<round>/cluster_out/M85_<request>/`. Evidence level of
every answer: CLAIM (one or two primes, one engine; the lemmas are in `swarm/M85/theorem.md`, unrefereed).
Background: `swarm/M85/theorem.md` Sec. 1-2 (family form of Corollary T: t a ring variable; (T1f) by M83's
certificate D(t); (T2f) by one Groebner basis over Q with rational numbers as coefficients).

## CERTP ((T1) in family form for the corner units with theta = the product of the boundary variables) -- priority 1

    swarm/M85/cluster/job.sh cert 65521 utP 1 16 80000 "T;U"
    swarm/M85/cluster/job.sh cert 65521 vtP 1 16 80000 "T;W"
    swarm/M85/cluster/job.sh cert 65521 rtP 1 16 80000 "T;Z"
    swarm/M85/cluster/job.sh cert 65521 Z2P 1 32 80000 "T;U;Y"
    swarm/M85/cluster/job.sh cert 65519 utP 1 16 80000 "T;U"
    swarm/M85/cluster/job.sh cert 65519 vtP 1 16 80000 "T;W"
    swarm/M85/cluster/job.sh cert 65519 rtP 1 16 80000 "T;Z"

- What: M83's `t1cert.py` (Lemma C) for the charts utT, vtT, rtT, Z2 with theta = T U (T W, T Z, T U Y) instead of
  theta = T, localised at the corner: one degrevlex basis (msolve, t a variable) of
  Ibar + (T^2 U, T U^2) (for Z2P: Ibar + (T U Y)(T, U, Y)), then the polynomial D(t) with D(t) theta in it.
- Why: with theta = T the certificates have D of degree 9, 9, 8, 2; their roots (3, 6, 27/5, -98/129, two quadratics;
  the roots of 42t^2 - 108t - 5) are the only residue classes left on the line once (T2) is taken in family form.
  D(3) = 0 for utT and vtT is the whole difficulty of the class t = 3 mod v (the lane's item 3). On thickenings
  t = t0 + s, s^4 = 0, at each rational root the product theta lies in the ideal and T alone does not
  (`runs/thick_t3.txt`, `runs/thick_roots.txt`, `runs/thick_Z2.txt`).
- Local: utP at 65521 was killed at the 3 GB cap after 5.5 min (unfinished); rtP runs locally.
- Resources: utP, vtP, rtP: 16 cores, 128 GB, 24 h each. Z2P: 32 cores, 380 GB, 48 h (the theta = T certificate of Z2,
  job 30349452, took 3842 s and 22 GB; this ideal is smaller, so the basis is larger).
- Answers: "D(t) of degree 0 ... certificate reduce(D theta^k, G) == 0: 1" -> D = 1: (T1f) of the corner unit holds
  at EVERY t0 (guards excepted): no exceptional class from (T1) for that unit; in particular the class t = 3 needs
  only (T2f) (request FRECON). "D(t) of degree d > 0" with the factors listed: (T1f) holds off those roots; if 3 is
  not among them the class t = 3 is still covered. "no relation ... NOT certified": the order of theta at the corner
  is larger than 1 over the generic point; then rerun with K = 2. NO ANSWER: unfinished.
