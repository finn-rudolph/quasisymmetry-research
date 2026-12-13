from z_elim import *
def condensed(r,rows,j):
    rem=eliminate(r,rows[j],j)
    out={}
    for i,h in rem.items():
        t=lower(rows,r,h,j)
        for key,u in out.items():
            # remove using coefficient of R2^2 etc (if polynomially proportional)
            q,z=divmod(t,u)
            print(i,key,'poly',len(q),len(z),str(q)[:100],flush=True)
            x=r.idx['R2']
            a=t.derivative(x).derivative(x)
            b=u.derivative(x).derivative(x)
            if not a or not b:continue
            l=clean(r,b*t-a*u)
            print(i,key,'reduced',len(l),str(l)[:165],flush=True)
            if len(l)<len(t):t=l
        if t:out[i]=t
    return out
def flow(j=3):
    r,h=data(3)
    rows=make(r,h,j)
    out=condensed(r,rows,j)
    for name,g in out.items():
        print(name,len(g),flush=True)
        w=Path(__file__).resolve().parent/'scratch'/f'Z{j}{name}.txt'
        w.write_text(str(g))
        if len(g)<300:print(g,flush=True)
if __name__=='__main__':
    import sys
    flow(*map(int,sys.argv[1:]))
