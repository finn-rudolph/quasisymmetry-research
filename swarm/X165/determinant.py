import sympy as s
U,V,L,R,Z,W=s.symbols('U V L R Z W')
flow={U:4*U**2-6*U*V+8*V**2,V:2*U*V-2*V**2,R:2*Z,Z:(V-2*U)*Z,W:-2*V*W}
def D(f):return s.expand(sum(f.diff(i)*a for i,a in flow.items()))
p1=D(U)
p2=D(p1)
p3=D(p2)
y2=D(V)+V*V
y3=D(y2)+V*y2
K=s.expand(-2*U*U*y2-2*U*p1*V+2*U*p2-U*y3+2*p1*p1-p1*y2+p2*V+p3)
F=-5*Z-s.Rational(13,2)*R*V+K*W
def main():
    print('K',K)
    rows=[F]
    for idx in range(5):rows.append(D(rows[-1]))
    a=s.linear_eq_to_matrix(rows,[Z,R,W])[0]
    for idx in range(2,6):
        b=s.factor(a[[0,1,idx],:].det().subs(V,1))
        print(idx,b)
        if idx==2:gg=b
        else:gg=s.gcd(b,gg)
    print('gcd',s.factor(gg))
    print('V0 matrix',a.subs({V:0,U:1})[:3,:])
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)
