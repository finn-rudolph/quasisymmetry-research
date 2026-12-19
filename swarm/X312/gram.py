"""Fixed-disk form of the V recurrence on the affine family of X157.

Use via affine.py. The independent variables here are x,z, where z means
the unsheared disk coordinate y. The symbol b in the coefficient ring is
the slope of KX divided by R. The Hessian coefficient self.b is always 1.
"""
from swarm.X157.disk import Ring, Disk


class Affine(Disk):
    def __init__(self):
        self.kind, self.L, self.top = "V", False, 4
        names = "x z w q R U b I P P1 A1 P2 A2 a d e j"
        names += " " + " ".join(f"H{i-j}{j}" for i in range(4, 6) for j in range(i+1))
        Ring.__init__(self, names)
        self.x, self.z, w, q, R, U, b, I = self.get("x z w q R U b I")
        self.rules = [w*w*q+q-1, R*U-1]
        self.der.update(w=b*R, q=-2*b*R*w*q**2)
        assert not self.D(self.rules[0])
        self.K, self.r = (1+w*w)*U, q*R
        self.s, self.h, self.b, self.ib = self.zero, self.zero, self.one, self.one
        self.i = I-(1+b)*R/2
        self.make_H()
        self.H = {i: self.sub(z, d=0, H31=0) for i, z in self.H.items()}
        self.sources()
        self.e3 = (self.zero, self.zero, self.one)
        self.vec, self.W, self.col, self.rows = {}, {0: self.e3}, {}, {}
        self.put(1, (self.x, self.z, self.zero))
        assert not self.jac(0) and not self.norm(1) and not self.curl(1)

    def action(self, V, j):
        n, v, t = V
        q = self.q[j]
        b, w, R = self.get("b w R")
        K = self.K
        i = self.i

        def adv(f):
            return (q*self.D(f)+self.diff(self.H[j+2], "x")*self.diff(f, "z")
                    - self.diff(self.H[j+2], "z")*self.diff(f, "x"))

        return tuple(self.red(z) for z in (adv(n)+q*(i*w*n-(i*K+b)*v+K*t),
                                            adv(v)+q*(i*R*n-i*w*v+w*t), adv(t)-q*n))

    def dot(self, A, B):
        w, R = self.get("w R")
        return (R*A[0]*B[0]-w*(A[0]*B[1]+A[1]*B[0])
                + self.K*A[1]*B[1]+A[2]*B[2])

