from P_ideal import *
def test():
 G=generate(30,dict(X=0,Y=0,B=0,V=1,A=1))
 W=G.g['W']
 print('slot',G.C0,flush=True)
 W0=W+4*G.red[6]/3
 print('W0',W0,flush=True)
 for name,rows in [('R',G.red),('N',G.NR)]+list(G.xs.items()):
    sub=dict(C=G.C0,K=W0)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    items=[(i,f.compose(X,Y,B,V,A,G.C0,W0,d,h)) for i,f in enumerate(rows) if f]
    print(name,[(i,f) for i,f in items if f][:10],flush=True)
if __name__=='__main__':test()
