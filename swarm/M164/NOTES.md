STATUS 21:03 | now: Part 1, cofactor certificate for (G) | since last: launch; liftstd of all 8 rows (block order) hit 1.6 GB at 6 min | next: subset {H30,W30,W31,H41} (in both row sets; block std over Q 31 s, = conic)

# M164 notes

## Part 1 (certificate of (G))
- Certificate format chosen: three elements h1,h2,h3 of I (explicit cofactors over Q[r]) whose leading forms over
  Q(r) (dp, u>v>z) are u, v, z^2 with leading coefficients nonzero in Q[r]. Then V(h1,h2,h3) has at most 2 points
  over closure of C(r) (solve h2 for v, h1 for u, h3 is then a quadratic in z with nonzero top coefficient), and
  the conic (1) gives 2 distinct points of V(I) (discriminant 8(r^2-1) != 0). Hence V(I) = conic. No Groebner
  theory needed by the referee: expansion of three identities + substitution of (1).
- liftstd, all eight rows, block order (dp(3),dp(1)) over Q: killed at 1.6 GB after 364 s (cert/liftstd_block.py).
- Subset {H30,W30,W31,H41}: in both the 8-row and M160's 7-row set. Block std over Q: 31 s, 24 elements, vdim 2,
  equals the conic over Q(r) (cert/probe.py). Mod p screening (brief/subsets.txt) also has {H30,W30,W31,H40},
  {H30,W30,W31,H43} giving the conic; {H30,W30,W31,H42}, {..,H44}: vdim 8.
