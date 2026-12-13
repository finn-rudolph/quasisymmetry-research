from compact import *
class Tilt(Chart):
 def modes(self):
    g=self.g
    u,v,a,b,s,c,z,m,y,n,d,I,K,H=[g[j] for j in "u v a b s c z m y n d I2 K H".split()]
    sub=dict(b=b-v+2*z-2*c*I,s=s+4*z)
    # shift z-curve
    f=self.field
    new=dict(f,b=f['b']+f['v']-2*f['z']+2*f['c']*I,s=f['s']-4*f['z'])
    self.field={j:self.map(h,**sub) for j,h in new.items()}
    self.R=self.map(self.R,**sub)
    self.wt=dict(u=1,v=1,c=1,m=1,b=1,s=1,a=1)
 def symmetry(self):
    for key,f in {**self.field,'R':self.R}.items():
        p=self.parts(f)
        print(key, 'pure',p.get(0), 'linear',p.get(1))
if __name__=='__main__':
    v=Tilt()
    v.modes()
    v.symmetry()

def linear():
 import sympy as sy
 v=Tilt()
 v.modes()
 print("vanishing at d=0:",[(nm,f.subs(dict(d=0,u=0,v=0,a=0,b=0,s=0,c=0))) for nm,f in {**v.field,'R':v.R}.items()])
 z=sy.Symbol("z")
 vars=['u','v','a','b','s','m']
 def lin(f):
    l=v.parts(f).get(1,v.zero)
    return [sy.sympify(str(l.derivative(v.idx[j])),locals=dict(y=1,d=1)) for j in vars]
 A=sy.Matrix([lin(v.field[j]) for j in vars])
 A[-1,-1]=-2
 print(A)
 r=sy.Matrix([lin(v.R)])
 print("r",r)
 rows=[r]
 for i in range(6):
    r=(z*(1+z*z)*r.diff(z)+r*A).applyfunc(sy.expand)
    rows.append(r)
 M=sy.Matrix.vstack(*rows)
 print('rank at 1',M.subs(z,1).rank())
 print('det',sy.factor(M[:6,:].det(method="domain-ge")))
 print("ker",M.nullspace())
def orders():
 q=Tilt()
 q.modes()
 for name,f in {**q.field,'R':q.R}.items():
    print('---',name)
    for i,p in sorted(q.parts(f,dict(a=1,b=1,s=1,u=1,v=1,c=1,y=1)).items()):
        if i>2:break
        r=q.parts(p,dict(m=1))
        for j,h in r.items():
            if j:print(i,j,len(h),h if len(h)<50 else '')
