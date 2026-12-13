from vbound import *
def check(r,F):
    b,H=s.symbols('b20 c30')
    g=r.g
    F={n:sub(r,f,j4=0,c30=g['b20']/3) for n,f in F.items()}
    N=F['N']
    ct=group(r,N,**wt(-1,0))[2]
    print('N2',ct)
    F['N']=N-ct
    C=F['C']
    for l0,t0 in ((-rat(2,3),rat(1,2)),(-rat(1,4),1),(-rat(1,4),rat(3,4)),(-rat(1,4),0)):
        print('case',l0,t0)
        v=s.Symbol('v')
        A=env(1+v,Z,1/v,1/v,c,1,v)
        if t0==1:A=env(1+v,Z,1/v,1/v,s.S.One,1,v)
        for n,f in F.items():
            if t0==1:f=source_row[n]
            w,z=at(r,f,wt(l0,t0))
            h=coeff(r,z,A)
            print(n,w,s.factor(h if t0==1 else h.subs(b,-v-s.S.Half)))
if __name__=='__main__':
    r,source_row=source()
    check(r,source_row)
