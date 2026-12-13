from angular_cert import *
def boundary(kind=0):
    q=Horizon('u').extend()
    g=q.g
    j,v,b,s,y,a,x,K=[g[t] for t in 'J v b s y a x K'.split()]
    H=q.R.subs(dict(K=0))-3*K/4
    q.field['K']+=3*K*(x-a+b*v)
    mp=dict(v=-j*v,b=j*b,s=j*s,x=q.zero)
    if kind==0:mp['y']=q.zero
    F={nm:q.map(h,**mp) for nm,h in q.field.items()}
    for k in ('v','b','s'):F[k]=q.red((j if k=='v' else -j)*F[k])
    H=q.map(H,**mp)
    q.field=F
    q.R=H
    return q
def show(kind=0):
    q=boundary(kind)
    for nm,h in {**q.field,'R':q.R}.items():print(nm,h,flush=True)
if __name__=='__main__':show(*map(int,sys.argv[1:]))
