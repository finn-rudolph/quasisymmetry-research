from vrows import source,group,sub
def wt(p,t,l=None,x=None):
    if l is None:l=p
    if x is None:x=p
    return dict(ki=-1,k=1,x=x,**{f'P{i}':p+l*i for i in range(8)},**{f'T{i}':t+l*i for i in range(8)})
def at(r,f,wt):
    a=group(r,f,**wt)
    return max(a),a[max(a)]
