"""Sparse elimination over Q[t], followed by ranks on exceptional factors."""
import argparse
from collections import Counter
import json
from pathlib import Path
from time import monotonic

from flint import fmpq_poly as QP
from pencil import matrix, solovev


def nonzero_factor(q):
    return q.monic() if hasattr(q, 'monic') else q / q.leading_coefficient()


def inverse_mod(q, modulus):
    g, a, _ = q.xgcd(modulus)
    assert g.degree() == 0
    return (a / g[0]) % modulus


def eliminate(rows, cols, target, modulus=None, verbose=False):
    # Arbitrary row/column pivot orders preserve rank on all specializations
    # on which every pivot is defined and nonzero. In generic elimination a
    # row's common factors are recorded before removing them.
    start = monotonic()
    rows = {i:dict(row) for i,row in enumerate(rows) if row}
    guards = set()
    def guard(q):
        if q.degree() > 0:
            for f, _ in q.factor()[1]:
                guards.add(tuple(str(s) for s in nonzero_factor(f).coeffs()))
    def report(n):
        print(json.dumps(dict(pivots=n, rows=len(rows), entries=sum(map(len,rows.values())),
                              guard_count=len(guards), seconds=round(monotonic()-start,2))),flush=True)
    def prepare(row):
        if modulus is not None:
            for j in list(row):
                row[j] %= modulus
                if not row[j]:
                    del row[j]
        if not row:
            return
        common = next(iter(row.values()))
        if modulus is None:
            for v in row.values():
                if not common.degree():
                    break
                common = common.gcd(v)
            guard(common)
        if modulus is not None or common.degree()==0:
            return
        for j,v in row.items():
            row[j] = v // common
    for i,row in list(rows.items()):
        prepare(row)
        if not row:
            del rows[i]
    count = 0
    while rows and count < target:
        counts = Counter(j for row in rows.values() for j in row)
        best = None
        for i, row in rows.items():
            for j, val in row.items():
                # Prefer a unit, then degree, then Markowitz fill.
                score = (val.degree(), (len(row)-1)*(counts[j]-1), len(row)+counts[j])
                if best is None or score < best[0]:
                    best = score,i,j
        _,i,j = best
        row = rows.pop(i)
        pivot = row.pop(j)
        if modulus is not None:
            inv = inverse_mod(pivot, modulus)
            row = {k:(v*inv)%modulus for k,v in row.items()}
        elif pivot.degree()==0:
            row = {k:v/pivot[0] for k,v in row.items()}
        else:
            guard(pivot)
        for k, other in list(rows.items()):
            if j not in other:
                continue
            val = other.pop(j)
            if modulus is None and pivot.degree()>0:
                other = {h:v*pivot for h,v in other.items()}
                rows[k] = other
            for h, v in row.items():
                t = other.get(h,QP())-val*v
                if t:
                    other[h] = t
                else:
                    other.pop(h,None)
            prepare(other)
            if not other:
                del rows[k]
        count += 1
        if verbose and (count%50==0 or count>=target-4):
            report(count)
    return count, sorted(guards)


def run():
    from flint import fmpq
    parser = argparse.ArgumentParser()
    parser.add_argument('--zc',default='0')
    parser.add_argument('--rc',default='1')
    parser.add_argument('--toroidal',default='1')
    parser.add_argument('--level',type=int,default=9)
    parser.add_argument('--verbose',action='store_true')
    args=parser.parse_args()
    rows, cols = matrix(solovev(fmpq(args.rc),fmpq(args.zc),fmpq(args.toroidal)),args.level-1)
    target = cols-(args.level+14)
    print(json.dumps(dict(columns=cols,rows=len(rows),target=target,
                          max_input_degree=max(v.degree() for row in rows for v in row.values()))),flush=True)
    rank, guards = eliminate(rows, cols, target, verbose=args.verbose)
    print(json.dumps(dict(generic_rank_lower_bound=rank,guards=guards)),flush=True)
    if rank!=target:
        raise SystemExit(3)
    for coeff in guards:
        f=QP([fmpq(v) for v in coeff])
        r, _ = eliminate(rows, cols, target, modulus=f)
        print(json.dumps(dict(factor=coeff,rank=r,excess=target-r)),flush=True)
    print(json.dumps(dict(done=True,centre=[args.rc,args.zc],toroidal=args.toroidal)),flush=True)


if __name__=='__main__':
    run()
