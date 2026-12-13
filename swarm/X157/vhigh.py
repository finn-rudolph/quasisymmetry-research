from vbound import *
def check(r,F):
    f=F.copy()
    g=r.g
    f['R']=r.red(f['C']-3*g['T0']*f['Q']/2)
    for name,v in f.items():
        z=group(r,v,**wt(-2,8,x=-4)|dict(k=7,ki=-7))
        for j in sorted(z,reverse=True)[:3]:
            y=z[j]
            print(name,j,len(y),y if len(y)<34 else '',flush=True)
if __name__=='__main__':check(*source())
