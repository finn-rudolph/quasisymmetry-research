"""M147 brief writer's first test (internally checked, not evidence for the graph).

1. X88's raw-row engine: the 7-coordinate field D on the fixed-w_0 quotient (t, c, d, a, u, v, eta) is solved from
   the raw C3 and W11 rows with pivots 16cd/t and 32cd only, and the eight fixed-profile rows are Laurent
   polynomials with only t, c, d inverted. So a germ orbit with K Kb Q Qb != 0 satisfies the eight rows pointwise and
   they pass to its Zariski closure with no slope guard Da Db != 0 (step s6 of M142 is not needed for that passage).
2. M142's interface check (never run before: the runner rejected the ID T1R): the flux convention and the level-2
   identity omega a' + 2 omega tau / kappa^2 = omega^2 |z|^2 - h_F with Im z = 1/kappa^2 (endgame; with a' = 0 and
   tau = 0 it gives h_F = omega^2 |z|^2 > 0, the stronger form's last line).

Run: SW_MEM_GB=1 swarm/sw run M147 swarm/M147/brief/first_test.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X88"))
sys.path.insert(0, str(ROOT / "swarm/M142/review"))

import raw  # noqa: E402
import interfaces  # noqa: E402


def check_laurent():
    ring, field = raw.solve_field()
    allowed = set(ring.names) | {"t", "c", "d"}
    for name, terms in field.items():
        for mon, _ in terms:
            for var, power in mon:
                assert var in allowed, (name, var)
                assert power >= 0 or var in ("t", "c", "d"), (name, var, power)
    for name in ("C3", "L4_W11", *raw.OUTPUT):
        _, terms = raw.row(name)
        for mon, _ in terms:
            for var, power in mon:
                assert power >= 0 or var in ("t", "c", "d"), (name, var, power)
    print("field D and the eight rows: Laurent in t, c, d only; no other denominator")


if __name__ == "__main__":
    raw.audit()
    check_laurent()
    interfaces.check_flux()
    interfaces.check_quotient()
    print("FIRST TEST PASSED")
