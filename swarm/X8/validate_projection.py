"""Norm and directional-Jacobian audit of the compressed vacuum residual."""
import json
import numpy as np
import jax
import jax.numpy as jnp
from vacuum_tower import VacuumTower, vacuumize
from nae import NAE, initial_guess
from m10tools import symmetrize

rng = np.random.default_rng(294)
for N, nf in [(2, 2), (3, 3), (4, 3), (5, 3)]:
    pr = VacuumTower(N, nf)
    p = symmetrize(vacuumize(initial_guess(pr, [1, .045], [0, -.045], -.9)), pr)
    z = pr.pack(p)
    z = z + .002*rng.standard_normal(len(z))
    direction = rng.standard_normal(len(z))
    f = jax.jit(lambda z: pr.residual(pr.unpack(z)))
    raw = jax.jit(lambda z: NAE.residual(pr, pr.unpack(z)))
    r, dr = jax.jvp(f, (jnp.array(z),), (jnp.array(direction),))
    rr, drr = jax.jvp(raw, (jnp.array(z),), (jnp.array(direction),))
    err = abs(np.linalg.norm(r)/np.linalg.norm(rr)-1)
    derr = abs(np.linalg.norm(dr)/np.linalg.norm(drr)-1)
    high = VacuumTower(N, nf, oversample=2)
    rh = high.residual(pr.unpack(z))
    griderr = np.linalg.norm(np.array(r)-np.array(rh))
    assert max(err, derr, griderr) < 1e-11
    print(json.dumps(dict(N=N, nf=nf, nvar=len(z), nres=len(r), raw=len(rr),
                          norm_error=err, derivative_norm_error=derr,
                          double_grid_error=griderr)), flush=True)
    jax.clear_caches()
