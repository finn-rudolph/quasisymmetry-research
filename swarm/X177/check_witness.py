"""Internal exact checks of the proposed L control and the G=0 V test.
Run with SW_THREADS=1 SW_CORES=0-3 swarm/sw run X177 /path/to/check_witness.py
from a checkout with the project virtual environment.
"""
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X157"))
from disk import Disk
from lrod import Rod


def binormal():
    t, a = s.symbols("t a", positive=True)
    z = s.Symbol("z")
    r = t - 1
    base = r**2/8
    radial = (base + s.Rational(3, 2) * ((t**2/2+t)*s.log(t)-5*t**2/4+t+s.Rational(1, 4))
              - 3*(t*s.log(t)-t+1)*z**2 + z**4)
    harmonic = r*z**2 - r**2/4 + (t*s.log(t)-t+1)/2

    def twice(f):
        return s.simplify(s.integrate((t-a)*f.subs(t, a), (a, 1, t)))

    c2 = twice(45*r**2/(4*t))
    c0 = twice(-c2/(2*t))
    sixth = t*z**6 - 15*r**2*z**4/4 + c2*z**2 + c0
    psi = (radial+base+harmonic)/2 + 4*sixth
    assert s.simplify(4*t*s.diff(psi, t, 2)+s.diff(psi, z, 2)-t) == 0
    print("4 t Ψ_tt + Ψ_zz = t")
    # The varying a below represents a bounded correction to the minimizing path.
    path = 1-2*z**2+a*z**4
    expansion = s.series(psi.subs(t, path), z, 0, 8)
    print("Ψ at r=-2z²+a z⁴:", expansion)
    assert s.expand(expansion.removeO()) == 4*z**6/3
    assert s.series(s.diff(psi, t).subs(t, path), z, 0, 4).removeO() == 0
    assert s.diff(psi, t, 2).subs({t: 1, z: 0}) == s.Rational(1, 4)
    # r has weight two and z has weight one. x=|B|-1 has principal part -r/2.
    F = (1+4*t*s.diff(psi, t)**2+s.diff(psi, z)**2)/t
    subst = {t: 1-2*a*z**2}
    assert s.series(F.subs(subst), z, 0, 4).removeO() == 1+2*a*z**2
    H = s.series(psi.subs(subst), z, 0, 6).removeO()
    assert s.expand(H - (a-1)**2*z**4/2) == 0
    print("H leading weighted part (x-y²)²/2: h=1 e=-2 H04=1/2")


def transverse():
    l = s.Symbol("l", real=True)
    w = 1+l**2
    k = s.sqrt(w)
    tilt = l/w
    tau = -1/w
    assert s.simplify(s.diff(tilt, l)+tilt**2+1/w**2+2*tau/w) == 0
    assert s.simplify(s.diff(k, l)/k-tilt) == 0 and tau+1/w == 0
    assert s.simplify(s.diff(k, l, 2)-1/k**3) == 0
    d = Disk("V", 3, bc=1)
    d.run()
    # p=T=0 identically, so all of their jets vanish.
    vals = {v: 0 for v in d.names if v not in ("K", "r", "X")}
    vals.update(e=2, H22=d.one/2)
    assert not d.sub(d.rows[2, 0], **vals)
    assert not d.sub(d.rows[3, 2], **vals)
    assert d.sub(d.rows[3, 0], **vals) == 2*d.r
    print("V G=0 moving arc: Riccati, R20=R32=0, R30=2/K")


def wave():
    d = Rod(3)
    d.run()
    vals = dict(I=0, H=0, E=3*d.one/2, c=1, P=-9, a=0)
    vals.update({f"H{4-i}{i}": 0 for i in range(5)})
    for pair in [(2, 1), (3, 1), (3, 2)]:
        assert not d.sub(d.rows[pair], **vals)
    print("L v=0 c=1 E=3/2 I=0 P=-9: R21=R31=R32=0 after Df solves")


if __name__ == "__main__":
    binormal()
    transverse()
    wave()
