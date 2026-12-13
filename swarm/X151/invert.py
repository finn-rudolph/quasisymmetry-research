"""Triangular high weight subtraction via principal p,T pair."""
from drop10 import *
def div(r,F,f,d,k=2,stamp=True):
    p,T=r.g["P0"],r.g["T0"]
    Q,C=F["Q"],F["C"]
    J=[Q];K=[C]
    for i in range(5):
        J.append(r.D(J[-1]))
        if i<4:K.append(r.D(K[-1]))
    for i in reversed(range(2,8)):
        z=hom(r,f,d,k)
        if not z:break
        A=z.derivative(r.idx["P"+str(i)])
        B=z.derivative(r.idx["T"+str(i)])
        if not (A or B):continue
        a,u=divmod(p*A+T*B,p*p+T*T)
        b,w=divmod(T*A-p*B,p*p+T*T)
        a=a*3/8
        if stamp:print("pivot",d,k,i,len(u),len(w),"Q",a if len(a)<14 else len(a),"C",b if len(b)<14 else len(b),flush=True)
        if u or w or (i==2 and b):break
        f=r.red(f-a*J[i-2]-(b*K[i-3] if i>2 else 0))
    if stamp:print("remain",d,len(cut(r,f,d)),flush=True)
    return f
def main():
    r,F,f=read_10()
    f=div(r,F,f,10)
    inspect(r,f)
if __name__=='__main__':main()
