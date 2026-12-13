from normal import *
def low_data(d=6,N=10):
    v=Expand();v.init(1,0,2)
    env=dict(m=0,c=0,y=0)
    v.field={j:f.subs(env) for j,f in v.field.items()}
    v.R=v.R.subs(env)
    v.jets(d,N)
    v.inputs=[f.subs(env) for f in v.inputs]
    v.solve(d)
    f=Path(__file__).with_name(f'R_low_{d}_{N}.txt')
    f.write_text(json.dumps([str(q) for q in v.rems])+'\n')
def combine(N=10,deg=6):
    B=Basis(4,N)
    file=Path(__file__).with_name(f'R_low_{deg}_{N}.txt')
    low=[fmpq_mpoly(h,B.ctx) for h in json.loads(file.read_text())]
    for i,h in enumerate(low):
        diff=h-B.rows[i].subs(dict(m=0,c=0))
        a=group(B,diff,u=1,v=1,H=1)
        w=group(B,diff,u=1,v=1,H=2)
        assert all(j>4 or min(group(B,p,u=1,v=1,H=2))>deg for j,p in a.items())
        B.rows[i]+=sum((f for j,f in a.items() if j>4),B.ctx.constant(0))
    Q=Normal(B.names)
    V=rref3(B)
    R=[Q.convert(f) for f in V]
    g=Q.g
    H=g['H']
    Z=H*H+g['d']**2*g['W']**2*g['n']**2/144
    C=[]
    for i,f in enumerate(R):
        h=sum((p for j,p in group(Q,f,u=1,v=1,H=1,c=1,W=1).items() if j==3),Q.ctx.constant(0))
        if i>=2:
            m,rem=divmod(h,Z)
            assert not rem
            f=Q.red(f-m*R[0])
        C.append(Q.red(f,p=True))
    return Q,C

def inspect():
    q,V=combine()
    u,v,H,W,P,d=sy.symbols('u v H W P d')
    polys=[]
    for i,f in enumerate(V):
        a=q.parts(f)
        k=min(a)
        front=q.initial(a[k])
        h=sy.expand(as_sy(q,front,dict(n=1,ni=1,H=H-(u**2+7*v**2)/3)))
        polys.append(h)
        print(i,k,len(a[k]),len(front),sy.factor(h),flush=True)
    print('rank5')
    vals=polys[1:7]+[u*polys[0],v*polys[0]]
    print(sy.groebner(vals,P,H,d,W,u,v,order='grlex') if False else sy.polys.subresultants(polys[0],polys[1],H)[:1])
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:low_data(*map(int,sys.argv[1:]))
    else:inspect()
