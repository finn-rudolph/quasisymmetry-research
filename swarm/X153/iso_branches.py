from iso_end import *
def check():
 q=End('u');q.init()
 g=q.g;y=g['y']
 for i in [0,-1,1]:
    mp=dict(v=q.zero,x=q.zero,b=i*y/4,a=-y/4)
    F=q.ff
    L=q.map(F['b']-i*F['y']/4,**mp)
    mp['s']=g['s']-L
    T=[q.map(h,**mp) for h in [q.R,q.D(L,F)]]
    print('branch',i,mp['s'],T,flush=True)
if __name__=='__main__':check()
