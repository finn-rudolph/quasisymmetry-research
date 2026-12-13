"""Dominant jet powers and escaping x=X/p exponents in the signed rows."""
from Gscaled import *
from hnormal import sp,expr
def high(G):
 h,w=sp.symbols('h w')
 x,g,Z,d=[G.g[k] for k in 'x g Z d'.split()]
 r=G.g['R0'] # exponent Dp/p
 R=2*G.one;q=g/2
 mp={}
 for i in range(6):
    mp['R'+str(i)]=R;mp['q'+str(i)]=q
    R=R*(1+i*r)
    q=q*(-1+i*r)
 for k in ['C','M','N']:
    f=G.F[k]
    D=group(G,f,**{j:int(j[1]) for j in G.names[4:]})
    f=D[max(D)]
    F=f.compose(*(mp.get(n,G.g[n]) for n in G.names))
    print('dominant',k,max(D),sp.factor(expr(G,F)),flush=True)
def grow(G):
 x,g,Z,d=[G.g[k] for k in 'x g Z d'.split()]
 h,w=G.g['R0'],G.g['R1']
 # two highest powers if d=0
 R=2*G.one;q=g/2;mp={}
 for i in range(6):
    mp['R'+str(i)]=R;mp['q'+str(i)]=q
    R=R*(w+i)
    q=q*(-h-w+i)
 H=[];D=[]
 for k in ['Q','C','M','N']:
    tab=group(G,G.F[k].subs({'d':0}),x=1,**{j:int(j[1]) for j in G.names[4:]})
    deg={'Q':2,'C':3,'M':4,'N':5}[k]
    def value(y):return y.compose(*(mp.get(n,G.g[n]) for n in G.names)).subs({'x':1})
    lead=value(tab[deg]);lo=value(tab[deg-1]).subs({'Z':0,'g':0})
    print('g high',k,sp.factor(expr(G,lead)),sp.factor(expr(G,lo)),flush=True)
    H.append(expr(G,lead+lo))
    D.append(expr(G,lead//g))
 z,t,b=sp.symbols('g R0 R1')
 for pol in [H,D]:
    print('gb',sp.groebner(pol,z,t,b,order='lex'),flush=True)
if __name__=='__main__':
 G=Face();G.cached();high(G);grow(G)
