STATUS 19:17 | now: done; result.md written | since last: jet chart (b02, n^2 X2) found: 5 curves 118-533 terms, E=(g+1)^7(362..)(7g+1)^2, Q(g) std 37 s; 25 samples: A,B needed (orders 5-6), Fix forced at order 5, 7 necessary conditions; certificates unfinished (lift, resultant chain ~2000 in g) | next: none (see result.md section 8)
# M328 notes
Start 16:55 EST, deadline 19:55 EST. Code in swarm/M328/code/, scratch files scratch/M328_*.

## Done (evidence; file)
1. weil.py: the two-end system = one end with complex jets, real profiles (x=a+jb, x'=a-jb; exact, invertible).
   Brief's remark confirmed (it is a tautology of the change of variables). g<0: T=j*tau, same identity.
2. Reflection parity (exact, by inspection of the expanded rows over Q): rho = conjugation of jets + sign change of
   b11,c21,e31,e13. Even: Re R,Q,C,M and Im N (real T). Odd: the other half. Odd equations vanish on Fix={odd vars=0}.
3. elim0.py N + full (exact over Q[T,n,h], 54 s): every odd variable (b11,c21,e31,e13 and all 15 imaginary jets
   to order 5) is solved by an odd coefficient with pivot 1, 3, 4g+1, (2g-1)(4g+1), (g+1)(2g-1)(6g+1), 7g+1.
   Odd => all odd vars vanish => full system = even system on Fix. Residual identical to 'fix' mode.
   Odd parts used: R_mi,Q_mi,C_mi, M0i (c21), M2i (X2i), N2r (e31), M3i (U3i), N3r (e13).
4. Even solves (pivots in g=T^2, closed form): Q0r b20; M0r c30; R1 X1; Q1 U1 (4g+1); C1 V1 (2g+1)g; M1r I2
   (g+1)(2g+1)g; N1i pp (2g-1); Q2 U2; C2 V2 (6g+1); M2r c12 (14g+1); N2i e22 (14g+1); R3 X3; Q3r X2r
   (28g^2-21g-8); C3 V3 (7g+1); M3r U3r (362g^4-15g^3+33g^2-25g-3); R4,Q4,C4; C4 (2g^2+21g+2); R5,Q5,C5 (6g^2+115g+10).
   C0r, N0i, R2r vanish identically after Q0r.
5. Residual: N3i, M4r, N4i (order 4), M5r, N5i (order 5) in (b,J)=(b02, n*I4) over Q[g, mu], mu=n^4.
   Terms 170/180/318/726/726; degrees (g,mu,b,J) (21,1,4,2) (22,1,4,2) (25,1,5,2) (35,2,6,3) (35,2,6,3).
   sign - gives the same polynomials in g (cmpsign.py): one system for all real g.
6. ms5.py (msolve -e, mod 65537 and 65521): order 4 (3 curves): ideal = E(g)*D4(g,mu), D4 bidegree (11,132),
   1658 terms (65537 only). Order 5 w/o N5i: E*J, J zero-dim. Order 5 with N5i: (E(g)) only,
   E = (g+1)^7 (362g^4-15g^3+33g^2-25g-3)(28g^2-21g-8)^3 mod both primes: all factors are pivot guards.
7. sing_qg.py: Singular std over Q(g) of the 5 curves (unknowns mu,b,J): {1}, 129 s. EXACT (generic g).

8. guard5.py / guardall.sh (mod p, n symbolic, both signs of T, two primes each): all 11 guard polynomials
   2g-1, g+1, 14g+1, 2g+1, 4g+1, 6g+1, 7g+1, 28g^2-21g-8, 362g^4-15g^3+33g^2-25g-3, 6g^2+115g+10, 2g^2+21g+2:
   full system at order 5 UNIT at every root (scratch/M328_guards5.log). Sanity: order 4 at g=-1/2 NOT UNIT (as M297).
   Order 4 at g=4/49 with n symbolic NOT UNIT (the D4 curve); M297's order-4 entry was n=1 only.
9. parity.py: every coefficient part has definite rho-parity through order 5, sign + (Re RQCM, Im N even) and
   sign - with jets weighted (X_m,U_m weight m, V_m weight m+1; odd = j^w-wrong part): alternates with m.
10. Unfinished: sing_E.py (E in I over Q[b,J,mu,g], 1800 s cap); sing_lift.py (lift mod 65537, 420 s cap, 1 GB).
11. 25 (weil25.py N=6 QCMNAB, 26 s; e25.py at T=2/7 p=65537 n symbolic): amplitudes' imaginary parts are odd
   (par25.py: definite parity through order 6). all parts: UNIT (98 s). even half with odd free: msolve timeout
   300 s. fix: UNIT (93 s), residual 8 eqs: M3r N4i M5r A5r B5r M6r N6i B6r. fix with QCMN or QCMNA: msolve
   timeout 240 s (unfinished).
12. Jet chart (PROTECT=X2r TAG=_x2 elim0.py 5 + fix; conv2.py X2r 2): Q3r solves I4, M3r solves U3; residual in
   (b02, Y=n^2 X2r): N3i 118, M4r 127, N4i 254, M5r 533, N5i 533 terms; g-degree 15-26; 11-21 digits. Pivots: 10
   polynomials (no 28g^2-21g-8). ms5: (E'(g)) = (g+1)^7 (362g^4-..)(7g+1)^2 at 65537 and 65521 (0.5 s). sing_qg: {1}
   over Q(g) in 37 s (EXACT generic). With X2r and U3r both protected: 6 curves in (b02,X2r,U3r), all linear in U3r.
13. 25 more: T=3/5 fix UNIT (n symbolic, 93 s), same 8 residual labels. n=1 slice T=2/7: QCMNAB fix UNIT; QCMN, QCMNA
   NOT UNIT (consistent); QCMNB = QCMN (same msolve input). Deletion: M3r redundant; N4i M5r A5r B5r M6r N6i B6r each
   necessary. Lemma (MAXORD=5, n=1): all parts NOT UNIT (control), + L*s-1 with random odd L: UNIT => Fix forced.
14. Certificates (all unfinished): sing_lift (jet chart, F_p, 420 s, 1.7 GB); sing_qlift (Q(g), 300 s); reschain.py:
   Res_mu fast (216-1034 terms), Res_J 1618/2951 terms g-degree 147/212 b-degree 11/14 (content g-degree 87),
   Res_b unfinished at 350 s (expected g-degree ~2000). scratch/M328_reschain.log.

## Dead ends / scope
- Exact E in I over Q[b,J,mu,g] (Singular): too slow on the workstation (>1800 s). Use msolve or the cluster.
- Background runs with '&' inside a Bash call die with the call: use the tool's background mode.

## If continuing
See result.md section 8: the certificate (cluster), exact guard closure over Q(sqrt), 25 at more g / symbolic.