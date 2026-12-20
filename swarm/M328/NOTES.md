STATUS 18:22 | now: exact membership E(g) in I over Q (Singular, background); guard closure next | since last: short form found for 21: reflection lemma + table of solves + 5 curves in (b02, n I4); exact std=1 over Q(g); elimination ideal = (E(g)) mod 2 primes, E = guard product | next: guards, Lean estimate, result.md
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
