STATUS 21:12 | now: writing analytic.md (interior analyticity proof) + identity check | since last: read brief, X144 transverse/collar/spin-inverse/spin-iteration/REVIEW, X148 pressure/pressure-collar | next: sympy check of curl-cancellation, proof write-up, result.md

# M187 notes

## Plan (decided 21:10)
1. Collar (brief item 2): confirm by reading collar.md §2 / pressure-collar.md §3.
2. Relabel X144 to analytic gauge: X~ = X o (G^{-1} x id), G(y)=y+zeta(r) y d(s). Time shift not needed
   (Pi Z = 0 already forces c = 0). t-strip analyticity preserved trivially.
3. A-posteriori interior theorem: smooth bulk solution + analytic gauge + t-analytic on a strip => jointly analytic.
   Key structural identity: b_i = A(X_t).X_i with the SAME covector A for i=1,2, so curl_y b = dA^dX has no
   second y-derivatives (only T d_yX). Hence the Faa di Bruno remainders of the curl-equation are of lower y-order.
   Linear part = spin-inverse.md (18),(19) div-curl with small operator B on L^2(D; B_w).
   Nested domains in y + nested strips in t; T costs a strip loss like a derivative.
4. X148: b~ = b + c(S) P d_y S, curl b~ = curl b + c(S) dP^dS: same structure. Mean coupling c(S)P grad(Pi dF)
   is first order with small coefficient after moving T off the unknown inside Pi.

## Dead ends / observations
- Radial CK alone (collar.md style) gives analyticity on annuli where the gauge is analytic in r, but cannot
  reach the core: uniform log-polar strips + smoothness at 0 do not imply analyticity
  (counterexample exp(-1/(y1^2+y2^2)) is bounded holomorphic on the log-polar cone domain). Core needs ellipticity.
- Relabeling does not preserve complex-rotation (s) analyticity (needs complex radius), so CK cannot fix the
  zeta-shell of X144; the a-posteriori theorem does not need s-analyticity, only t-analyticity.
