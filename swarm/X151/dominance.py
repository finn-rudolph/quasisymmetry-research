"""Uniform Q faces used between the exceptional directions of endpoint_cert.
Each domain is given by all its vertices plus all recession rays.
"""
from endpoint import on_cone,a,b,c,X,Y,Z,n,d,B,K,t,g,r,J
from sympy import cancel, symbols
def qface(mode,sg,V,R,args,expected):
    q=on_cone('Q',mode,sg,V,R,args)
    assert cancel(3*q-expected)==0,(q,expected)
def run():
    for sg,x0 in [(1,0),(-1,-2)]:
        print('large tilt, end',sg,flush=True)
        V=[(x0,x0,x0,2+2*x0)]
        ray=(sg,sg,sg,2*sg)
        f=-X**2/(2*n)
        qface(0,sg,V,[ray,(0,-sg,0,0)],
              (b,a,2*a+2,X,Y,X,f),2*X**2*f**2)
        f=a*X*Y/(2*n)
        j=a+b+2
        qface(0,sg,V,[ray,(0,sg,sg,sg)],(b,b,j,X,Y,Y,f),8*j*(2*j+b-2)*Y**2*f**2)
        if sg==1:V=V+[(0,0,0,1),(1,1,1,1)]
        qface(0,sg,V,[ray,(sg,sg,sg,sg)],(a,a,c,a*Y,Y,(a+1)*Y,Z),
              4*(a+4*c)*(c-a-1)*Y**2*Z**2)
        j=1 if sg==1 else -2
        qface(0,sg,[(j,j,j,j)],[(sg,sg,sg,sg)],(a,a,a,a*Y,Y,(a+1)*Y,Z),
              -20*a*Y**2*((a+1)**2*Y**2+Z**2))
        V=[(j,j,j,j)] if sg==1 else [(j,j,j,j),(j,j,j,-j)]
        R=[(sg,sg,sg,sg),(sg,sg,sg,-sg)]
        args=(a,a,c,a*Y,Y,2*(a+1)*Y,Z)
        expect=2*(3*a+2*c)*(c-a-2)*Y**2*2*(a+1)*Y*Z
        qface(1,sg,V,R,args,expect)
        if sg==-1:qface(3,sg,[(-2,-2,-2,2),(-2,-2,-2,4)],[(-1,-1,-1,1)],args,expect)
    print('fast speed, excess spin',flush=True)
    qface(0,1,[(0,0,0,1),(0,0,0,2),(0,1,1,1)],[(0,1,1,1)],
          (b,b,c,X,Y,Y,Z),8*c*(2*c+b-2)*Y**2*Z**2)
    for sg,j in [(1,1),(-1,-2)]:
        print('fast speed, end',sg,flush=True)
        ax=0 if sg==1 else -2
        qface(0,sg,[(ax,j,j,j)],[(0,sg,sg,sg)],(b,b,b,X,Y,Y,Z),
              8*b*(3*b-2)*Y**2*(Y**2+Z**2))
        args=(b,b,c,X,Y,2*Y,Z)
        expected=4*(b+c)*(2*b+c-2)*Y**2*2*Y*Z
        if sg==-1:
            # s pole exponent between -2 and 0. Then c=b+2+ord(s).
            qface(2,sg,[(-2,-2,-2,-2),(0,-2,-2,0)],[(0,-1,-1,-1)],args,expected)
        V=[(0,j,j,j)] if sg==1 else [(0,j,j,j),(0,j,j,2-j)]
        qface(2,sg,V,[(0,sg,sg,sg),(0,sg,sg,-sg)],args,expected)
    print("Q_DOMINANCE_PASS",flush=True)
if __name__=='__main__':run()
