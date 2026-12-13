"""B=0, V not zero. The first-pair clock identity strengthens the N row."""
from shift import load
from first_p import Expansion,sp
from P_matrix import Matrix,monoms,primitive,fmpz_mat
from qslib import singular as sg
from flint import fmpq


def section():
    q=load()
    q.vars=q.vars[:7]
    zero=dict(c=0,m=0)
    q.FF={k:q.FF[k].subs(zero) for k in q.vars}
    q.R0=q.R0.subs(zero)
    q.N0=q.N0.subs(zero)
    return q


def weighted(T,p):
    # Use the target from X159's membership.py, here with N instead of H.
    X,Y,V,W,d,h=T.ctx.gens()
    wt=(1,1,2,2,3,100)
    M=Matrix()
    M.prime=p
    I={m:i for i,m in enumerate(monoms(15,wt))}
    M.n=len(I)
    M.columns=[]
    reps=[]
    for j,row in enumerate(T.by,1):
        for v in row:
            if not v:continue
            a,b=primitive(v)
            assert {sum(i*l for i,l in zip(w,wt)) for w in a}=={j}
            for m in monoms(15-j,wt):
                M.columns.append({I[tuple(i+l for i,l in zip(w,m))]:z for w,z in a.items()})
                reps.append((v,m,b))
    target=d**4*(54*d+Y**3)
    vec={I[m]:int(h) for m,h in target.to_dict().items()}
    P,Q=M.independent(vec)
    print('weight 15',p,M.n,len(M.columns),'pivots',len(P),flush=True)
    L=fmpz_mat([[M.columns[j].get(i,0) for j in P] for i in Q])
    R=fmpz_mat([[vec.get(i,0)] for i in Q])
    sol=L.solve(R)
    total=T.zero
    for i,j in enumerate(P):
        v,m,b=reps[j]
        total+=v*T.ctx.from_dict({m:sol[i,0]*b})
    assert total==target
    print('full identity over Q checked',total,flush=True)


def check(N=12):
    q=section()
    q.P=True
    q.spec(3)
    q.P=False
    for g in [1,2,3]:q.spec(g)
    q.point=lambda *args:dict(y=-4,v=1,a=1,b=sp.Rational(5,3),s=-sp.Rational(10,9),
                             z=sp.Rational(32,27),u=sp.Rational(32,27))
    T=Expansion(q,1,1)
    M,L=T.M[:7,:],T.M[7:,:]
    ker=sp.Matrix.vstack(*[L*M**i for i in range(7)]).nullspace()
    if ker:
        K=sp.Matrix.hstack(*ker)
        piv=K.T.rref()[1]
        poly=sp.factor((K[piv,:].inv()*(M*K)[piv,:]).charpoly().as_expr())
        print('Q* spectrum',poly,flush=True)
        assert poly==sp.Symbol('lambda')+2
    else:print('Q* no tangent',flush=True)
    q=section()
    for g in [2,3,0]:
        q.P=not g
        T=Expansion(q,N if not g else 7,g or 3)
        X,Y,V,W,d,h=T.ctx.gens()
        T.free={2:{1:[('z',d)]},3:{1:[('y',Y)],2:[('z',d)],3:[('v',V)]},
                0:{1:[('y',Y),('s',X)],2:[('v',V),('a',W)],3:[('z',d)]}}[g]
        T.solve(False)
        env=dict(d=1)
        if not g:
            for p in [65521,65519]:weighted(T,p)
            env=dict(Y=1,d=fmpq(-1,54))
        vals=[f.subs(env) for f in T.rows if f.subs(env)]
        print('point',g,'defects',len(vals),'first',str(vals[0])[:200],flush=True)
        if g==2:
            assert vals[0]==T.one*203/1920
            continue
        ns=['W','V','X'] if g==0 else ['V','Y']
        assert all(nm in ns or i<=0 for f in vals for nm,i in zip(T.names,f.degrees()))
        code=sg.ring(0,ns,order='dp')+'\n'
        code+='ideal ii='+',\n'.join(map(str,vals))+';\noption(redSB);ideal gg=std(ii);\n'
        code+=sg.emit('dim','dim(gg)')+sg.emit('basis','gg')
        res=sg.run(code,timeout=60,max_rss_gb=1.4)
        if not res.ok:
            print('incomplete',res.reason,res.output[-180:],flush=True)
            raise SystemExit(3)
        print('dim',res.value('dim'),'basis',res.value('basis')[:460],flush=True)
        if g==3:assert res.value('basis')=='1'
        else:assert set(res.value('basis').split(','))=={'3*X+2','V','16*W+1'}
    a,b,y,t,s,V=[q.g[k] for k in 'a b y v s z'.split()]
    dy=2*(1+y/4)*y
    b0=2+y/12
    env=dict(a=-y/4,b=b0,v=q.one,s=dy/12+(-y/4-b0)*b0,u=-y**3/54,z=-y**3/54)
    for k,h in env.items():
        assert q.map(q.FF[k],**env)==h.derivative(q.idx['y'])*dy
    assert not q.map(q.R0,**env)
    assert not q.map(q.N0,**env)
    print('curve checked')


if __name__=='__main__':check()
