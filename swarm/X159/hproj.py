"""H2 projected quadratic rows."""
from hfnormal import *
def combine(q,M,forms):
    out=[]
    for row in M.tolist():
        out.append(sum((qq(v)*f for v,f in zip(row,forms) if v),q.zero))
    return out
def basis(q,rows):
    # rational span for arbitrary profiles.
    d=[f.to_dict() for f in rows if f]
    if not d:return []
    mon=sorted(set().union(*(set(r) for r in d)),key=lambda m:(sum(int(b)*q.wt.get(s,0) for s,b in zip(q.names,m)),int(m[q.idx['m']]),m))
    M=sp.Matrix([[sp.Rational(str(t.get(m,0))) for m in mon] for t in d])
    U,idx=M.rref()
    return [q.ctx.from_dict({m:fmpq(int(v.p),int(v.q)) for m,v in zip(mon,r) if v}) for r in U[:len(idx),:].tolist()]
