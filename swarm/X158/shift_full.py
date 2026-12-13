"""Regular first-pair terms in the chart with Lambda free to vanish."""
from shift import lift,projected
from first_chart import graded


def all_terms(q,p,sign):
    j,t,y,r,m,U,V,w,n,X=[q.g[k] for k in 'J v y c m u z H n x'.split()]
    # x=A_- h, u=C_+, z becomes B after the substitution.
    J=sign*j
    p=q.map(p,H=n*(w-J),u=U+r*y*X,z=-J*(U-r*y*X))
    total=q.zero
    for mon,co in p.to_dict().items():
        e=dict(zip(q.names,mon))
        a=e.pop('u');b=e.pop('H');c=e.pop('c');d=e.pop('m')
        assert not e.pop('z')
        i=min(a,b)
        g=a-i
        h=max(g-d,0)
        assert c>=2*h
        f=co*(-j*U)**i*w**(b-i)*V**g*r**(c-2*h)*m**(d+h-g)*(y*(1-t*t))**h
        for k,l in e.items():
            if l:f*=q.g[k]**l
        total+=f
    return q.red(total)


def check():
    q,rows,add=lift()
    t,a,b,s,y,r,m,w,F,B,j,n=(q.g[k] for k in 'v a b s y c m H u z J n'.split())
    for sign in (1,-1):
        X=n*(w-sign*j)
        print('I/j',sign,flush=True)
        for k,f in add.items():
            p=all_terms(q,f,sign)
            at=p.subs(dict(c=0,m=0,H=0))
            assert at==q.map(projected(q,f,sign),c=F,m=B)
            print(k,'regular',len(p),'terms, section agrees',flush=True)
            test=graded(q,p,dict(u=-1,m=1,x=1))
            assert min(test)>=(-1 if k=='R' else 0)
            if k=='R':
                # 1/F=0, r=0, Lambda unrestricted
                lead=test[-1].subs(dict(c=0))
                omega=t*t*b*y/4-t*a*a-t*a*y/4+t*b*b-2*a*b+2*b-s
                assert lead==F*(omega-t*B/4)
                dr=test[-1].derivative(q.idx['c']).subs(dict(c=0,v=0,b=0))
                assert not dr
                assert not test[0].subs(dict(c=0,z=0))
            else:
                assert not test[0].subs(dict(c=0,z=0))
            # zeta=1/t. The base x of the angular code is already mapped.
            fields=q.map(rows[k],H=X)+p
            table=graded(q,fields,dict(v=-1,a=1,b=1,s=1,c=2,m=5,y=2,u=-3,z=2,x=7))
            degree=min(table)
            assert degree==(-2 if k=='R' else 1)
            h=table[degree].subs(dict(v=1))
            expected={'a':(2+b)*a,'s':2*b*b+(2*b-2)*s+(b-2)*y,
                'R':-8*b-32+F*(b*b+2*b-s+b*y/4-a*a-B/4-r*X/2)}
            print('reciprocal angle leading',degree,h,flush=True)
            assert h==expected[k]
    print('regularity and both reciprocal charts checked')


if __name__=='__main__':check()
