STATUS 12:27 | now: writing a_proof.md (A) and b_proof.md (B); then optional (C) zeros of k | since last: (A) families U, U1, U10, U2b/u(+0), B, B0, B2b/u(+0) all run: survivors exactly X73's alternatives 1-3 with refinements; (B) cert final | next: proofs, then (C)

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
- (A) `a_fam.py <family>` -> `a_<family>.txt`. Families: U (x unbounded, z dependent): only d = m, X + mL = 0
  survives -> U1 (z independent, q < 1+2m): survivors m = 1/2 (q < 0, q = 0: T in {-9, 583/5}; q = 1/2:
  T = -57904/3711, omF = -145/8, S = (64-29T)/16) and q = m > 1/2 with Z = +-(2m+1)X/m -> small Frenet component
  families U2b/U2u (+0): all excluded. U10 (z == 0): m = 1/2, T in {-9, 583/5}. B (x bounded, z indep.): d<0 needs
  a0 = 0; d = 0: (L-2X)^2(L-X) at q <= 0, (L-2X)(3L-4X), (L-2X)(Z^2-4) at q = 1/2; 0<q<1/2, 1/2<q<1, q = 1
  excluded; d = 1/2: L^2 = -1 with q = 0 or q < -1/2; q = d > 1/2: L^2 = Z^2 -> B2b/B2u (+0): all excluded.
  B0 (z == 0) as B. All match X73; refinement: alt 3 needs q <= 0 or q = 1/2 (or z == 0).
- Pitfalls met: D(0) in the engine (a component == 0) tripped the correction assertion; fixed.
