from l4 import setup
from vrows import group
from zero_norm import coeff
import sympy as s
def check():
    r,pull=setup()
    def part(k):
        v=pull(r.rows[k]).subs({j:0 for j in 'H41 H32 H23 H14 H05'.split()})
        return {w:s.factor(coeff(r,z,dict(p0=1,r=1,K=1))) for w,z in group(r,v,K=1,**{}).items()}
    def parts(k):
        v=pull(r.rows[k]).subs({j:0 for j in 'H41 H32 H23 H14 H05'.split()})
        p={}
        for i in range(6):
            z=r.coeff(v,r=i)
            if z:p[i]=s.factor(coeff(r,z,dict(p0=1)))
        return p
    t=parts((3,1))[1]
    H,E,I,c,P=s.symbols('H E I c P')
    print(t,s.solve(t,P))
    p0=s.solve(t,P)[0]
    for j in (3,2,1):
        print('case',j)
        for i,y in parts((4,j)).items():print(i,s.factor(y.subs(P,p0)))
if __name__=='__main__':check()
