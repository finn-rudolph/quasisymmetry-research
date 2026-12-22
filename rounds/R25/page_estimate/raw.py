"""Raw typeset pages (11 pt amsart, 450 words of prose a page) of every candidate source file."""
import json, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
F = """X162/geometry X162/disk X162/proof X162/force_free X162/fields X156/moments X156/rigidity X157/disk X157/transverse X157/algebraic
X157/poles X157/bounded X157/fast X157/linear X157/lproject X157/lsurface X157/lcurve X157/constant X153/theorem X153/directions X153/horizon X153/lifts
X153/boundary X153/fast X153/G_algebraic X158/algebraicity X158/theorem X158/places X158/conics X151/endpoints X151/finite_poles X151/pole_edges X151/zero_places
X151/infinity X151/affine X151/spin X151/mixed X151/algebraic_rigidity X151/level5 X87/zeros X87/poles X85/constant_curvature X152/algebraic X152/rates
X152/spin X152/vanish X152/poles X152/global X152/sinusoid X152/mixed X152/firstplaces X152/ordinaryfirst X152/branch X152/exception X152/regular X152/fourier
X165/norm X161/theorem X161/rows X161/slopes X161/growing X161/slow X161/matrix X165/high_spin X165/projection X165/second X165/endpoint
X313/route X313/evaluation X313/certificates X313/statements/DefiniteReduction X313/statements/ProjectedPressureRows X313/statements/ClockAndCubicP5 X324/NL1a X324/NL1b X324/LOWER M329/NL2a M329/NL2b
X312/conics X312/scalar X28/higher_order_reduction X28/pressure_terminal X28/theorem
X154/circle X154/continuation X154/rank_one X154/zero_hessian X154/cylindrical X154/flat X154/flat_record X154/flat_orbit X154/flat_frame X154/flat_dispersion X154/flat_modes X154/angular_jet
X168/orbit X168/amplitude X168/rotation X155/continuation X155/determinant X155/geometry X165/magnetic_time
M181/proof M287/proof X186/proof X186/rotation X186/sources M186/result
M280/proofs/B4.1 M280/proofs/B4.2 M280/proofs/B4.3 M280/proofs/B4.4 M280/proofs/B4.5 M280/proofs/B4.5_shear M280/proofs/B4.5_expansions M280/proofs/B4.5_E1b M280/proofs/B4.5_E2b M280/proofs/B4.5_O4 M280/proofs/B4.5_J1""".split()
items = {f.replace('/', '+').replace('_', '-'): m.src(('swarm/' + f + '.md', None, None)) for f in F}
pg = m.typeset(items, 'raw')
out = {}
for f in F:
    k = f.replace('/', '+').replace('_', '-')
    out[f] = (round(pg.get(k, -1), 2),) + m.counts(items[k])
    print('%-42s %6.2f pages  words %5d inline %4d displays %3d rows %3d' % ((f,) + out[f]))
print('latex errors', pg['_errors'])
