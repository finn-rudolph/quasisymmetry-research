"""M300: why do perturbed conic orbits fail?  The residual of 16 starts (3 % relative perturbation of the conic) with
48, 96, 192, 384 steps, and the minimum of |K| and |Q| along the orbit."""
import sys

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import shoot as S  # noqa: E402

np.set_printoptions(linewidth=160)
uc = S.conic_u()
rng = np.random.default_rng(3)
U0 = uc[None] * (1 + 0.03 * rng.normal(size=(16, 9)))
for ns in (48, 96, 192, 384):
    with np.errstate(all='ignore'):
        r, kn, Ys, Xi = S.run(U0, False, deflate=False, nstep=ns, want_orbit=True)
    print('%3d steps: max |row| per start: %s' % (ns, np.array2string(np.max(np.abs(r), axis=1), precision=1)))
    print('           min |K| along the orbit: %s' % np.array2string(np.min(np.abs(Ys[:, 0]), axis=0), precision=3))
    print('           min |Q| along the orbit: %s' % np.array2string(np.min(np.abs(Ys[:, 2]), axis=0), precision=3))
