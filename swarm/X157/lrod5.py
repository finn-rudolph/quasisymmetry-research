from lrod import Rod
from vrows import group
from zero_norm import coeff
import sympy as s
def test(top=5):
    r=Rod(top)
    r.run()
    kill={f'H{top+1-j}{j}':0 for j in range(1,top+1)}
    P,A=s.symbols('P A1')
    ns='K r p0 f2 f3 f4'.split()
    sub={}
    for (i,j),v in r.rows.items():
        if not v:continue
        cols={}
        for m,c in v.subs(kill).to_dict().items():
            h=list(m);key=tuple(h[r.idx[l]] for l in ns)
            for l in ns:h[r.idx[l]]=0
            cols.setdefault(key,{})[tuple(h)]=c
        print(i,j)
        for k,h in sorted(cols.items(),reverse=True):
            z=coeff(r,r.ctx.from_dict(h),{})
            for name,y in sub.items():z=s.cancel(z.subs(name,y))
            z=s.factor(z)
            if not z:continue
            print(k,len(str(z)),str(z)[:380])
            if i==3:sub[P]=s.solve(z,P)[0]
            if i==4:sub[A]=s.solve(z,A)[0]
if __name__=='__main__':test()
