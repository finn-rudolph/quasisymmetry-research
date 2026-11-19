import sys, numpy as np
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_poly
S = '/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M57/'
P, Dc, Cm, degs = cl.per_prime(S + 'xc_nat_%d.npz' % cl.PRIMES[2], 12)
Dline = nmod_poly(Dc, P)
Z = np.load(S + 'D_nat.npz'); assert int(Z['P']) == P
D = Z['D']
h = nmod_poly([3, 2], P); g = nmod_poly([P - 7, 5], P)
hp = [nmod_poly([1], P)]; gp = [nmod_poly([1], P)]
for k in range(D.shape[0]): hp.append(hp[-1] * h)
for k in range(D.shape[1]): gp.append(gp[-1] * g)
R = nmod_poly([0], P)
for a, b in np.argwhere(D != 0):
    R += hp[a] * gp[b] * int(D[a, b])
R = R * pow(int(R.coeffs()[-1]), -1, P)
print('line D degree', Dline.degree(), 'restricted bivariate D degree', R.degree(), 'equal (monic):', R == Dline)
