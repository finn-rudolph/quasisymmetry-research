"""M141 EngineNum (M23) with the Jacobian computed by homogeneous pieces.

Adapted from swarm/M23/engine_p.py. The literal determinant of the whole
truncated sum exceeds 2GB before its terms above degree n-1 are discarded.
A_i B_j C_m contributes only at i+j+m=n+1.
"""
from swarm.M141.lane.level5 import EngineNum
from itertools import permutations

class HomogeneousEngine(EngineNum):
    def reconstruct(self, n):
        V = self.V
        Z = self.q * self.bS[n - 2]
        for k in range(1, n):
            Z = Z - k * self.dot(self.D(n - k), V[k])
        Z = self.red(Z) / n
        X = 2 * self.dphi(Z) + self.nu * self.T(Z)
        jj, qp = 1, self.q
        while 2 * jj < n:
            X = X + self.iota[2 * jj] * qp * self.T(V[n - 2 * jj][2])
            jj += 1
            qp = qp * self.q
        for k in range(1, n):
            X = X + self.dot(self.D(k), self.F(n - k))
        X = X - self.GS[n]
        X = self.red(X * self.g['L']) / 2
        iu, iv = self.idx['u'], self.idx['v']
        Jlow = self.zero
        for i in range(1,n):
            for j in range(1,n):
                m=n+1-i-j
                if m<0 or m>=n: continue
                A=[z.derivative(iu) for z in V[i]]
                B=[z.derivative(iv) for z in V[j]]
                C=self.F(m) if m else [self.zero,self.zero,self.one]
                for a,b,c in permutations(range(3)):
                    sign=1 if (b-a)%3==1 else -1
                    Jlow+=sign*self.red(self.red(A[a]*B[b])*C[c])
        H = self.S[n - 1] - Jlow - self.red(self.d * X.derivative(iu)) + self.red(self.b * X.derivative(iv))
        H = self.red(H)
        Y = self.red(self.d * H.integral(iv))
        return [X, Y, Z]
