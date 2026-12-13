"""Boundary certificates at P for a first pair, retaining both later degrees."""
from first_p import First,check,sp,expr,Expansion
from qslib import singular as sg
from flint import fmpq


def membership(T,rows,env,targets):
    values=[f.subs(env) for f in rows if f.subs(env)]
    tests=[u.subs(env) for u in targets]
    names=[k for k in ['h','W','V','X','Y'] if k not in env]
    print('patch',env,'variables',names,flush=True)
    if not names:
        assert values
        print('constant',values[0])
        return []
    code=sg.ring(0,names,order='dp')+'\n'
    code+='ideal ii='+',\n'.join(map(str,values))+';\noption(redSB); ideal gg=std(ii);\n'
    code+=sg.emit('dim','dim(gg)')+sg.emit('size','size(gg)')
    for i,v in enumerate(tests):
        code+=sg.emit(str(i),'reduce(poly(('+str(v)+')),gg)')
    res=sg.run(code,timeout=240,max_rss_gb=1.4)
    if not res.ok:
        print('Singular check unfinished',res.reason,res.output[-240:],flush=True)
        raise SystemExit(3)
    z=res.values
    print('dim',z['dim'],'length',z['size'],flush=True)
    for i,v in enumerate(tests):
        if z[str(i)]=='0':print('zero',v,flush=True)
        else:print('failed',v,z[str(i)][:210],flush=True)
    return [z[str(i)] for i in range(len(tests))]


def slots(N=12):
    failures=[]
    for j in ['H','N']:
        T=check(N,j)
        X,Y,V,W,d,h=T.ctx.gens()
        F=T.xs['z'][2]
        U=T.xs['u'][4]
        repl=d+(h-F)/4
        def fix(f):
            g=f.compose(X,Y,V,W,repl,h)
            assert not g.derivative(4)
            return g
        assert fix(F)==h
        rows=[fix(f) for f in T.rows]
        def cert(env,targets):
            failures.extend(v for v in membership(T,rows,env,targets) if v!='0')
        if j=='H':
            cert(dict(X=1,Y=0),[W**2,(2*h+16*V-1)**2,fix(U)**2])
            cert(dict(X=0,Y=0,V=1),[W,h+8,fix(U)])
            cert(dict(X=0,Y=0,V=0,W=1),[h-24,fix(U)])
            cert(dict(X=0,Y=0,V=0,W=0,h=1),[])
        else:
            rows.append(fix(U))
            z=16*W+1
            l=2*h-X*X-X
            cert(dict(Y=1),[V**2*z,V**2*(l+16*V)])
            cert(dict(Y=1,V=0),[(X*z)**3,(z*(2*h-3*z))**3])
            cert(dict(Y=1,V=0,W=fmpq(-1,16)),[(l*h)**2,(l*(2*X+1))**2])
    print('failures',len(failures),flush=True)
    assert not failures


class Extra(First):
    def point(self,*args):
        return dict(super().point(0,1,4),a=2,z=48)


def secondary():
    q=First('u')
    q.section(False,'N')
    for g in [2,3]:
        T=Expansion(q,9,g)
        X,Y,V,W,d,h=T.ctx.gens()
        T.free={2:{1:[('z',W)]},3:{1:[('y',Y),('z',W)],3:[('v',V)]}}[g]
        T.solve(False)
        for i,rows in enumerate(T.by,1):
            for f in rows:
                print(g,i,sp.factor(expr(T,f)) if len(f)<15 else len(f),flush=True)
        if g==2:
            assert T.by[2]==[5*W**3/2688]
        if g==3:
            f=[expr(T,z.subs(dict(Y=1))) for z in T.rows]
            basis=sp.groebner(f,*sp.symbols('W V'),domain=sp.QQ)
            print('Y=1',list(map(sp.factor,basis)),flush=True)
            assert list(basis)==[sp.Symbol('W')-12,sp.Symbol('V')]
            assert all(not z.subs(dict(Y=0)) for z in T.rows)
            print('Y=0 all zero',flush=True)
    q=Extra('u')
    q.section(False,'H')
    q.spec(3)


if __name__=='__main__':
    slots()
    secondary()
