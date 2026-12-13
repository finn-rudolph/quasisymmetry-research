from end_fast import *
def view():
 q=End('u');q.init()
 g=q.g
 v,a,b,s,y=[g[k] for k in 'v a b s y'.split()]
 for k,F in {**q.ff,'R':q.R}.items():
    h=F.subs(dict(x=0))
    print(k,h if len(h)<45 else len(h),flush=True)
    if k=='a':
        print('a+y/4',q.map(h+q.ff['y'].subs(dict(x=0))/4,a=-y/4),flush=True)
if __name__=='__main__':view()
