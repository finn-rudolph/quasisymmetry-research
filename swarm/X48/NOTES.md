Last updated 2026-11-27 09:09 by X48

# X48 notes

Status: I105 in progress. The graph and first-order deformation have exact identities over Q. Continuing with the global residue cover, rank locus and second-order obstruction.

`i105_exact.py --cover` loads the regenerable prior-art S cache. Use (e3_1,e5_1,e6_4) as free coordinates, since the earlier (e8_3,e6_4,e7_0) chart needs parameter guards. The 26 eliminations for S0 plus e3_3=0, e4_4=h^3s, kappa=W2=U=0 use only p-unit multiples of h,s monomials. The graph also has P5=V=T=0. With 23 Laurent-unit pivots in J, only the e3_2,e3_3,e4_4 columns remain. Rows 8,24,27 give a 93-term minor delta; Cramer's vector divided by delta verifies all 34 equations J y1 + S1 exactly over Q. It is integral wherever delta reduces to a unit. The reduced whole-plane residue presentation has 13 equations in the eight variables ph,ps,e3_1,e3_3,e4_2,e4_4,e5_1,e6_4.

Next compute second-order compatibility via truncated Taylor evaluation, then try to remove delta using either a polynomial first-order vector or alternate minors. I104 follows after I105. The old EC9+P5 test has a curve. Use X45's valuation reduction for zero amplitude and build the first-order third-link footprints for the simple pole.
