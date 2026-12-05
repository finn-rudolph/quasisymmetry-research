"""Quadratic and cubic angular forms on the two pure-L models."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from l_cubic import jet3

def branch(rows,w0):
    W=rows['W'];pivot=s.factor(W.diff(w).subs({a:0,w:w0}))
    wx=[w0,0,0,0]
    for n in (1,2,3):wx[n]=s.factor(-jet3(W,w0,wx,n)/pivot)
    return wx

def main(engine):
    fs=angular(engine,5,2)
    v,x,y=s.symbols('v x y')
    keys=['W','H','B','DW','DB','DB2','Z','DH','DDH']
    for title,sub in [('strict L equal corrections',{l:1,a:x*a,j:a,f:(4-o)*x**2*a}),
                      ('four mixed',{l:1,f:0,o:4,a:x*a,j:y*a}),
                      ('four j~a^2',{l:1,f:0,o:4,j:y*a**2})]:
        rows={k:s.expand(fs[k].subs(sub,simultaneous=True)) for k in keys}
        for name,w0 in [('affine',s.Rational(1,16)),('axial',s.Integer(0))]:
            wx=branch(rows,w0);print(title,name,'w1',wx[1],flush=True)
            for key in keys[1:]:
                out=[jet3(rows[key],w0,wx,k) for k in (1,2)]
                if name=='affine' and title=='four j~a^2':out.append(jet3(rows[key],w0,wx,3))
                print(key,*(s.factor(z) for z in out),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
