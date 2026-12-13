from diagonal import Diag, Reduced,I,s,convert
from flint import fmpq
def env0(r):
    L,i,e,I0,P,a,C0,M0,r0=r.get('L i e I P a C Y m')
    aa=-(673*r0/3+133+392*I0-226*P)/22
    def env(j):
        y=fmpq(j)
        return dict(L=y,il=1/y,j=1/(5*y-2),C=i*y*r0/(y+4)**2,Y=i*((10*y+34)*r0/(3*(y+4)**2)-1/y),a=aa,H22=e*(2*P-aa)/4)
    return env
if __name__=='__main__':
    r=Diag(Reduced(full=True))
    env=env0(r)
    L=r.g['L']
    for n,u,b,F in r.apply(4):
        d=r.red(F[0]-9*L*F[1]/2)
        print('n',n,[len(p) for p in F],len(d))
        for name,pol in [('d',d),('b',F[1]),('E',F[2])]:
            a=r.sub(pol,**env(1))
            print(name,len(a),str(a)[:250])
            if len(a)<50 and a:print('sym',s.factor(convert(r,a,i=I)))
