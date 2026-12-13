from end_fast import *
def check():
 q=End('u');q.init()
 g=q.g
 v,a,b,s,y=[g[k] for k in 'v a b s y'.split()]
 mp=dict(x=q.zero,a=-y/4)
 F={k:q.map(h,**mp) for k,h in q.ff.items()}
 R=q.map(q.R,**mp)
 r=b-2*v
 P=r*r-2*v*(2+v)-y*y/16
 N=q.D(P,F)
 for k,h in [('DP',N),('R',R)]:
    print(k,sp.factor(expr(q,h)),flush=True)
    print(k,'rem',sp.factor(expr(q,divmod(h,P)[1])),flush=True)
 print('v=0 b=0', {k:h.subs(dict(v=0,b=0)) for k,h in F.items() if k in ['b','s']},flush=True)
 print('V0',sp.factor(expr(q,R.subs(dict(v=0)))),flush=True)
if __name__=='__main__':check()
