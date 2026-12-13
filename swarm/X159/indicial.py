"""Constant power limits for signed p at or below bounded norm."""
from section import sp,expr
from Gscaled import Face,group
x,g,Z,d,h,w,A=sp.symbols('x g Z d h w A')
def faces(q):
    for i in [1,2,3]:
        mp=dict(R0=h,R1=w)
        F={k:sp.factor(expr(q,f,mp)) for k,f in q.fixed(i,0).items()}
        print('type',i)
        checks={(1,0):[1],(2,0):[1],(1,1):[x*x,A],
                (2,1):[(4*g+1)**2,(w*(w+1)*(w+2))**2,A],
                (3,1):[g*w*(w+2),A],(1,2):[3*h-2,A],
                (2,2):[h,A],(3,2):[w,A]}
        for j in range(3):
            # j=0 vanishing g, j=1 finite, j=2 divergent
            if i==3 and j==0:continue
            if j==0:row={k:f.subs({Z:0,g:0}) for k,f in F.items()}
            if j==1:row={k:f.subs({Z:0,h:2}) for k,f in F.items()}
            if j==2:row={k:f.diff(g) for k,f in F.items()}
            pol=[row['Q'],row['C'],row['M']+2*A,
                 row['N']+4*A*([0,x-2,w-2,w][i])/15]
            # exponent of the normalized A in log k
            mu=[0,-2*x,-3*w,3-w][i]
            if j==2:mu-=(h-2)*([0,1-x,1,1][i])
            pol.append(A*mu)
            names=[k for k in (A,d,g,h,w,x) if any(k in f.free_symbols for f in pol)]
            G=sp.groebner(pol,*names,order='grevlex',domain=sp.QQ)
            print('case',j,'basis',list(map(sp.factor,G)),flush=True)
            for r in checks[i,j]:assert not G.reduce(sp.expand(sp.sympify(r)))[1]
    # type III, d=0, g*x with finite limit
    v=q.g
    R=2*q.one;C=v['g']/2;mp={}
    for i in range(6):
        mp['R'+str(i)]=R;mp['q'+str(i)]=C
        R*=v['R1']+i
        C*=-v['R0']-v['R1']+i
    escape=[]
    for k,deg in [('Q',2),('C',3),('M',4),('N',5)]:
        tab=group(q,q.F[k].subs({'d':0}),x=1,**{j:int(j[1]) for j in q.names[4:]})
        def val(t):return t.compose(*(mp.get(n,q.g[n]) for n in q.names)).subs({'x':1})
        high=tab[deg]
        assert not high.subs({j:0 for j in q.names if j.startswith('q')}) and not high.derivative(q.idx['Z'])
        escape.append(sp.expand(expr(q,val(high)+val(tab[deg-1]).subs(dict(Z=0,g=0)),dict(R0=h,R1=w))))
    B=sp.groebner(escape,g,h,w,order='grevlex',domain=sp.QQ)
    print('escaping basis',list(B))
    assert list(B)==[1]
def main():
    q=Face()
    q.cached()
    faces(q)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

