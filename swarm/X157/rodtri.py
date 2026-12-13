from lrod import Rod
from flint import fmpq
def test(top=5):
    r=Rod(top)
    c,ic,w,n,x=r.get('c ic K r p0')
    r.rules.append(c*ic-1)
    kill={f'H{top+1-j}{j}':0 for j in range(1,top+2)}
    r.run()
    for (i,j),v in r.rows.items():
        if not v:continue
        z=v
        for name,val in kill.items():
            if z.degrees()[r.idx[name]]>0:z=r.sub(z,**{name:val})
        print('row',i,j,len(z),flush=True)
        if not z:continue
        if j==1:
            q=r.coeff(z,r=1,p0=1)
            sym={3:'P',4:'A1',5:'P1',6:'A2',7:'P2'}.get(i)
            if sym:
                pivot=r.diff(q,sym)
                print('pivot',sym,len(pivot),str(pivot)[:180])
                if len(pivot)==1:
                    y=r.red(-q.subs({sym:0})*r.sub(pivot,c=ic,ic=c))
                    a0=r.red(pivot*r.sub(pivot,c=ic,ic=c))
                    assert a0.is_constant()
                    y=y/a0.to_dict().popitem()[1]
                    assert not r.sub(q,**{sym:y})
                    print('assign',len(y),str(y)[:180])
                    kill[sym]=y
                    z=r.sub(z,**{sym:y})
        if z:print('survives',len(z),str(z)[:290])
if __name__=='__main__':test()
