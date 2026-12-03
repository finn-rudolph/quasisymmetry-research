"""(B) spec: hF = 0, x = pi xi, l = pi la, z = rho ze with pi = k^-r, rho = k^q (r, q ring symbols).
xi has no correction symbols: D xi follows from the slope equation D x = -x^2 + z/k."""
from fractions import Fraction
from engine import Engine


def build(G, eng):
    pi, pii, rho, kapi = G["pi"], G["pii"], G["rho"], G["kapi"]
    xi, la, r = G["xi"], G["la"], G["r"]
    ze = G.get("ze", eng.R.constant(0))
    l = pi * la
    return {"x": pi * xi, "l": l, "z": rho * ze,
            "Drules": {"xi": -pi * xi ** 2 + pii * rho * kapi ** 2 * ze + r * pi * la * xi},
            "fix": {"hF": eng.R.constant(0)}}


STAGE2 = {"hFF": "0", "hFFF": "0", "hFFFF": "0", "lFF": "-omF**2 + 6*omF - 12",
          "mFFF": "2*omF**3 - 18*omF**2 + 54*omF - 48",
          "mFFG": "-4*lFG*omF + 10*lFG - 2*omF**2*omG + 8*omF*omG - 6*omG"}


KEEP = set()


def stage2_fix(G):
    env = dict(G)
    return {k: eval(v, {}, env) if v != "0" else None for k, v in STAGE2.items() if k not in KEEP}


def make(NC=8, NJ=7, zero_z=False, stage2=False):
    def b(G, eng):
        s = build(G, eng)
        if zero_z:
            s["z"] = eng.R.constant(0)
            s["Drules"]["xi"] = -G["pi"] * G["xi"] ** 2 + G["r"] * G["pi"] * G["la"] * G["xi"]
        if stage2:
            for k, v in stage2_fix(G).items():
                s["fix"][k] = eng.R.constant(0) if v is None else v
        return s
    funcs = [("xi", 0), ("la", NC)] + ([] if zero_z else [("ze", NC)])
    return Engine([("pi", "-r"), ("rho", "q")], funcs, ["r", "q"], b, NJ)
