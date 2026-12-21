"""Numerical signs for a rotational shear pulse, using magnetic time."""
import sys
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as j
from seed_probe import maps, dt, mean, rot, dot, integ, seed, derivative


def H(x):
    t, u = dt(x), rot(x)
    R = dot(u, u)
    M = mean(1/R)
    w = 1/(dot(t, t)*R-dot(t, u)**2)
    B = mean(w)
    D = mean(w/R)
    theta = 1+D/M**3
    r = integ(B-w)
    s = integ((w-D/M)/(M*R))
    return (t*r[:,None]+u*s[:,None])/(2*theta)


def signs(e, k, n=160):
    x = seed(e, k, n)
    D, Q, G, A, r = maps(x)
    V = H(x)
    d = lambda y:maps(y)[0]
    g = lambda y:maps(y)[2]
    GD = lambda y:derivative(d, y, g(y))
    W = derivative(H, x, G)-derivative(g, x, V)
    AD = derivative(d, x, A)
    WD = derivative(d, x, W)
    HD = derivative(d, x, V)
    R = derivative(GD, x, W)-derivative(GD, x, A)*WD/AD
    Z = derivative(lambda y:maps(y)[3], x, G)-derivative(g, x, A)
    zd = derivative(d, x, Z)
    print(f"k={k:4.2f} e={e:.4f} AD={AD: .6f} HD={HD: .6f} WD={WD: .6f} R={R: .6f} "
          f"slope={r:.6f} k1={zd+r: .6f}",flush=True)


if __name__ == "__main__":
    for k in (.45,.7,.8,.9,1.,1.1,1.3,1.5,2.,2.5):
        for e in (.2,1/3,min(.45,.75/(1+k*k)**.5)):
            signs(e,k)
