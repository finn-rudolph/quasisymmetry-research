"""Substitute the P5 point in Q5's raw rows in a degree-56 rational algebra."""
from functools import lru_cache
from flint import fmpq_poly as Poly, fmpq
from conic_cert import A,v,s,data
from curl_check import q5

def univariate(f):
    p=s.Poly(f,A,domain=s.QQ)
    return Poly([fmpq(int(y.p),int(y.q)) for y in reversed(p.all_coeffs())])

def main():
    conic,eq=data(2,level6=False)
    F,G=eq['F'],eq['G']
    x=Poly([0,1])
    R=univariate(s.resultant(F,G,v))
    P,r=divmod(R,x**7*(x**2-1)**4*(4*x**2+9))
    assert not r and P.degree()==28
    def inv(z):
        d,a,b=z.xgcd(P)
        assert d==1 and (z*a)%P==1
        return a%P
    lin=s.Poly(s.subresultants(F,G,v)[-2],v)
    a,b=map(univariate,lin.all_coeffs())
    y=(-b*inv(a))%P
    H=(x*(y*y+5)+6*y)%P
    w2=inv(H)
    zero=Poly([])
    one=Poly([1])
    def mul(t,u):
        p,q=t
        a,b=u
        return ((p*a+q*b*w2)%P,(p*b+q*a)%P)
    par={'A':(x,zero),'Ai':(inv(x),zero),'om':(zero,one),'omi':(zero,H),
         'I2':(zero,x+y),'c03':(zero,zero)}
    @lru_cache(maxsize=None)
    def power(key,d):
        if d==1:return par[key]
        return mul(par[key],power(key,d-1))
    def evaluation(f,names,axial=False):
        ans={}
        for mon,c in f.to_dict().items():
            j=l=0
            z=(Poly([c]),zero)
            for name,k in zip(names,mon):
                if not k:continue
                if axial and name in ('k','L','eta'):
                    if name=='eta':l=k
                    elif name=='k':j+=k
                    else:j-=k
                else:z=mul(z,power(name,k))
            p,q=ans.get((j,l),(zero,zero))
            ans[j,l]=(p+z[0],q+z[1])
        assert all(l in (0,1) for j,l in ans)
        return ans
    for _,key in conic.moves:
        val=evaluation(conic.sub[key],conic.names)
        par[key]=val.get((0,0),(zero,zero))
    assert par['aC']==(zero,zero)
    for key in ('bC','pp'):
        p,q=par[key]
        inv((p*p-q*q*w2)%P)
    print('units in the exact quotient: A, H, coefficient of v, bC, pp',flush=True)
    disk,rows=q5(2,4)
    par['W']=par['om']
    par['oi']=par['omi']
    cnt=0
    for name,row in rows.items():
        res=evaluation(row,disk.names,True)
        assert all(u==(zero,zero) for u in res.values()),name
        cnt+=len(res)
        print(name,len(res),'coefficients zero',flush=True)
    assert cnt==70
    print('PASS P5 POINT DIRECTLY ON Q5 CARTESIAN CURL')
if __name__=='__main__':main()
