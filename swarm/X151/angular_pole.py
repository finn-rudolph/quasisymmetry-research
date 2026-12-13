from polar import derive,group
from zero_norm import coeff,J,sy
A,U,V,t,w,a,k,n=sy.symbols("A U V t w a k n")
def weights(aa,c=0,d=1,X=0,q=0):
    # log amplitude velocity either O(p) or (if G vanishes) O(D)
    return dict(G=-c,gi=c,x=X,T=aa,p=aa,a=aa+q,b=aa+d,b1=2*(aa+d))
def info(r,fs):
    for name in ["A","B","R"]:
        f=fs[name]
        print(name,len(f),flush=True)
        for opts in [(1,0,0,0,0),(0,0,1,0,0),(1,0,1,0,0),(0,1,1,0,1),(1,1,1,0,1),(1,0,0,1,0)]:
            g=group(r,f,**weights(*opts))
            t=max(g)
            print(opts,t,len(g[t]),g[t] if len(g[t])<=5 else '...',flush=True)
def main():
    r,fs=derive()
    info(r,fs)
if __name__=='__main__':main()
