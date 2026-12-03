"""Find characteristic-zero leading monomials using modular rows and support bounds.

For each active row, 'possible' contains every monomial its exact but unevaluated
lift could have. A modular pivot certifies a nonzero rational pivot. Every row
possibly touching that column is eliminated, including rows with zero modular
coefficient. If no pivot exists, affected rows cannot certify a later pivot and
are dropped. All accepted leading monomials therefore occur over Q. Reaching
the constant monomial proves the ideal is the unit ideal in characteristic zero.

Usage on the generated fixed slice's char-zero primitive integer file. The
degree and pair caps choose candidate operations only.
"""

import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np
from qslib.msolve import parse_input


class Ring:
    def __init__(self, weights, D):
        self.w = weights
        self.D = D
        self.mons = []
        def visit(exponents, degree):
            if len(exponents)==len(weights):
                self.mons.append(tuple(exponents))
                return
            w = weights[len(exponents)]
            for i in range((D-degree)//w+1):
                visit(exponents+[i], degree+w*i)
        visit([],0)
        def order(m):
            return sum(u*v for u,v in zip(m,weights)), tuple(-i for i in reversed(m))
        self.mons.sort(key=order)
        self.idx = {e:i for i,e in enumerate(self.mons)}
        self.degs = [order(e)[0] for e in self.mons]
        self.ends = [sum(v<=k for v in self.degs) for k in range(D+1)]
        self.shifts = {}

    def shift(self, q):
        if q not in self.shifts:
            d = sum(u*v for u,v in zip(q,self.w))
            idx = self.idx
            self.shifts[q] = np.array([idx[tuple(a+b for a,b in zip(e,q))]
                                       for e in self.mons[:self.ends[self.D-d]]],dtype=np.intp)
        return self.shifts[q]


class Engine:
    def __init__(self, ring, p, batch_limit):
        self.R, self.p, self.cap = ring, p, batch_limit
        self.G = []
        self.installed = {}
        self.red = {}
        self.failed = 0
        self.nextpairs = {}
        self.attempts = 0

    def install(self, v, s):
        k = len(s)-1
        assert v[-1] and s[-1] and k not in self.red
        v = v*pow(int(v[-1]),-1,self.p)%self.p
        e = self.R.mons[k]
        t = len(self.G)
        self.G.append((k,v,s))
        self.installed[k] = t
        for q in self.R.mons[:self.R.ends[self.R.D-self.R.degs[k]]]:
            j = self.R.idx[tuple(a+b for a,b in zip(q,e))]
            before = self.red.get(j)
            if before is None or k == j:
                self.red[j] = (t, q)
        for j, (l, _, _) in enumerate(self.G[:-1]):
            f = self.R.mons[l]
            if not any(a*b for a,b in zip(e,f)):
                continue
            meet = tuple(max(a,b) for a,b in zip(e,f))
            if meet in self.R.idx:
                idx = self.R.idx[meet]
                self.nextpairs.setdefault(idx,[]).append((t,j))

    def copy_multiple(self, v, s, t, q, sign=1):
        k, row, possible = self.G[t]
        ids = self.R.shift(q)[:k+1]
        v[ids] += sign*row
        s[ids] |= possible

    def reduce_batch(self, inp, degree):
        if not inp:
            return
        W = self.R.ends[degree]
        n = len(inp)
        v = np.zeros((n,W),dtype=np.int64)
        s = np.zeros((n,W),dtype=bool)
        for i, item in enumerate(inp):
            if isinstance(item, dict):
                for e,c in item.items():
                    j = self.R.idx[e]
                    s[i,j] = True
                    v[i,j] = int(c.numerator)*pow(int(c.denominator),-1,self.p)%self.p
            else:
                idx,t,j = item
                lm = self.R.mons[idx]
                for obj,sign in ((t,1),(j,-1)):
                    mm = self.R.mons[self.G[obj][0]]
                    q = tuple(a-b for a,b in zip(lm,mm))
                    self.copy_multiple(v[i],s[i],obj,q,sign)
                v[i] %= self.p
                assert v[i,idx] == 0
                s[i,idx] = False  # exact cancellation between two monic terms
        active = np.ones(n,dtype=bool)
        for j in range(W-1,-1,-1):
            touched = np.flatnonzero(active & s[:,j])
            if not len(touched):
                continue
            if j in self.red:
                t, q = self.red[j]
                _, row, pos = self.G[t]
                ids = self.R.shift(q)[:len(row)]
                pv = np.zeros(j+1,dtype=np.int64)
                ps = np.zeros(j+1,dtype=bool)
                pv[ids] = row
                ps[ids] = pos
                assert pv[j] == 1
            else:
                usable = touched[v[touched,j]!=0]
                if not len(usable):
                    active[touched] = False
                    self.failed += len(touched)
                    continue
                k = usable[0]
                self.install(v[k,:j+1],s[k,:j+1].copy())
                _, pv, ps = self.G[-1]
                active[k] = False
                touched = touched[touched!=k]
            if j and len(touched):
                # Union is required even when the coefficient of the lifted
                # row reduces to zero in the residue field.
                s[touched,:j] |= ps[:j]
                nz = touched[v[touched,j]!=0]
                if len(nz):
                    v[nz,:j] = (v[nz,:j]-v[nz,j,None]*pv[None,:j])%self.p
            s[touched,j] = False
            v[touched,j] = 0
            if not active.any():
                break

    def run(self, polys, max_rounds):
        polys = sorted(polys,key=lambda f:max(self.R.degs[self.R.idx[e]] for e in f))
        for f in polys:
            d = max(self.R.degs[self.R.idx[e]] for e in f)
            self.reduce_batch([f],d)
        for it in range(1,max_rounds+1):
            if not self.nextpairs or 0 in self.red:
                break
            low = min(self.R.degs[j] for j in self.nextpairs)
            pairs = []
            for k in sorted(list(self.nextpairs)):
                if len(pairs) >= self.cap or self.R.degs[k]>low:
                    break
                pool = self.nextpairs.pop(k)
                take = min(self.cap-len(pairs),len(pool))
                pairs.extend((k,*v) for v in pool[:take])
                if take < len(pool):
                    self.nextpairs[k] = pool[take:]
            before = len(self.G)
            t = time.time()
            self.reduce_batch(pairs,low)
            self.attempts += len(pairs)
            print(json.dumps(dict(round=it, degree=low, pairs=len(pairs), new=len(self.G)-before,
                                  total=len(self.G), failed=self.failed, secs=round(time.time()-t,2))),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--prime",default=40009,type=int)
    ap.add_argument("--weights",default="1,1,1,1,1,1")
    ap.add_argument("--D",default=9,type=int)
    ap.add_argument("--batch",default=256,type=int)
    ap.add_argument("--rounds",default=100,type=int)
    args=ap.parse_args()
    inp=parse_input(Path(args.input).read_text())
    assert inp.char==0
    ring=Ring(list(map(int,args.weights.split(","))),args.D)
    engine=Engine(ring,args.prime,args.batch)
    active=[f for f in inp.polys if all(e in ring.idx for e in f)]
    engine.run(active,args.rounds)
    success=0 in engine.red
    print("constant certified",success,"relations",len(engine.G),"pairs",engine.attempts,flush=True)
    if not success:
        print("UNFINISHED: this bounded set of modular pivot operations did not certify a constant.")
        return 3
    return 0


if __name__=="__main__":
    raise SystemExit(main())
