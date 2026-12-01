"""Multiprecision spot checks of the remaining cusp jet, with the smooth formula for H."""
import json
import mpmath as mp

def moments(h,P,d,g,nmax=6):
    def at(A,B,n):
        return mp.fsum(A[j]*B[n-j] for j in range(max(0,n-len(B)+1),min(n+1,len(A))))
    one=mp.mpf(1);zero=mp.mpf(0);w=[4*one];m=[zero];u=[one/4]
    X=[-h*h/(1+h*h)];Y=[-h/(1+h*h)]
    Q=[Y[0]];A=[Y[0]];R=[h*h/(1+h*h)];beta=[1/h];forcing=[P/4]
    for n in range(1,nmax+1):
        w.append(2*at(X,w,n-2)/n);m.append(2*at(Y,u,n-2)/n)
        u.append(-at(w,u,n)/4)
        A.append(at(w,forcing,n-1)/n);Q.append(A[n]/(n+1))
        forcing.append(-d*m[n]-g*(at(m,m,n)+at(u,u,n))/2)
        R.append(at(X,X,n)+at(Y,Y,n))
        beta.append((Q[n]-at(w,Y,n)/2-at(R,beta,n))/R[0])
        rx=-at(beta,Y,n)+2*at(Y,Y,n-2)-w[n]/4
        ry=at(beta,X,n)-2*at(X,Y,n-2)
        det=n*n-1+1/(h*h)
        X.append((rx*(n+1+2*X[0])-(1/h-2*Y[0])*ry)/det)
        Y.append(((n+1+2*Y[0]/h)*ry+(1/h+2*X[0]/h)*rx)/det)
        R[n]+=2*(X[0]*X[n]+Y[0]*Y[n]);beta[n]+=2*X[n]/h-2*Y[n]
    dx=[];dy=[];H=[];T=[]
    for n in range(nmax+1):
        dx.append((n+1)*X[n]-2*at(Y,Y,n-2));dy.append((n+1)*Y[n]+2*at(X,Y,n-2))
        H.append(2*(n==0)+at(w,w,n)/16-at(dx,dx,n)-at(dy,dy,n))
        T.append(at(u,H,n)-at(m,A,n))
    Tp=[(j+1)*t for j,t in enumerate(T[1:])];c=P/4+g/32
    return [at(u,Tp,n)-2*c*m[n]+d*(at(m,m,n)+at(u,u,n))/2 for n in range(nmax)]

def main():
    mp.mp.dps=85
    for j in range(-20,21):
        h=mp.power(10,mp.mpf(j)/5)
        P=mp.sqrt(6)*h*h/((1+h*h)*mp.sqrt(1+4*h*h))
        def fun(d,g):return tuple(moments(h,P,d,g,4)[2:4])
        d,g=mp.findroot(fun,(mp.mpf(0),mp.mpf(0)),tol=mp.mpf('1e-65'))
        K=moments(h,P,d,g)
        print(json.dumps(dict(h=mp.nstr(h,23),Phi=mp.nstr(P,23),d=mp.nstr(d,23),g=mp.nstr(g,23),
                              fitted=mp.nstr(max(map(abs,K[1:4])),6),K4=mp.nstr(K[4],35),K5=mp.nstr(K[5],20))))
if __name__=='__main__':main()
