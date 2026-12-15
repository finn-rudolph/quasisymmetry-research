"""The 8/7 tie via deviations of the logarithmic rates. Run via rows.py ties."""
from __main__ import Row,r,g,dot,sy,ssum,add,poly,con,emit,src,num,cast_expr,beat
from disk import Ring
from math import lcm

X,Y,T,A,B,Z,c,H=sy.symbols('X Y T A B Z c h_H40')
P=g['s']
S=g['b']
D=Ring(r.names)
D.jets('p',7);D.jets('t',7)
D.der['s']=-2*P**2/7+g['p0']
D.der['b']=8*P*S/7+g['t0']
sub={'p0':P,'t0':S}
for i in range(1,4):
    for u in 'pt':sub[u+str(i)]=D.D(sub[u+str(i-1)])
def weight(n):
    if n=='r':return -14
    if n=='K':return 14
    if n=='X':return -4
    if n=='s':return -2
    if n=='b':return 8
    if n[0] in 'pt':return (-4 if n[0]=='p' else 6)-2*int(n[1:])+7*c
    return 0

def evalf(f,shifted=True):
    d={'K':1,'r':1,'X':X,'s':Y,'b':T,'p0':A if shifted else Y,'t0':B if shifted else T}
    for n in 'pt':
        w=sy.Rational(weight(n+'0').subs(c,0),7)+c if shifted else sy.Rational(weight('s' if n=='p' else 'b'),7)
        for i in range(1,6):d[n+str(i)]=d[n+str(i-1)]*(w-sy.Rational(2*(i-1),7))*Y
    val=0
    for m,k in f.terms():
        t=sy.Rational(str(k))
        for n,i in zip(r.names,m):
            if i:t*=d.get(n,sy.Symbol('h_'+n))**i
        val+=t
    return sy.expand(val)

def norms():
    result={}
    for k,w in zip('QMN',(12,14,26)):
        row=Row(k)
        masks=[dot(x,[14,-4,-2,-2,8]) for x,f in row.gs]
        assert max(masks)==w and w-1 not in masks
        hi=[i for i,x in enumerate(masks) if x==w]
        h=sum(row.gs[i][1] for i in hi)
        raw=D.sub(h,**sub)
        groups={}
        for m,v in raw.terms():
            a=sy.expand(sum(i*weight(n) for n,i in zip(r.names,m) if i))
            groups.setdefault(a,{})[m]=v
        groups={i:r.ctx.from_dict(d) for i,d in groups.items()}
        head=groups.pop(w,None)
        if k=='M':print('M top',head,evalf(head),flush=True)
        else:assert head is None
        q=evalf(groups[w+7*c])
        a=evalf(sum(row.gs[i][1] for i,x in enumerate(masks) if x==w-2),False)
        print(k,'groups',list(groups),'linear',sy.factor(q),'const',sy.factor(a),flush=True)
        result[k]=row,hi,w,head,groups,q,a
    return result

