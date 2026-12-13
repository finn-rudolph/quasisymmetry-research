from iso_x0 import *
def show():
 q=IsoZero('u');q.init()
 z=q.g['z']
 mp=dict(v=q.zero,x=-z,b=2*z,a=q.zero,s=-8*z-4*z*z)
 for k,h in {**q.ff,'R':q.R}.items():
    f=q.map(h,**mp)
    print(k,len(f),f if len(f)<20 else '-',flush=True)
if __name__=='__main__':show()
