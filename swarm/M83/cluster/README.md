Last updated 2026-11-23 19:38 by M83 (Claude Fable 5.2)

# M83 cluster requests: PREPARED, NOT REGISTERED

The brief allows a request only when a plane-sized mod-p check is the last step of a skeleton. The skeleton
(`theorem.md` Sec. 6) is not at that point (directions, special loci and the parameter strata are open), so nothing
was registered with `swarm/sw ask`. The two runs below are the plane versions of checks that pass on the line
g0 = 6; they are ready if the orchestrator wants them. Both from the repository root; inputs are regenerated.

## N1PLANE (stratum (n): the rows on nr2 = 0 over the plane)

    export M72_SCR=$SCR
    python swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p 65521 --out plane_N10
        # writes $SCR/plane_N10.ms, sha256 ea0af13d576a0cef7b3d45c76e592291fc5cec2cf07b23466c08ef03d0d45fbf
    python swarm/M83/work/n1_plane.py $SCR/plane_N10.ms $SCR <threads> <timeout seconds>

- What: the 23 stage-10 rows of chart N (ratio form) restricted to nr2 = 0, unknowns a2v, a3v, s1v, nr3, h0, g0 and
  the inverse zg of h0 g0 (8h0 + g0); msolve -g 2 (through qslib.msolve).
- Resources: locally 3 threads reached 4.2 GB resident after 19 min without an answer (stopped by the lane;
  `runs/n1_plane.txt`). Ask: 16 cores, 64 GB, 6 h; if it is killed, 128 GB. The line version takes 1 s.
- Answers: UNIT -> no zero of the rows on nr2 = 0 over any point of the guarded plane mod 65521: stratum (n) of
  `theorem.md` Sec. 6 is void (CLAIM, one prime, one engine; a second engine or the same at 65519 for the grade).
  A basis other than [1] -> its elimination ideal in (h0, g0) is the locus where Corollary T with theta = nr2 is
  needed. NO ANSWER -> unfinished.
- Priority: low until stratum (a) has a complete list of directions.

## JKPLANE (stratum (a), direction (2, 3, 1, 1, 1), chart nr2: the special curves in the plane)

    python swarm/M83/work/jk_plane.py $SCR/plane_N10.ms 2,3,1,1,1 3 $SCR <threads> <timeout seconds>
    python swarm/M83/work/jk_plane.py $SCR/plane_N10.ms 2,3,1,1,1 4 $SCR <threads> <timeout seconds>

- What: the order-3 and order-4 boundary ideals J_3, J_4 (three and four top pieces of the rows) as families over the
  plane, msolve -g 2 -e 5 (block order, h0 and g0 last); prints the minimal leading monomials and the irreducible
  factors of the leading coefficients in F_p[h0, g0].
- Resources: locally the k = 3 run was killed at the 3 GB cap after 2.5 min (`runs/jk_plane_k3.txt`). Ask: 16 cores,
  64 GB, 6 h each.
- Answers: the same minimal leading monomials for k = 3 and k = 4 (on the line: 15 of them) -> off the zero curves
  of the printed factors, (T1) holds with k = 3 and J_3 has the generic leading ideal at every point of the plane
  mod 65521; the factors are the special curves (on the line g0 = 6 they cut out g0 = 6h0 and g0 = 9h0 and the
  guards). Different sets -> k = 3 is not the generic order on the plane (it is on the line): report.
- Priority: low; it becomes useful together with the Groebner basis of J_3 over Q(h0, g0) (`theorem.md` Sec. 3 (i)).
