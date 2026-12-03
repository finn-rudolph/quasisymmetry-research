STATUS 12:45 | now: final review and hand back | since last: optional (A) parts checked (a_coroll.py: hFF formula, hFFF count, elliptic corollary = X73 exactly); result.md written | next: sync, hand back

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
- (C) `c_fam.py <family>` -> `c_<family>.txt` (orders in rho = 1/k, slice2d sign_a = -1). CU: only d = m, X = mL
  -> CU1: only q = m (cancelling quadrupole) -> CU2b/u(+0): stage 1 leaves t < -m with omG = 0; stage 2
  (`--omG0`, omG fixed in the ring) excludes all. CB: A = 0 (q < d) excluded; q = d needs A = +-1 -> b = x -+ rho:
  CB3 (0 < n < 1, C3 -n(3d+n)(2d+n-1)) and CB4 (b bounded) all excluded. C1: faces divisible by H, H != 0
  inconsistent, faces/H basis = X73's (8A^5-25A^3+17A+108B, (A^2-1)^3). No disagreement.
