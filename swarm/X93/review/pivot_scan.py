"""Referee scan (X93 review): M152/M155 `pivot` keeps a hypothesis's old inverse symbol after transforming it.

At the point, pivot maps a hypothesis h of degree d > 0 in x to h' with h'(P) = m(P)^d h(P), m the pivot unit.
The generator h' i_h - 1 then holds at P only if i_h can be re-chosen as 1/h', i.e. if i_h is not already pinned
by another constraint (an equation, the pivot remainder, another hypothesis). This scan runs every certificate
with its own checker and lists each pivot that changes a hypothesis, with m != 1, and whether i_h is pinned.
Run: SW_CORES=0-3 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw run X93 swarm/X93/review/pivot_scan.py
"""
import contextlib
import importlib.util
import io
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def checker(lane):
    spec = importlib.util.spec_from_file_location(f"check_{lane}", ROOT / f"swarm/{lane}/check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Checker


def scan(Base, path):
    found = []

    class Scan(Base):
        def units(self, nonzero):
            self._nz, self._pre = nonzero, []
            return super().units(nonzero)

        def transform(self, f, i, roc, m):
            nz = getattr(self, "_nz", {})
            hyp = next(((n, iv) for n, (h, iv) in nz.items() if h is f), None)
            if hyp is None:
                self._pre.append(f)
            elif f.degrees()[i] > 0:
                n, iv = hyp
                j = self.vars.index(iv)
                occ = lambda p: p != 0 and p.degrees()[j] > 0
                pinned = [w for w, ps in (("equation", self._pre), ("remainder", [roc]),
                                          ("other hypothesis", [h for k, (h, _) in nz.items() if k != n]))
                          if any(occ(p) for p in ps)]
                found.append((self.vars[i], n, iv, str(m), m != self.ctx.constant(1), pinned))
            return super().transform(f, i, roc, m)

    chk = Scan(path)
    buf = io.StringIO()
    t0 = time.time()
    try:
        with contextlib.redirect_stdout(buf):
            chk.run()
        status = "ran"
    except SystemExit as e:
        status = f"exit {e.code}"
    except Exception as e:  # report and go on
        status = f"error {type(e).__name__}: {e}"
    last = [l for l in buf.getvalue().splitlines() if l.startswith(("PASS", "FAIL", "INCOMPLETE"))]
    return status, (last[-1][:60] if last else "-"), found, time.time() - t0


def main():
    for lane in ("M152", "M155"):
        Base = checker(lane)
        for path in sorted((ROOT / f"swarm/{lane}/cert").glob("*.json")):
            status, verdict, found, secs = scan(Base, path)
            risky = [f for f in found if f[4] and f[5]]
            print(f"{lane}/{path.name}: {status}; {verdict}; {len(found)} hypothesis changes by pivots, "
                  f"{sum(1 for f in found if f[4])} with unit != 1, {len(risky)} with unit != 1 and pinned inverse "
                  f"({secs:.0f} s)", flush=True)
            for x, n, iv, m, nontriv, pinned in found:
                if nontriv:
                    print(f"    pivot on {x}: hypothesis {n} (inverse {iv}), unit {m}, inverse pinned by: "
                          f"{', '.join(pinned) or 'nothing'}", flush=True)
    sys.exit(0)


if __name__ == "__main__":
    main()
