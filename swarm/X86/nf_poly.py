"""Univariate polynomial arithmetic over an exact rational simple number field."""
from flint import fmpq_poly as Poly, fmpq as Q


class Field:
    def __init__(self,mod):
        self.mod=mod/mod.leading_coefficient()
        self.zero=Poly([]);self.one=Poly([1])
    def inv(self,a):
        g,u,_=a.xgcd(self.mod)
        assert g.degree()==0
        return (u/g[0])%self.mod
    def trim(self,a):
        a=list(a)
        while a and not a[-1]:a.pop()
        return a
    def monic(self,a):
        a=self.trim(a)
        if not a:return []
        u=self.inv(a[-1])
        return [(v*u)%self.mod for v in a]
    def divmod(self,a,b):
        a=self.trim(a);b=self.trim(b);assert b
        q=[self.zero]*max(0,(len(a)-len(b)+1))
        lc=self.inv(b[-1])
        while len(a)>=len(b):
            j=len(a)-len(b);v=(a[-1]*lc)%self.mod;q[j]=v
            for k,c in enumerate(b):
                if c:a[j+k]=(a[j+k]-v*c)%self.mod
            a=self.trim(a)
        return self.trim(q),a
    def gcd(self,a,b):
        a=self.monic(a);b=self.monic(b)
        while b:a,b=b,self.monic(self.divmod(a,b)[1])
        return a
    def add(self,a,b):
        return self.trim([((a[i] if i<len(a) else self.zero)+(b[i] if i<len(b) else self.zero))%self.mod
                          for i in range(max(len(a),len(b)))])
    def mul(self,a,b):
        if not a or not b:return []
        out=[self.zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                if x and y:out[i+j]+=x*y
        return self.trim([v%self.mod for v in out])
    def power(self,a,j):
        if j==0:return [self.one]
        p=self.power(a,j//2);p=self.mul(p,p)
        return self.mul(p,a) if j%2 else p
    def scale(self,a,k):return self.trim([(x*k)%self.mod for x in a])
    def from_plane(self,f):
        coeff={}
        for (i,j),v in f.terms():coeff.setdefault(int(j),{})[int(i)]=v
        out=[]
        for j in range(max(coeff,default=-1)+1):
            row=coeff.get(j,{})
            out.append(Poly([row.get(i,0) for i in range(max(row,default=-1)+1)])%self.mod)
        return self.trim(out)


def uni_from_plane(p,k=0):
    v={}
    for e,c in p.terms():
        assert not e[1-k]
        v[int(e[k])]=c
    return Poly([v.get(i,0) for i in range(max(v,default=-1)+1)])


def generic_field(plane,forms,guard,witness=None):
    p=forms["DH"];q=None
    for k in ("T_DH","T_c_sum","T_d_difference"):
        res=p.resultant(forms[k],"h")
        assert res
        q=res if q is None else q.gcd(res)
    q=q//q.gcd(q.derivative("r"));q=q/q.leading_coefficient()
    print("squarefree rate bound",plane.describe(q),flush=True)
    for f,_ in q.factor()[1]:
        K=Field(uni_from_plane(f));guard0=K.from_plane(guard)
        if not guard0:
            print("r degree",K.mod.degree(),"guard is identically zero",flush=True);continue
        common=K.from_plane(p);assert common
        if witness and K.mod.degree()>2:
            from nf_witness import generic_witness
            vv=[K.from_plane(forms[k]) for k in ("T_DH","T_c_sum","T_d_difference")]
            if generic_witness(K,common,vv,guard0,witness):continue
        for k in ("T_DH","T_c_sum","T_d_difference"):
            common=K.gcd(common,K.from_plane(forms[k]))
            print("r degree",K.mod.degree(),k,"remaining h degree",len(common)-1,flush=True)
            if len(common)==1:break
        while len(common)>1:
            den=K.gcd(common,guard0)
            if len(den)==1:break
            common,rem=K.divmod(common,den);assert not rem
        print("r degree",K.mod.degree(),"admissible h degree",len(common)-1,flush=True)
        if len(common)>1:return False
    return True
