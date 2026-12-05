# Fork O log (ordinary.md)
Sat  5 Dec 10:30:53 EST 2026
- scalar_angular.py review: 24 s, 140 MB, identical to ordinary_scalars_review.txt
- ordinary_transport.py review 2 3: 6 s, 142 MB (no committed transcript of this main; hashes in transport_rerun.txt)
- ordinary_reduce.py review 2 3 witness 0: 11 s, 143 MB, identical to ordinary_witness.txt
- minor_rur.py review 0: 5 s python (+Singular), identical to minor_rur_r.txt
- minor_field.py review minor_rur_r.txt: 9 s, identical to minor_field_exact.txt
- own_f.py (own fixed-valuation chart, eng.py rows via X84 review c2/c3 libraries; X=1, o=4-F0): f_H, f_c_sum, f_d_difference agree exactly with the lane's graded f at (r,h)=(2,3),(3,5),(-3,1/2); position-independent; z_1 agrees (3/16, 1/6, 1/2). 3-4 s each. Files own_f_*.txt, lane_f.txt
- own_T.py: own transport T (own z1, w1, n1, own g and d g; lane f_r,f_h) equals the lane's T_H, T_c_sum, T_d_difference (top position degree, at (c,d)=(2,3)) exactly at (r,h)=(2,3),(3,5),(-3,1/2),(1/3,-2); w1 = z1(h,r) confirmed. ~23 s each. Files own_T_*.txt
- alt_equations.py (lane code path, decisive tests with P, C_+, C_- only, no C_0): P == projected T_H exactly; r-bound with C_+,C_- has the same factors [1,1,1,2,30]; low factors admissible h degree 0; degree-30 factor: norm witnesses with C_+ alone (residue 62301) and C_- alone (54561) at p=65521, rate image 53235; minor: gcd(T_H,DH) has o-degree 2 and drops to 0 with each of T_c_sum, T_d_difference, T_DH. 20 s.
- w1_exact.py: in the lane's Free field, w1 (first coefficient of t^2D^2d on the W graph) = z1(h,r) exactly; static V-field zero. wdet.py: lane W determinant in (n,z) = -(h+1)(r+1)(4hr+h+r)(3hr-h-r-1)/(65536 c^3 d^2) (full and graded): only guard factors and a position monomial.
- alt_equations.py (rerun with extra lines): on the minor gcd(T_H, T_c_sum) and gcd(T_H, T_d_difference) are already 1 (o-degree 0); DH is proportional to T_H there (gcd degree 2).
- ordinary_reduce.py review 2 3 minor 0: 4 s, identical to ordinary_minor.txt (length 30, dimension 0, char 0).
- All ordinary.md evidence files are tracked in git.

## Summary
Reproduction: 9 lane transcripts byte-identical (both raw tables), each under 35 s, < 150 MB python (+Singular).
Own engine (eng.py rows, X84 referee chart A_own, no lane chart code): f_H, f_c_sum, f_d_difference exact at 3 rate
pairs; transports T_H, T_c_sum, T_d_difference exact (top position degree at (2,3)) at 4 rate pairs; z1 at 4 pairs;
w1 = z1(h,r) exact (lane field, symbolic). Certificate logic of the mod-p norm witness checked: sound.
Robustness: the complement and the minor both close without C_0 (= transport of D_eH30) and without DH:
P = projected T_H exactly; with P, C_+, C_- the r-bound is the same degree 35; witnesses with C_+ alone (62301) and
C_- alone (54561); on the minor gcd(T_H, T_c_sum) = gcd(T_H, T_d_difference) = 1.
Inputs not checked here: rates complex scalars (X84 REVIEW_3 V6, accepted in outline; needed for the off-minor
branch only, the minor scheme is zero-dimensional over Q), X78 reduction, K0 = 0 (X84, derived on this chart).
