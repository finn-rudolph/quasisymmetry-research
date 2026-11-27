Last updated 2026-11-27 12:19 by X49

Status: Stage A original raw-graph gate fails. The highest-block quotient
excludes every (h,s) corner point with raw levels 3–7 integral, including
arbitrary level-8 poles. Earlier poles still require a chart. Stage B
local runs are in progress. No cluster requests.

MISSION.md and PRIOR_ART.md describe the lane. The exact raw export
(raw49.py) gives the guarded residue sheet verified by Singular, versus
the earlier msolve run. symbol49.py derives the exact rank-drop ideal on
the sheet (unit at 65521) and the order-two obstruction in k8v1. The
highest-block quotient high49.py is an exact replacement: Y =
s*k8v0-(2h+s)*k8v1+beta*k8v6 and T=h*k8v6 are integral when the lower
coordinates are. The quotient has linear residue sheet, full Jacobian
on it at 65521, and the checked exact graph s=0, k3v0=-g1/12-h^3/3, all
other graph normals zero. The former nonsmoothness has a level-8 gauge
explanation. Earlier poles and their effect on pricing remain.

The g1-edge tests use exact cross-product multipliers (edge49.py) and
rank-one elimination (rankone49.py). Gamma_V is a rational graph over
h; the multiplier scheme has length eight over Q and mod 65521 and row
0's W pivot works everywhere mod p on it. Full projective quadratic
tests and z-unit restoration are running; reduce the base before
testing if DRL is slow. The X47 fans all reran byte-for-byte, with hashes
to record in the final evidence manifest.
