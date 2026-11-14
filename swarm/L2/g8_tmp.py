from tower import Tower, fig8_guess, report
import jax.numpy as jnp, numpy as np
for nf in (6, 10, 14):
    for mu in (0.05, 0.1, 0.2):
        tw = Tower(1, nf, meq=3*nf)
        C, info = fig8_guess(tw, h=0.5, mu=mu)
        x = tw.pack(C, np.zeros(tw.nlam))
        n, g = report(tw, jnp.array(x))
        print(nf, mu, f'{n:.2e}', {k: f'{v:.1e}' for k, v in g.items()}, info if nf == 6 else '')
