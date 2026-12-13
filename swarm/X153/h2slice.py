from h2odd import *
def slice():
 q=Odd()
 q.build(6,True)
 for nm,f in {**q.field,'R':q.R}.items():
    g=q.g
    h=q.map(f.subs({'c':0}),u=g['v'])
    cc=q.parts(h,dict(m=1))
    print(nm,len(h),[(j,len(y)) for j,y in cc.items()])
    for i,y in cc.items():
        if i==0:continue
        z=expr(q,y,dict(J=sp.I))
        print(i,sp.factor(z))
if __name__=='__main__':slice()
