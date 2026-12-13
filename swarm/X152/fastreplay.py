"""Internal replay with X153/review/fast_check's separate series engine."""
from clockP import unused
from swarm.X153.review import fast_check as q

def replay():
    r,rows=q.build()
    names='S nu ni A t R H Z d w'.split()+r.names[r.idx['b20']:]
    ctx=q.fmpq_mpoly_ctx.get(names)
    q.one,q.zero=ctx.constant(1),ctx.constant(0)
    q.idx={s:i for i,s in enumerate(names)}
    q.g=g=dict(zip(names,ctx.gens()))
    for key in names[:10]:
        setattr(q,'n' if key=='nu' else key,g[key])
    q.rows={}
    n,ni,d,S,R,H=[g[k] for k in 'nu ni d S R H'.split()]
    B=g['b20']
    zero,one=q.zero,q.one
    sub=dict(b11=zero,b02=B+(d-7)/12,pp=2-4*B+2*(B+(d-7)/12)-d,
             c30=g['c12']-ni*g['j2']/5-d*d/120-d/10+13*one/40,c03=g['c21'])
    q.prepare(r,rows,sub)
    X,V,U=[zero,n*S],[one,zero],[zero,g['t']]
    top={}
    for k,out in q.solve(X,V,U,9):
        want={7:'N',8:'NM',9:'M'}.get(k,'')
        if not want:continue
        check=q.coefficients(X,V,U,want)
        for j in want:
            f=check[j].subs({'w':0})
            top[j+str(k)]=ctx.from_dict({m:c for m,c in f.to_dict().items()
                                if m[q.idx['R']]+m[q.idx['H']]>=2})
            print(j,k,top[j+str(k)],flush=True)
    assert top['M8']==36*S*n*R**2-12*R*H
    assert all(all(e[q.idx['R']]+e[q.idx['H']]==2 for e in f.to_dict()) for f in top.values())
    def ev(f):
        return q.red(f.compose(*(3*S*n*R if name=='H' else g[name] for name in names)))
    a=ev(top['N7'])
    b=ev(top['N8']-88*top['M9']/25)
    assert a==-32*S*n*R**2/5
    assert b==4303*n**2*R**2/175
    print('Replay with Z free:',a,b,'PASS')

if __name__=='__main__':
    try:replay()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
