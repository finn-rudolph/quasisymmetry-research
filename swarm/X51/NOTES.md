Last updated 2026-11-27 15:07 by X51

# X51 notes

Status: D0 exact over Q. Raw cubic nr3 plus E_(5,001)/12 gives the polynomial map. Theorem, dictionary.py and dictionary.txt give the derivation and partition.

D1: t=1/e5_1, Z=g/t, P=P5/t, K=tT. P is integral by pivot -12, and Z K=(tB0_U+B1_U)P. A1 all-plane exact unit (Singular checks a slice). A2 units on W2 or P guards, so reconstruct X48's bounded residue at z=0 and use its cover by F and vertical graphs. At t=0 the regular chart is built in a_face.py. On F the three low normal components of the exact X48 tangent have degree one in z. Taking their z coefficients gives the exact face tangent (a_f2.py --exact). For R unit, the full projected quadratic minors give a plane UNIT; the first ten rows alone retain false possibilities on the plane, their line is a UNIT in two solvers. R=0 sample ranks 2,3,4; projected rank-divisor test in progress. Vertical 1/8 has full normal rank on both residue roots, exact unit; vertical 3/8 rank four, comparing its exact bounded tangent in the pole chart next.

D2: drop q after the exact division by h in all 31 rows through F3. Two-link coordinates give the affine high columns (11 short, V,U,hEta). Rank drop ideal with stage-5/6 rows is exactly d=c=0 at 65521. Full-rank residue tests close d=1/8,1/24,1/32 (including every intersection with ell=0), d=0 with ell unit, and ell=0 with d unit. This leaves d=a=c=0 on ell=0, where the projected quotient has rank 13 at sample points and zero residual after unit eliminations. See c1_*.txt; no ratio bound needed in excluded cases.

D3: sample EC9 and M60 component decompositions in price_faces.txt; F end belongs to positive-dimensional components and the first-divided g,tau derivative has rank zero in all its incident M60 charts. Write pricing.md.

No cluster requests. Sequential local runs in progress as logged.
