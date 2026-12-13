from probe import *
def table(r,poly):
    tab={}
    for m,w0 in poly.to_dict().items():
        # K powers and net Y, rho order
        k=m[r.idx['k']]-m[r.idx['L']]
        y=sum(m[r.idx['T'+str(j)]] for j in range(6))
        a=sum((j+1)*m[r.idx['P'+str(j)]]+j*m[r.idx['T'+str(j)]] for j in range(6))
        b=m[r.idx['X']]
        tab.setdefault((k,y,a+b),dict())[m]=w0
    return tab
def grade(r,f):
    y=r.g['T0']
    for name,F,pk,py,pr in [('Q',f['Q'],0,2,2),('M',f['M'],-2,4,2),('C',r.red(f['C']-3*y*f['Q']/2),0,3,2)]:
        print('row',name)
        tab=table(r,F)
        for (k,j,t0),items in sorted(tab.items()):
            # relative size represented as k^(k-pk+2*(j-py)) rho^(t0-pr) k^(m*(j-py))
            i=k-pk+2*(j-py)
            a,b=t0-pr,j-py
            print('(k m rho) rel',i,b,a,'count',len(items), r.R.from_dict(items) if (a>=0 and i>=0) or (name=='C' and (i>=0 or a>=1)) else '')
if __name__=='__main__':
    try:
        grade(*build())
        print('done')
    except Exception:traceback.print_exc();raise SystemExit(3)
