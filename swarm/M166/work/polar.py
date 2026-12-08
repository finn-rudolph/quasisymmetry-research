"""M166: plant a point P of the polar locus in Z(kappa) mod p, then (optionally) run the 15 pair cuts of Z(kappa).

Modes:
  a   : B_3^a, Da = 0 (c = (hF - a^2)/(2 dl t)), Db != 0; P in Z(kappa) needs r in Im A (one condition, solved for eta);
        the high constants then form an affine line: a random point of it.
  b   : B_3^b, Db = 0 (d = (b^2 - hF)/(2 dl t), b = a + dl t), Da != 0; as in a.
  b2  : B_2, Da = Db = 0 (a = c + d - dl t/2, hF = a^2 + 2 dl t c); report rank A, then as in a.
Usage: swarm/sw run M166 swarm/M166/work/polar.py MODE SEED [p] [run]   (run = 1: also the 15 pairs)
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402


def rank_mod(M, p):
    return flint.nmod_mat([[x % p for x in r] for r in M], p).rank()


def det_mod(M, p):
    return int(flint.nmod_mat([[x % p for x in r] for r in M], p).det())


def solve_affine_line(B, n, p, rnd):
    """all solutions hi of B hi = -n (mod p) when consistent: particular + kernel; returns a random solution and the
    kernel dimension."""
    M = flint.nmod_mat([[x % p for x in r] for r in B], p)
    rhs = [(-x) % p for x in n]
    # rref of augmented
    aug = flint.nmod_mat([[B[i][j] % p for j in range(6)] + [rhs[i]] for i in range(6)], p)
    R, rk = aug.rref()
    piv = []
    r = 0
    for j in range(7):
        if r < rk and int(R[r, j]) != 0:
            piv.append(j); r += 1
    assert 6 not in piv, "inconsistent"
    free = [j for j in range(6) if j not in piv]
    sol = [0] * 6
    fv = {j: rnd.randrange(1, p) for j in free}
    for j in free:
        sol[j] = fv[j]
    for i, pj in enumerate(piv):
        s = int(R[i, 6])
        for j in free:
            s -= int(R[i, j]) * fv[j]
        sol[pj] = s % p
    return sol, len(free)


def main():
    mode = sys.argv[1]
    seed = int(sys.argv[2])
    p = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
    run = len(sys.argv) > 4 and sys.argv[4] == "1"
    rnd = random.Random(seed)
    t0 = time.time()
    for attempt in range(50):
        low = {k: rnd.randrange(1, p) for k in L.LOW}
        P = {x: rnd.randrange(1, p) for x in ("t", "c", "d", "a", "u", "v")}
        dl, t = low["dl"], P["t"]
        if mode == "a":
            P["c"] = (low["hF"] - P["a"] ** 2) * L.inv(2 * dl * t, p) % p
        elif mode == "b":
            b = (P["a"] + dl * t) % p
            P["d"] = (b * b - low["hF"]) * L.inv(2 * dl * t, p) % p
        elif mode == "b2":
            P["a"] = (P["c"] + P["d"] - dl * t * L.inv(2, p)) % p
            low["hF"] = (P["a"] ** 2 + 2 * dl * t * P["c"]) % p
        else:
            raise SystemExit("mode a, b or b2")
        if P["c"] == 0 or P["d"] == 0:
            continue
        Da = (low["hF"] - P["a"] ** 2 - 2 * dl * t * P["c"]) % p
        b = (P["a"] + dl * t) % p
        Db = (low["hF"] - b * b + 2 * dl * t * P["d"]) % p
        # left kernel of B (it lives on the rows R1,R2,DR1,DR2 and depends on t,c,d,a only): lambda_k . n(P) = 0
        P["e"] = 0
        B, n = L.affine_system(P, low, p)
        rB = rank_mod(B, p)
        BT = flint.nmod_mat([[B[i][j] % p for i in range(6)] for j in range(6)], p)
        R, rk = BT.rref()
        piv = []; r = 0
        for j in range(6):
            if r < rk and int(R[r, j]) != 0:
                piv.append(j); r += 1
        lams = []
        for f in [j for j in range(6) if j not in piv]:
            lam = [0] * 6; lam[f] = 1
            for i, pj in enumerate(piv):
                lam[pj] = (-int(R[i, f])) % p
            lams.append(lam)
        print("attempt %d: Da = %d, Db = %d, rank B = %d (rank A = %d); left kernel supports %s" % (
            attempt, Da, Db, rB, rB - 2, [[i for i in range(6) if l[i]] for l in lams]))
        S, Rs = L.sym()
        unk = ("e",) if len(lams) == 1 else ("e", "u")
        ctx = flint.nmod_mpoly_ctx.get(unk, ordering=flint.Ordering.lex, modulus=p)
        assign = {k: v for k, v in P.items() if k not in unk}; assign.update(low)
        assign.update({k: 0 for k in L.HI})
        nv = [L.specialize(Rs[k][0], S.names, assign, unk, p, ctx) for k in L.NAMES]
        fs = [sum((nv[i] * lam[i] for i in range(6)), ctx.from_dict({})) for lam in lams]
        print("  consistency polynomials in %s: degrees %s" % (unk, [f.degrees() for f in fs]))
        if len(fs) == 1:
            uni = flint.nmod_poly([0], p)
            cs = {ex[0]: int(co) for ex, co in zip(fs[0].monoms(), fs[0].coeffs())}
            uni = flint.nmod_poly([cs.get(k, 0) for k in range(max(cs) + 1)], p)
            roots = [int(r) for r, m in uni.roots()]
            if not roots:
                print("  no root in F_p; next attempt"); continue
            P["e"] = roots[0]
        else:
            rs = fs[0].resultant(fs[1], "e")
            cs = {ex[1]: int(co) for ex, co in zip(rs.monoms(), rs.coeffs())}
            uni = flint.nmod_poly([cs.get(k, 0) for k in range(max(cs) + 1)], p)
            print("  resultant in u: degree %d" % uni.degree())
            ok = False
            for ru, m in uni.roots():
                ru = int(ru)
                g0 = [f.subs({"u": ru}) if hasattr(f, "subs") else None for f in fs]
                # univariate in e
                def to_uni(f):
                    d = {}
                    for ex, co in zip(f.monoms(), f.coeffs()):
                        d[ex[0]] = (d.get(ex[0], 0) + int(co) * pow(ru, ex[1], p)) % p
                    return flint.nmod_poly([d.get(k, 0) for k in range(max(d) + 1 if d else 1)], p)
                g = to_uni(fs[0]).gcd(to_uni(fs[1]))
                if g.degree() >= 1:
                    rts = [int(r) for r, m in g.roots()]
                    if rts:
                        P["u"] = ru; P["e"] = rts[0]; ok = True; break
            if not ok:
                print("  no common root in F_p; next attempt"); continue
        B, n = L.affine_system(P, low, p)
        hi, kd = solve_affine_line(B, n, p, rnd)
        kappa = dict(low); kappa.update(dict(zip(L.HI, hi)))
        chk = L.check_point(kappa, P, p)
        print("  eta root %d; solution space of the high constants: dim %d; generators at P: %s" % (P["e"], kd, chk))
        assert all(x == 0 for x in chk)
        break
    else:
        raise SystemExit("no point found")
    print("KAPPA", " ".join("%s=%d" % (k, kappa[k]) for k in L.CONST))
    print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
    print("prep %.1f s" % (time.time() - t0), flush=True)
    if run:
        r = L.all_pairs(kappa, p, seed=seed, tag="polar%s%d" % (mode, seed), log=lambda s: print(s, flush=True))
        bad = [k for k, v in r.items() if v != "UNIT"]
        print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad))
        if any(r[k] == "UNFINISHED" for k in r):
            sys.exit(3)


if __name__ == "__main__":
    main()
