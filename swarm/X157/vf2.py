from vfast import Log,source
from flint import fmpq
from sympy import factor
from zero_norm import coeff
def variants(src,order=9):
    a=Log(src).solve()
    a.replace(dict(j4=a.zero))
    g=a.g
    d,B,X,U,V,A,t,P,Z,R,H,W,Y,J=[g[k] for k in 'd b11 X U V A t P Z R H W Y J'.split()]
    D=g['c30'];I=g['I2'];P=g['I6']
    rows={}
    def f(x):
        return factor(coeff(a,x,{}))
    def show(k,v):
        print(k,len(v),f(v) if len(v)<50 else '')
    for i in range(4,order+1):
        if i==4:h=a.next(i,verbose=False)
        else:h=a.higher(i,verbose=False)
        for k in ['M','N']:
            if h[k]:rows[k+str(i)]=h[k]
    a.rr=rows
    m5=rows['M5'];n4=rows['N4']
    show('L',n4-fmpq(16,15)*m5)
    show('M5w',m5.derivative(a.idx['W']))
    n6=rows['N6']-fmpq(304,45)*Z*m5
    m7=rows['M7']-fmpq(8,3)*Z*m5
    show('N6',n6)
    show('M7',m7)
    show('N6-32/15 M7',n6-fmpq(32,15)*m7)
    val=a.one/6-3*d/8
    for k,v in zip(('M5','L','N6','M7','N6-32/15 M7'),(m5,n4-fmpq(16,15)*m5,n6,m7,n6-fmpq(32,15)*m7)):
        x=a.map(v,c30=val)
        show(k+' mod',x)
    return a
if __name__=='__main__':variants(source())
