from lisojets import Chart,Reduced
from lproject import *
import sympy as s
r=Chart(Reduced())
rows={k:(uu,bb,R[0],R[1]) for k,uu,bb,R in r.apply(5)}
C,M=s.symbols('C M')
I0,P1,A3,P22=s.symbols('I P a H22')
def diag(p,deg):
    tab={}
    for mon,v0 in p.to_dict().items():
        n=lambda n:int(mon[r.idx[n]])
        d=n('G')-n('g')-n('m')
        if d!=deg:continue
        tab[mon]=v0
    q=convert(r,r.ctx.from_dict(tab),G=1,g=1,L=L,il=1/L,i=I,j=1/(5*L-2),m=M)
    return s.factor(q)
def total(k,j):
    return s.factor(sum(diag(g[j],k0-k)*C**k0 for k0,g in rows.items()))
if __name__=='__main__':
    for j,k in [(0,1),(1,2),(2,3),(3,3)]:
        print(j,k,total(k,j))
    for n in range(2,6):
        a0=s.factor(diag(rows[n][2],n-4)-9*L*diag(rows[n][3],n-4)/2)
        print('diff',n,len(str(a0)),str(a0)[:600])
