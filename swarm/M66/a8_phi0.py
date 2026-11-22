# Last updated 2026-11-22 01:29 by M66 (Claude Fable 5.2)
"""M66 a8: the stage-4 condition Phi_0 at a general axis-type 3-jet, explicitly (it starts the tower
[z^k] Phi_k = xi^k Phi_0 / k!, k = 0..6, whose members k = 4, 5, 6 are the top functionals of stages 8, 9, 10)."""
from m66lib import *
E = Engine(4, verbose=False)
print('Phi_0 = 0 solved for the y^3 stream coordinate: t3 = %s' % E.t3)
chi, u = E.bg3
cc = bysp(chi)
cu = [bysp(w) for w in u]
print('level-3 coefficients of the background in terms of the coordinates:')
for nm, d_ in (('chi', cc), ('u_x', cu[0]), ('u_y', cu[1]), ('u_z', cu[2])):
    deg = 3 if nm == 'chi' else 2
    for m in mons(deg):
        if m in d_ and not d_[m].is_zero():
            s_ = str(d_[m])
            print('   [%s] %s = %s' % (''.join(v * e for v, e in zip('xyz', m)), nm, s_ if len(s_) < 200 else s_[:200] + '...'))
