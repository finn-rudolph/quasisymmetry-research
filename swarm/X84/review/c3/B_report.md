Fork B (1 < p < 2, speed_faces.md) summary, as returned to the referee:

1. Cone list for 1<p<2: ACCEPTED (o != 4: region I / F = L tie p = 2 delta / strict speed-leading; o = 4: centre
   leading (four_a), A = L tie (four_la, [1]), strict speed-leading).
2. Strict speed-leading axial sheet: accepted in outline. Own fixed-valuation T_P unit at (3/2,0), (5/4,1/2),
   (4/3,2/3) o=4; at (3/2,1/2) own route (X from H30, root 32cV): H4 rows at q^6 prop. to (24 w4 - 1) [= lane's
   24o - 97], then T_X at q^2 = 2048 c^2 V^2 (32 c K0 + 2 w4 - 1) -> K0 = 0, w4 = 1/2, incompatible. Stable orders
   7, 8 (B_axial_7.txt 349 s, B_axial_8_num.txt 198 s; the order-6 run was under-determined, superseded).
   Lane's -32(3o-2)/3 not reproduced directly (different route, also incompatible).
3. Strict speed-leading affine sheet -> m = p - 1, a/j = 256/9: accepted in outline. delta=1: all five H4 rows on
   the W30 graph carry (256 cV - 9X) at p = 4/3, 3/2, 5/3; delta != 1 lowest coefficients units ((5/4,1/2): H41 at
   q^9 = 27 V^3 X/(2d) after K0 = 0; (3/2,0): 384 V^4 c/d). o=4 cubic forms (8V - 5X^2), (12V - 7X^2) at (4/3,2/3).
   Third W30 root w = 1/24 dies (T_P = 1/(1152c) at q^2).
4. Separated F/L tie: accepted in outline (reproduced minors ((f-1)^2), -4kf/3, GB [1], gcd 8(3f+1)^2(4f-1); own
   sample at (4/3,2/3) killed at 1 GB, unfinished).
5. Exceptional ratios f = -1/3, 1, 1/4: CLAIM (reruns identical, read; no own re-derivation).
6. Equal-correction conditions at p = 3/2: ACCEPTED. Own: X from H42 (lane H41); H30 q^5, H41 q^8, H43 q^8 give a
   rank-3 linear system in (K0 c y, w4 y, y), y = (cV)^2: unique K0 c y = 0, w4 = 249/352 (o = 1657/352),
   y = -297/370688, no transcendence needed (B_last_conditions_8.txt 114 s). p = 4/3: H30 lowest -V unit;
   p = 5/3: H30, H41 give 32768 cK0 + 2304 w4 - 297 and 73728 cK0 + 35840 w4 - 23625 (= lane's j-entries),
   incompatible by transcendence. New: H40 at q^8 adds omF lGG + mFGG = 0 there.
7. Last point (3/2,1/2): ACCEPTED. X from H42, V from H30, both orientations: T_X = -764060/294849,
   T_V = -796821/(8386816 c) at q^2 (B_last_final_8.txt 115 s, _reflect 72 s); precision: v(dH30/dP) = 2,
   v(dH42/dP) = 3, v(dH30/dX) = 5 (B_last_sens_6.txt).
Errors (minor): speed_faces.md:71 precision argument omits the P-derivative orders (they hold); :49 intermediate
wording; speed_last.py hard-codes o, K0, sigma^2 (certifies only the final obstruction; verdict 6 fills it).
Reruns: all 21 transcripts identical (B_TIMES.txt). Killed/unfinished runs at 1 GB listed in the report: none used.
B_axial_7_num.txt has a wrong T_P line (substitution bug fixed later); its T_X line is right.
