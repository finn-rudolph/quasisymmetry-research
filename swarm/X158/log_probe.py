from log_top import build,group
from pole7 import params,wg,coeff,J,n,t,r,g,b20,b02,c30,c03,c21,B,fac,rat,sy,top
def logrows():
 a,F=build(True)
 x,k,N,p,T=[a.g[i] for i in ['x','k','nu','P0','T0']]
 F['A']=a.red(F['A']+2*k**4*N**3*F['Q']-k**2*N**2*(16*F['C']/5+77*T*F['Q']/10))
 F.pop('B')
 return a,F
def main():
 a,F=logrows()
 env=params()
 X=J*n
 p=X*(1+r)
 env.update(x=X,j2=0)
 T=t
 for i in range(9):
    env[f"P{i}"]=p
    p=0
    env[f"T{i}"]=T
    T*=X*r
 out={}
 for j,f in F.items():
    h=top(a,f,wg(0,1),{'Q':2,'C':3,'M':2,'N':4,'A':4}[j])
    y=coeff(a,h,env)
    out[j]=fac(y.subs(b02,b20+J*B+r+rat(1,2)+t*t*(1+4*r)))
    print(j,out[j],flush=True)
 for key in ('N','A'):
    u=fac(out[key].diff(c30)/out['M'].diff(c30))
    out[key]=fac(out[key]-u*out['M'])
    print(key,'-',u,'M :',out[key])
 d=fac(out['A']+3*J*out['N'])
 print('diff',d,flush=True)
 for sol in ({t:0},{t**2:(9*r+4)/2},{r:-1}):
    print('sol',sol,flush=True)
    for j,f in [('N',out['N']),('A+3iN',d)]:
        print(j,fac(f.subs(sol)),flush=True)
if __name__=='__main__':main()
