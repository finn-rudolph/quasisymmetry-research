# Last updated 2026-11-26 23:53 by X47
"""Cancel proportional boundary rows over Q[z] and divide by t; each added row is necessary on t != 0."""
import sys,pickle
from pathlib import Path
from scaled import scale,polynomials
from qslib import singular
def deflate(ctx,gs):
    t,u,v,z=ctx.gens()
    known=[z,8*z-1,24*z-1,32*z-1,t]
    def strip(f):
        for h in known:
            while f and not f%h:
                f=f/h
        return f/f.leading_coefficient() if f else f
    rows=[strip(f) for f in gs]
    extra=[]
    for i,f in enumerate(rows):
        a=f.subs({'t':0})
        for g in rows[:i]:
            b=g.subs({'t':0})
            div=a.gcd(b)
            A=a/div; B=b/div
            if max(A.total_degree(),B.total_degree())>3:
                continue
            d=strip(B*f-A*g)
            if d and d not in rows+extra:
                extra.append(d)
    return rows+extra
if __name__=='__main__':
    _,_,ps=polynomials(sys.argv[1])
    ctx,qs=scale(ps)
    rows=deflate(ctx,qs[:-1])
    print('rows',len(rows),'new',[(len(f),f.degrees()) for f in rows[len(qs)-1:]],flush=True)
    out=Path(sys.argv[2])
    out.write_bytes(pickle.dumps(([str(g) for g in ctx.gens()],[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in rows])))
    scr=[singular.ring(65521,['t','u','v']),singular.ideal([f.subs({'z':177}) for f in rows],char=65521),'ideal B=std(I);',singular.emit('B','string(B)')]
    ans=singular.run('\n'.join(scr),cores='4-7',timeout=40,max_rss_gb=2.5)
    print(ans.summary(),ans.values if ans.ok else ans.reason)
    if not ans.ok: raise SystemExit(3)
