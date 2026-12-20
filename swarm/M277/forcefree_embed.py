"""M277. The closed force-free member of x31 certified in forcefree_certify.txt is embedded (no self-intersection).

Run: swarm/sw run M277 swarm/M277/forcefree_embed.py > swarm/M277/forcefree_embed.txt

X31's test (swarm/X31/embedding_arb.py, same integrator `step`, same argument), applied to the WHOLE box of
forcefree_certify.txt, so it holds for the member inside it:
 - the scaled curve (arclength t = om l, three cells, total length 3 pi) is cut into M cells of width h; every point
   of a cell is within h/2 of the cell centre (unit speed);
 - cells that are not equal or cyclic neighbours have centres further apart than h, so they are disjoint;
 - on equal or neighbouring cells the arclength separation is < 2h and |T'| <= max(a, b) < 3, so the tangent turns
   by less than 6h < 1 and the curve is a graph there.
The cyclic structure uses that the member is closed after three cells (forcefree_certify.txt, X31's closure proof).
Evidence level: interval arithmetic (Arb, 80 digits), internally checked; relies on X31's integrator and tail bound.
"""
import sys
import time

from flint import arb

sys.path.insert(0, "swarm/X31")
import embedding_arb as EA  # sets ctx.dps = 80

T0 = time.time()
# the box of forcefree_certify.txt (centres and radii as there)
a = arb("2.140434107921469907804628348", "1e-20")
b = arb("0.5544058631890631635157625873", "1e-20")
rho = arb("-0.3182774992224553673027939476", "1.000001e-24")
assert 0 < b and b < a and a < 3 and abs(rho) < arb("1/2")
for M in (256, 512):
    h = 3 * arb.pi() / M
    y = [arb(z) for z in [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]]
    y = EA.step(y, a, b, rho, arb(0), h / 2)
    centers = [y[:3]]
    for i in range(1, M):
        y = EA.step(y, a, b, rho, (arb(i) - arb("1/2")) * h, h)
        centers.append(y[:3])
    failed = []
    minratio = arb(10000)
    mind2 = arb(10000)
    checked = 0
    for i in range(M):
        for j in range(i + 1, M):
            delta = min(j - i, M - (j - i))
            if delta < 2:
                continue
            ds = sum(((centers[i][k] - centers[j][k]) ** 2 for k in range(3)), arb(0))
            checked += 1
            if not ds > h * h:
                failed.append([i, j, str(ds)])
            ratio = ds / (h * h)
            if ratio < minratio:
                minratio = ratio
            if delta > M // 8 and ds < mind2:
                mind2 = ds
    ok = (not failed) and bool(6 * h < 1)
    print(f"M = {M} cells, h = {h.str(12)}: pairs checked {checked}, failed {len(failed)}")
    print("   min |c_i - c_j|^2 / h^2 over non-neighbouring cells =", minratio.str(20), "(> 1 needed)")
    print("   6 h =", (6 * h).str(12), "(< 1 needed); tangent monotonicity lower bound 1 - (6h)^2/2 =", (1 - (6 * h) ** 2 / 2).str(12))
    print("   diagnostic: min distance of cell centres more than M/8 cells apart, in t =", mind2.sqrt().str(12),
          "; radius of the last centre:", max(c.rad() for c in centers[-1]).str(5))
    print("   ", "CERTIFIED EMBEDDED" if ok else "not certified at this M", f"({time.time() - T0:.0f} s)", flush=True)
    if ok:
        break
assert ok
