"""Indicial operators at the alternative-2 balance, including log-polynomial jets."""
from collections import defaultdict
import sympy as s
from pole_series import RESIDUALS,PARAMS

def operators():
    r,A,B,X = s.symbols("r A B X")
    env={p:(0,s.Symbol(p),0) for p in PARAMS}
    for var,exp,c in [("K0",-1,1),("Kb0",-1,-4),("g0",-1,X),("gb0",-1,-4*X),
                       ("u0",1,1),("ub0",1,-s.Rational(1,4)),("I",0,s.I)]:
        env[var]=exp,c,0
    for name,sign,c in [("Q",1,-s.Rational(1,8)),("Qb",-1,-2)]:
        h=c*(A+sign*B/2)
        for j in range(7):
            e=-1-j
            env[name+str(j)]=(e,c,h)
            h,c=s.expand((r+e)*h+e*A*c-sign*B*c),e*c
    result={}
    for row in ["C3","L4_W11","L5_W12","L5_W21","L4_H03","L5_H22"]:
        terms=defaultdict(lambda:0)
        floor=min(sum(e*env[v][0] for v,e in mon) for n,d,mon in RESIDUALS[row])
        for n,d,mon in RESIDUALS[row]:
            e=sum(p*env[v][0] for v,p in mon)
            if e!=floor: continue
            for i,(v,p) in enumerate(mon):
                h=env[v][2]
                if h==0:continue
                coef=s.Rational(n*p,d)
                for j,(v1,p1) in enumerate(mon):
                    coef*=env[v1][1]**(p1-int(i==j))
                terms[h]+=coef
        total=sum(h*s.expand(val) for h,val in terms.items())
        result[row]=[s.factor(total.diff(A)),s.factor(total.diff(B))]
        print(row,floor,result[row],flush=True)
    return result

if __name__=="__main__":
    operators()
