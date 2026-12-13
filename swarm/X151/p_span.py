"""Fixed-degree linear spans, excluding monomial guard."""
from p_lead import *
def system(case=2,N=11,refresh=False,src=None):
    wt=(1,1,1,2 if case==2 else 0,2,0,0,2 if case==2 else 3,0)
    file=saved/f'ppmixed{case}_{N}.txt'
    if src is None and not refresh and file.is_file():
        ctx=fmpq_mpoly_ctx.get('X Y B V A C W d h'.split())
        pol={(int(i),k):fmpq_mpoly(f,ctx) for i,k,f in (h.split(' ',2) for h in file.read_text().splitlines())}
    else:
        G,rows=series(*prepared(src),N)
        pol=pols(G,{k:v for k,v in rows.items() if k in 'RN'},case)
        if src is None:file.write_text(''.join(f'{i} {k} {h}\n' for (i,k),h in pol.items()))
    return {k:ints(u.to_dict()) for k,u in pol.items() if k not in ((5,'R'),(4,'N'))},wt
def go(order=9,case=2,p=65521,nround=8):
    pp,wt=system(case)
    rr=[v for i,m,v in mac(pp,order,wt)]
    mm=mons(wt,order)
    colon=[0,1,3] if case==2 else [0,1]
    def check(t):
        if len(t)!=1:return False
        m=next(iter(t))
        return all(not e or i in colon for i,e in enumerate(m))
    rank0=0
    for it in range(nround):
        before=rank0
        for ax in colon:
            cc=sorted(mm,key=lambda m:(m[ax],sum(m[j] for j in colon)))
            index={m:i for i,m in enumerate(cc)}
            M=nmod_mat(len(rr),len(cc),p)
            for j,row in enumerate(rr):
                for u,v in row.items():M[j,index[u]]=v%p
            R,rk=M.rref(inplace=True)
            print('round',it,'axis',ax,'rank',rk,'changes',rk-rank0,'n',len(rr),len(cc),flush=True)
            rank0=rk
            if rk==len(cc):return
            rr=[];extra=[]
            for i in range(rk):
                row={m:int(R[i,j]) for j,m in enumerate(cc) if R[i,j]}
                rr.append(row)
                if check(row) and nround<9:
                    print("target",next(iter(row)),flush=True);return
                if next(iter(row))[ax]:
                    for m in mons(wt,wt[ax]):
                        if m[ax]:continue
                        shift=tuple(v-int(j==ax) for j,v in enumerate(m))
                        extra.append(mul(shift,row))
            rr.extend(extra)
        if rank0==before:break
    print("no target",flush=True)
if __name__=='__main__':go(*map(int,sys.argv[1:]))
