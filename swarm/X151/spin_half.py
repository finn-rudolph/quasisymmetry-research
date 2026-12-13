from spin_series import *
def half(src=None):
    a=Spin(0,3,src,depth=3)
    a.norm()
    # Switch to z^(1/2) for exponents
    a.delta=fmpq(1,2)
    a.rows={k:{(key,2*d):f for (key,d),f in h.items()} for k,h in a.rows.items()}
    g=a.g
    W=g['W']
    G=-fmpq(1,4)
    P=(G-1)/(2*G-1)
    d=(G+fmpq(1,2))*P-(19*G+1)/2
    b=-(162*P*G**2+111*P*G+3*P+72*W*G+72*W-59*G**2-70*G-35)/72
    a.replace(dict(g=a.one*G,gi=a.one/G,H=a.zero,d=a.one*d,b20=b))
    a.gs=a.one*G
    a.gi=a.one/G
    def zer():
        a.X.append(a.zero);a.V.append(a.zero);a.U.append(a.zero)
    zer()
    a.X.append(a.one*2);a.V.append(a.one*P);a.U.append(a.one*P)
    f=a.evaluate(2);f.pop('Ric')
    assert not any(f.values())
    a.extend();a.X[-1]=a.zero
    y=a.evaluate(3);y.pop('Ric')
    a.display(y)
    for k in ['M','C','C43']:
        for j in ['V','U']:
            if y[k].derivative(a.idx[j]):
                y=a.solve(y,k,j)
    assert not any(y.values())
    print('remaining',a.V[-1],a.U[-1],flush=True)
    a.V[-1]=a.V[-1].subs(dict(V=1,U=1))
    a.U[-1]=a.U[-1].subs(dict(V=1,U=1))
    zer()
    a.extend()
    y=a.evaluate(5)
    y['Ric']=a.su(-(a.V[5-i]-a.X[5-i])*a.X[i]*i/2-a.X[i]*a.X[5-i] for i in range(6))+2*a.U[3]
    for k,j in [('Ric','X'),('Q','U'),('C','V')]:
        y=a.solve(y,k,j)
    a.display(y)
    return a,y
if __name__=='__main__':half()
