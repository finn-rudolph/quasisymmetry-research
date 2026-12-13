"""X162 exact ordinary curvature checks. No X161 imports.

In z=1/(y k), use D=-V d/dz, X=zx, U=zY, P=V/z.
Build jet convolutions directly from coefficient lists of the unknowns.
"""
import traceback
from flint import fmpq as Q
from series import Ring
from cartesian import raw,reduced,osc

weights = {"x":1, **{f"{a}{i}":1+i for a in "PT" for i in range(10)},
           **dict.fromkeys(osc,0)}


class Local(Ring):
    def __init__(self,tab,y2,stage):
        super().__init__("A S E W d0 V1 V2 U1 U3 U4 rx rv ru")
        self.y2=y2
        A,S,E,W,d,nb,bl=self.get("A S E W d0 b20 b11")
        self.X=[self.o if stage in {"linear","mixed"} else self.z]
        self.U=[S if stage=="mixed" else self.z]
        self.V=[self.o]
        self.fixed=dict(I2=W*self.h,b02=nb+E)
        power = dict(Q=4,C=5,M=5,N=7)
        if stage=="early":
            self.depth=2
        elif stage=="fast":
            self.rules.insert(0,A*A+self.n**2/2)
            self.depth=6
            d=7+12*E
            self.fixed.update(b11=self.z)
        else:
            spin2=Q(29,16)/y2-4 if stage=="mixed" else Q(0)
            if stage=="mixed":
                self.rules.insert(0,S**2-spin2)
            d=(8+20*y2*(4+spin2))*self.o
            self.fixed.update(c21=-(12*E+2-d)*bl/4)
            self.depth=0 if stage=="mixed" else 3
            power.update(M=4)
            if "B" in tab:
                power["B"]=10
        self.fixed.update(pp=2-2*nb+2*E-d)
        self.setup(tab,power)

    def setup(self,tab,power):
        self.eq={k:self.scaled(tab[k],p,weights,self.depth,self.fixed,self.y2)
                 for k,p in power.items()}

    def insert(self,**patch):
        for poly in [self.X,self.U,self.V]:
            poly[:]=[self.sub(v,**patch) for v in poly]
        self.eq={name:[(d,sig,self.sub(c,**patch)) for d,sig,c in row]
                 for name,row in self.eq.items()}

    def append(self):
        self.X.append(self.g["rx"])
        self.U.append(self.g["ru"])
        self.V.append(self.g["rv"])

    def equations(self):
        D=self.V
        m=len(D)-1
        assert m<=self.depth
        # Normalized jets (m+1 terms). Euler recurrence preserves this precision.
        def derivative(f,loss):
            return [self.trim(sum(((loss-i)*f[i]*D[r-i] for i in range(r+1)),self.z))
                    for r in range(m+1)]
        data={"x":self.X,"T0":self.U,"P0":[x+y for x,y in zip(self.X,self.V)]}
        for name in "TP":
            for i in range(1,9):
                data[name+str(i)]=derivative(data[name+str(i-1)],i)
        # Transport pairs. The next term uses only already available orders.
        for a,b,harm in [("a","b",1),("c","d",2),("a3","b3",1),("c3","d3",3)]:
            data[a],data[b]=[self.g[a]],[self.g[b]]
            for order in range(1,m+1):
                for first,second,sign in [(a,b,1),(b,a,-1)]:
                    rhs=sign*harm*self.n*data[second][order-1]
                    rhs-=sum((i*data[first][i]*D[order-i] for i in range(1,order)),self.z)
                    data[first].append(self.trim(rhs/order))
        f=self.evaluate(self.eq,data,m)
        ric=derivative(self.X,1)[m]-sum((v*self.X[m-i] for i,v in enumerate(self.X)),self.z)
        ric-=self.n**2*(int(m==2)-self.y2**2*int(m==6))
        if m>=3:
            ric-=2*self.n*self.y2*self.U[m-3]
        f["R"]=self.trim(ric)
        return f

    def impose(self,eq,name,s):
        val=self.solve(eq[name],s)
        self.insert(**{s:val})
        for k in eq:
            eq[k]=self.sub(eq[k],**{s:val})
        return val


def linear(tab,y2,mixed=False):
    r=Local(tab,y2,"mixed" if mixed else "linear")
    a,h,S,B=r.get("a ni S b11")
    print("Linear slope squared",y2)
    eq=r.equations()
    if mixed:
        z=eq["M"]
        needed=9*S*a*h/2
        assert z-z.subs(dict.fromkeys(osc,0))==needed
        print("M forcing",needed,"S^2",Q(29,16)/y2-4)
        return
    c30=r.impose(eq,"M","c30")
    assert not any(eq.values())
    print("constant M yields c30",c30)
    for j in range(1,4):
        r.append()
        eq=r.equations()
        for op,unknown in [("R","rv"),("Q","rx"),("C","ru")]:
            r.impose(eq,op,unknown)
        if j==1:
            q=r.trim(r.n*eq["B"])
            assert q==B*q.derivative("b11") and q.derivative("b11").is_constant() and q
            print("n B1",q)
            r.insert(b11=r.z)
            m=r.trim(r.n**2*eq["M"].subs({"b11":0}))
        if j==3:
            b=r.trim(r.n**2*eq["B"])
            assert all(u.derivative("a")*a==u for u in [m,b])
            z=r.trim(b*m.derivative("c12").derivative("a")-m*b.derivative("c12").derivative("a"))
            assert z==a*z.derivative("a") and z and z.derivative("a").is_constant()
            print("M1 and B3 combination",z)


def early(tab):
    r=Local(tab,Q(-1,4),"early")
    A,B,d,U,V,n,h=r.get("A b11 d0 U1 V1 nu ni")
    assert not any(r.equations().values())
    r.X.append(A)
    r.U.append(U)
    r.V.append(V)
    f=r.equations()
    assert f["N"]==-32*V
    print("Fast N1",f["N"])
    r.insert(V1=r.z)
    r.append()
    f=r.equations()
    X2=r.impose(f,"R","rx")
    U2=r.impose(f,"C","ru")
    assert X2==-A**2-n**2 and not U2
    val=r.impose(f,"Q","E")
    assert val==r.trim((d+4)*A**2*h**2/6+A*B*h+d/6-r.o/4)
    print("Q2 gives E",val,"N2",f["N"])
    assert f["N"]==-32*(2*A**2+n**2)/5


def fast(tab):
    r=Local(tab,Q(-1,4),"fast")
    A,E,n,h,U,V,Z,Y=r.get("A E nu ni U1 V2 U3 U4")
    r.X.extend([A,r.trim(-A*A-n*n)])
    r.U.extend([U,r.z])
    r.V.extend([r.z,V])
    assert not any(r.equations().values())
    a,b,c,d,t,j,W,v=r.get("a b c d c12 c21 W b20")
    needed={}
    for m in range(3,7):
        r.append()
        eq=r.equations()
        r.impose(eq,"R","rx")
        r.impose(eq,"Q","rv")
        if m==3:
            r.insert(ru=Z)
            eq={key:r.sub(val,ru=Z) for key,val in eq.items()}
            f=r.impose(eq,"M","c30")
            assert f==t-6*E**2/5-13*E/5-47*r.o/60-7*A*h*j/5
            print("Fast M3 gives c30",f)
            # c30, c12, E, c21 real, A/n purely imaginary and nonzero
            r.insert(c21=r.z)
            eq={key:r.sub(val,c21=r.z) for key,val in eq.items()}
            first=r.impose(eq,"C","U1")
            print("Fast U1",first)
            assert eq["N"].derivative("V2")==32*A/3
            r.impose(eq,"N","V2")
            assert not any(eq.values())
        elif m==4:
            r.insert(ru=Y)
            eq={key:r.sub(val,ru=Y) for key,val in eq.items()}
            T=W+3*v+4*t
            R=3648*E**3+2744*E**2-(120*E+110)*T-1902*E-1315
            assert eq["C"]==-n*A*R/10
            print("Fast C4 / (-n A / 10)",R)
        else:
            r.impose(eq,"C","ru")
            needed[m]=eq
    z=r.trim(needed[5]["N"]-8*(needed[6]["M"]+A*needed[5]["M"])/5)
    # All unsolved jets must be gone, before selecting the nonconstant terms.
    assert not any(z.derivative(s) for s in "rx rv ru U1 V2 U3 U4 c30 c21".split())
    change=z-z.subs(dict.fromkeys(osc,0))
    L=T/200-19*E*E/125+89*E/1000+161*r.o/2000
    H=2*L+89*r.o/600-3*E/50
    assert change==n*n*a*L+n*A*b*H-(n*n*c+n*A*d)/50
    assert not change.derivative("U3") and not change.derivative("U4")
    print("Fast combination, two first amplitudes",L,H)
    forced=r.solve(H-2*L,"E")
    rem=r.sub(R+200*(120*E+110)*L,E=forced)
    assert rem==Q(398483,27)
    print("After separation E",forced,"residual",rem)


if __name__=="__main__":
    try:
        source = raw()
        tabs4 = reduced(source,width=4)
        tab = reduced(source,width=5)
        linear(tabs4,Q(-3711,57904),True)
        for y2 in [Q(-1,9),Q(5,583)]:
            linear(tab,y2)
        early(tabs4)
        fast(tabs4)
        print("PASS. All four ordinary slopes with arbitrary first oscillator.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
