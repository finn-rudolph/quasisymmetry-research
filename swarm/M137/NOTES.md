STATUS 13:33 | now: (B) cert b_cert.py nearly final (all r<=1/4 strata excluded but corner; r>1/4 stage 2 leaves r=1/2 interior, r=1 line vertex); starting (A) families U, U1, B | since last: engine, strata, certificate | next: (A) runs, b_proof.md

# M137 notes

Start 11:48, limit 15:48 (3 Dec 2026).

## Plan
- Engine: Frenet section K = Kb = sqrt k (X75 referee's), x = k^-r xi, l = k^-r la, z = k^q ze independent;
  Dx eliminated by the slope equation (so xi carries no correction symbols); corrections E^j la, E^j ze symbolic.
- (B): tropical cells of the (r,q) domain r>0, q<=1-2r, plus z == 0; faces per cell.
- (A): extend exponents.

## Results so far
- (B) `b_cert.py` -> `b_cert.txt` (exact over Q, internally checked): every stratum of the (r,q) domain decided.
  Stage 1 (constants free): every stratum with r <= 1/4 excluded except the corner (1/4,1/2); simpler than X75:
  the interior V = 0 for 0 < r < 1/3, q < min(2r, 1-2r) dies on the single N face (2r^2-r-2 resp. (r-2)(2r-1)^2).
  Stage 2 (r > 1/4, hFF=hFFF=hFFFF=0, lFF, mFFF substituted in the ring, mFFG free): survivors only r = 1/2
  interior (X = L/2, omF = 4, q < 0) and the line vertex r = 1, q = -1. The interior r = 1 (V = 0) is excluded
  by C3+H03+H04 faces (stronger than X75). z == 0: `b_zero.py`.
- Pitfall met: sympy.Integer(1/2) == 0 (fixed); decide() must test that a fixed root's slice meets the stratum.
