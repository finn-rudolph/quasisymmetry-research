"""Mixed logarithmic and ordinary pole exclusions. See mixed.md."""
from ordinary import Lift, Q, more
from transfer import delta, group, weights
from logharm import Harm
from linear import extra
from qslib import singular as sg
import sympy as sy


def forcecheck(data):
    r,F=data
    for k,cap in zip('QCMNAB',[0,0,2,5,6,6]):
        v=delta(r,r.sub(F[k],a=r.z,b=r.z))
        d=max(group(r,v,weights(1,1,1)),default=-1)
        print('ordinary change weight',k,d)
        assert d<=cap
    for case in (1,2):
        a=Lift(case,3,data)
        print('ordinary case',case)
        f0=a.step(0)
        f1=a.step(1)
        print('n times U1',a.red(a.n*a.U[1]))
        f2=a.step(2)
        v=a.solve(f2['M'],'I4')
        assert a.diff(v,'d')==-a.one/2 and not a.diff(v,'c')
        print('I4 change',a.diff(v,'d')*a.g['d'])
        a.replace(I4=v)
        f2={k:a.sub(vv,I4=v) for k,vv in f2.items()}
        f3=a.step(3)
        for j,f in enumerate([f0,f1,f2,f3]):
            for k,z in f.items():
                h=z-a.sub(z,c=a.z,d=a.z)
                if h:
                    print('change',j,k,h)
                    assert j==3 and k in 'MNA'
        if case==2:
            z=f3['N']-Q(463232,11133)*f3['M']+a.n*f3['A']/3
            assert not a.red(z-a.sub(z,c=a.z,d=a.z))
            print('mixed-spin combination unchanged')
        else:
            assert f3['M']==-6*a.g['c']
            assert not a.X[1] and not a.V[1] and not a.U[2]

    a=Lift(3,4,data)
    E,t,W,b,c,A,n=a.get('E t W b20 c12 A n')
    Z=n*t
    for j in range(5):
        f=a.step(j)
        if j:
            vals=dict(X=A,U=t,V=a.z) if j==1 else {s:a.g[s+str(j)] for s in 'UV'}
            f={k:a.sub(v,**vals) for k,v in f.items()}
            a.replace(**vals)
        if j==3:
            assert f['C']==n*(56*E**2-838*E+18*Z-54*b-72*c-487)/36
        if j==4:
            assert f['C']==-A*n*(128*E**2-24*E*Z-24*E*W+138*E-20*Z-22*W-6*b-8*c+39)/2
    print('fast C at orders 3 and 4 checked')


def logcheck(a):
    g,s=sy.symbols('g s')
    P=sy.Poly(sy.sympify(str(a.poly)),g)
    assert P.is_irreducible
    d=sy.Poly(12*g*g+(16*s*s-40*s+30)*g+s*s-s,g)
    b=sy.rem(d,P,g,domain=sy.QQ.frac_field(s))
    assert sy.gcd(*b.all_coeffs())==1
    print('case',a.case,'quadratic',a.poly,'no fractional indicial root')
    eq={}
    for j in range(a.depth+1):
        f=a.step(j)
        for k,v in f.items():
            if v and k!='Z' and (k!='H' or j>=3):
                eq[k+str(j)]=v
    print('jet pivots verified',list(a.pivots))
    return eq


def finish(a,eq,sign=0):
    if sign:print('sign',sign)
    pivots=[('M2','I'),('Q3','R')]+([('n2','F'),('i4','E')] if sign else [('M3','F')])
    for k,s in pivots:
        print(k,s,a.diff(eq[k],s))
        u=a.solve(eq[k],s)
        tmp={k:a.sub(v,**{s:u}) for k,v in eq.items()}
        eq={k:v for k,v in tmp.items() if v}
    names=['C','W','E','g']
    for x in eq.values():assert all(t in names or d<=0 for t,d in zip(a.names,x.degrees()))
    print('remaining rows and sizes',[(k,len(v)) for k,v in eq.items()])
    cmd=sg.ring(0,names)+'option(redSB);\n'
    cmd+='ideal I='+str(a.poly)+','+','.join(str(u) for u in eq.values())+';\n'
    cmd+='ideal R=std(I);\n'+sg.emit('basis','R')
    res=sg.run(cmd,timeout=75,max_rss_gb=1.5)
    if not res.ok:
        print(res.summary(),res.output[-450:])
        raise SystemExit(3)
    print('Singular',res.version,'sha256',res.script_sha256)
    print('basis',res.value('basis')[:400],flush=True)
    assert res.value('basis')=='1'


def go():
    data=more()
    forcecheck(data)
    src=(data[0],{k:data[1][k] for k in 'QCM'})
    a=Harm(3,src,5)
    finish(a,logcheck(a))
    a=Harm(1,src,4)
    eq=logcheck(a)
    nn,iv=extra(a,data)
    for sign in (1,-1):
        finish(a,dict(eq,n2=nn,i4=a.g['I']-iv+sign*a.B*a.E),sign)


if __name__=='__main__':
    try:go()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
