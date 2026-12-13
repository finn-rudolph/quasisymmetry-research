# Working route through the successive scales

Use (m,g) for the speed and signed norm exponents of scales.md.
Let b>=0 be the incoming decay exponent of P in R and s>=0 the
incoming exponent of G. Before each wall, m'=-b, g'=s.

1. For gamma>0 start m=1-beta,g=gamma,b=1,s=0.
   For gamma=0 use b=1-r/2, s=1, m=1-b beta, g=beta.
   Follow until a change of affine weights, beta=g, g=2m or a
   threshold (3), whichever first. The matching lemma supplies
   simultaneous small-R asymptotics there.
2. For b=1,s=0 allow H=0 with A,F,L or H!=0 with A alone. For
   b=1,s=1 allow H=4R with A. The small-R classification with
   exact bases should force F=L=0 and either
   * G=C+H/4, T=B/R+D, P^2=T^2+kappa G with
     (A/R) B=8 C D^2-2(H/R) B D+4 kappa C^2
   * or kappa=0 P=B/R G=C+H/4+A/(48P)
   * or kappa=0 A=0 P=B sqrt(C+H/4)/R.
   The last goes to b=1/2,s=1 when H active. Second with A!=0
   goes to b=1,s=2, follows to contradiction at or before g=2m.
   If kappa=1 with H!=0 the affine answer goes directly to fast.
3. For b=1/2,s=1 only kappa=A=0 and the monomial solution should
   survive. Thus this path must stop.
4. For affine with kappa=0 and D!=0, pass to b=0. If beta=g before
   the transition, delta<=m. If beta<g then delta>m and A is above
   threshold. For kappa=1 and H=0, must exclude D=0 or D^2+C=0 by
   lift (or classify vertical departure). Otherwise proceed to b=0
   with P,T nonzero at R=0.
5. b=0 plateaux. When s=1 and G~H/4, integrals give a=J=0 and T
   constant, P^2=T^2+kappa H/4. When s=0 and A is above threshold,
   M gives ddot T=2P dot T since F/A and L/A vanish. Then dot T=l R,
   J=0 yields (4-v)(l G-aT)+a l R/P=0. At nonzero T0 this forces
   a=l=0 (expand first two terms). When s=0 and A within threshold,
   kappa=1 and H may develop. M gives T0^2=-P0^2. Then a=0 by M
   at order one if H active, and by the exact conic if H=0 (F allowed).
   Thus every plateau eventually reaches H active and kappa=1,
   with P growing like sqrt(R), i.e. fast.
6. Fast follows m=beta/2,g=beta, P~sqrt(H)/2,T=o(P), and then
   a=J=0 by the integrals, so T=0 at every wall. The last interval
   transfers to generic x,u at k=infinity where the ordinary fast
   test requires 2x^2+n^2=0, impossible. Use only Q,C en route.
