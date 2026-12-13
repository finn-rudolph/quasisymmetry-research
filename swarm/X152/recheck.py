"""Extra internal replay. Adapted from X153/review/sections.py."""
from clockP import modified,Matrix
from end2 import Lift
from swarm.X153.review.sections import substitute
from flint import fmpq_mat


def replay(G,case):
    M=Matrix()
    M.setup(G,case,14+case,prime=65519)
    i,j=(8,7) if case==1 else (14,2)
    target=M.g['X']**i*M.g['Y']**j
    row=M.idx[next(iter(target.to_dict()))]
    cols,rows=M.independent({row:1})
    a=fmpq_mat(len(rows),len(cols))
    y=fmpq_mat(len(rows),1)
    for r,ri in enumerate(rows):
        y[r,0]=int(ri==row)
        for col,ci in enumerate(cols):
            a[r,col]=M.columns[ci].get(ri,0)
    print('solving',len(cols),'over Q',flush=True)
    coeff=a.solve(y)
    copies=[{} for _ in M.pol]
    for c,ci in enumerate(cols):
        gen,m,scale=M.slots[ci]
        copies[gen][m]=coeff[c,0]*scale
    mul=[M.ctx.from_dict(d) for d in copies]
    diff=target-sum((u*f for u,f in zip(mul,M.pol)),M.ctx.constant(0))
    qt,rem=divmod(diff,M.pol[4])
    assert not rem
    mul[4]+=qt
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    undo=[d*Y*X**(3-case) if v=='d' else G.g[v] for v in M.vs]
    diff=target.compose(*undo)-sum((u.compose(*undo)*f for u,f in zip(mul,G.F) if u),G.zero)
    if case==1:
        assert not diff.subs({'V':0})
    else:
        qt,rem=divmod(diff,G.extra[1])
        assert not rem and qt*G.extra[1]==diff
    print('verified exact identity',target,'in original slots, case',case,flush=True)


def check():
    G=modified(11)
    L=Lift('u')
    L.lift()
    a,b,t=(L.g[k] for k in ('a','b','v'))
    # Apply the polynomial vector field to N before the series substitution.
    H=L.D(L.N0,L.FF)+(7*a-5*b*t)*L.N0
    substitute(L,L.FF,[(L.R0,G.red),(H,G.NR)],G,2)
    assert G.F==[f.compose(*(G.extra[1] if j=='W' else G.g[j] for j in G.names))
                 for f in G.red+G.NR]
    for case in (1,2):
        replay(G,case)


if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)

