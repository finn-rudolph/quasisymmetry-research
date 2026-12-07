"""M158: the slope row of the quadrupole charts by hand (from D x = h - x^2 + b t z, z = s(4q - 2x + l) - b t, and the
curve derivative D x = -(l/2) theta x, whose limit group is (m/2) L X at (0,1,1,0)), against engine2c.py's 'S'.
Usage: swarm/sw run M158 swarm/M158/fan/slope3c.py
"""
import sys

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL
import engine2c as E2C

G = FL.G
ok_all = True
for ch in ("c", "d", "c0", "d0"):
    s = 1 if ch in ("c", "c0") else -1
    h, X, L, Z, b, m = G["h"], G["X"], G["L"], G["Z"], G["b"], G["m"]
    S = {(0, 0, 0, 0): -h, (-2, 0, 0, 1): -4 * s * b * Z, (-2, 0, 1, 0): -s * b * L, (-4, 0, 0, 0): b ** 2}
    if not ch.endswith("0"):
        S.update({(0, 1, 1, 0): m * L * X * FL.fmpq(1, 2), (0, 2, 0, 0): X ** 2, (-2, 1, 0, 0): 2 * s * b * X})
    E = {k: v for k, v in E2C.groups(ch, [], log=lambda s_: None)["S"].items() if v != 0}
    ok = E == S
    ok_all &= ok
    print(f"[{ch}] slope row: hand {len(S)} groups, engine2c {len(E)} groups, equal: {ok}")
    if not ok:
        print("   hand:", {k: str(v) for k, v in S.items()})
        print("   e2c :", {k: str(v) for k, v in E.items()})
print("SLOPE ROWS AGREE" if ok_all else "DISAGREEMENT")
