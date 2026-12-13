"""Pure vertical directions principal field in a=1 and b=1 charts."""
from hnormal import *
def summaries(tag='a'):
    q=Chart(tag)
    g=q.g
    j=g['J'];z=g['z']
    if tag=='a':
        q.wt=dict(x=1,u=1,v=1,s=1,c=1,z=1,b=1)
        mp=dict(s=g['s']+2*j,b=g['b']-j)
    else:
        q.wt=dict(x=1,u=1,v=1,s=1,c=1,z=1,a=1)
        mp={}
    for k,f in {**q.field,'R':q.R}.items():
        h=q.map(f,**mp)
        parts=q.parts(h)
        print(k,'degree',min(parts),flush=True)
        for i,l in sorted(parts.items()):
            if i>1:break
            print(' ',i,l if len(l)<16 else len(l),flush=True)
        if k=='R':print('no pos',h.subs({'x':0,'u':0,'v':0,'c':0,'z':0,'s':0}),flush=True)
if __name__=='__main__':
 summaries('a');summaries('b')
