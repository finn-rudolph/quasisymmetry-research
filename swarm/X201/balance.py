"""Differentiate the angular R31 solve and homogenize at a large angle.

Run with swarm/sw run X201 swarm/X201/balance.py [--check] from the root.
Leads to B in the variables u,b,t=m/x, h=1/x, q=G h².
"""

import sys
emit_check = '--check' in sys.argv
sys.argv.append('--check')
from pull import *
import pull
pull.check = emit_check
l,h,t,q,Y,u,b,i,N=s.symbols('l h t q Y u b i N')
kap=-L*(x+e*m)/2
dk=L*(H22/2+3*H13*m/2+3*H04*m*m)+3*H04*l*g*g+e/4*(2*L*y+L*(2*I+P/2-s.Rational(1,2))-I**2*g+1)-3*e/2*(2*L*x*m*y+(L+2*g*y)*y+L*m*dy-g*dx)-kap*k
ds={G:kap*G,g:-kap*g,L:L*(2*x-kap),x:dx,y:dy,k:dk,T:dT,m:1+2*y*l*g}
df=sum(F.diff(a)*r for a,r in ds.items())
Braw=(df+(kap-4*x)*F-6*e*g*Fd+(72*H04*m**2+36*H13*m)*(L*L*G+2*L*y))/2
Bpre,QB,RB=normal(Braw)
B,SB=Bpre,s.Integer(0)
while True:
    B=B.expand()
    z=sum(X/(l*L) for X in B.as_ordered_terms() if X.has(l) and X.has(L))
    if not z:break
    SB+=z
    B-=z*(L*l-1)
assert not (Braw-B-QB*(x**2+y**2-G)-RB*(G*g-1)-SB*(L*l-1)).expand()
print('B',len(B.as_ordered_terms()),'quotients',*[len(a.as_ordered_terms()) for a in (QB,RB,SB)],flush=True)
Bargs=cvars+' L l G g m x y T k'
cvals=['c.e','c.P','c.I','(c.higher 0 4)','(c.higher 1 3)','(c.higher 2 2)','(c.higher 3 1)','c.a₃']
pc=' '.join(f'(algebraMap ℝ K {z})' for z in cvals)
bhdr=hdr.replace('MixedArcWeightedInputs','MixedArcPullRate').replace('pull.py','balance.py')
bout=bhdr+'''
-- Polynomial reductions first, then substitution of profile parameters.
set_option linter.unusedVariables false

-- The homogenized derivative row has 154 monomials.
set_option maxHeartbeats 1000000 in
'''+def0('poly',Bargs,B)
bout+="""
-- Differentiate the 42-term polynomial in its eight varying arguments.
set_option maxHeartbeats 5000000 in
theorem compare (D : K → K) (hd : QS.MomentField.IsRealDeriv D)
    (e P I H04 H13 H22 H31 a3 L l G g m x y T k : K)
    (he : D e = 0) (hP : D P = 0) (hI : D I = 0)
    (hv : D H04 = 0) (h13 : D H13 = 0) (h22 : D H22 = 0) (h31 : D H31 = 0)
    (hn : x^2+y^2 = G) (hg : G*g = 1) (hl : L*l = 1)
    (dG : D G = κ e L x m * G) (dg : D g = -κ e L x m * g)
    (dL : D L = L*(2*x-κ e L x m)) (dm : D m = 1+2*y*(l*g))
    (dX : D x = (2*y-T)*y-L*G/4+(-(e*L*m)/4)*x)
    (dY : D y = (T-2*y)*x+(-(e*L*m)/4)*y)
    (dT : D T = k-(-(e*L*m)/4)*(2*T+L*y/2))
    (dK : D k = kdot e P I H04 H13 H22 L l G g m x y T k) :
    D (normF e P I H04 H13 H22 H31 a3 L G g m x y T k) +
      (κ e L x m-4*x)*normF e P I H04 H13 H22 H31 a3 L G g m x y T k -
      6*e*g*normD e P I H04 H13 H22 H31 a3 L G g m x y T k +
      (72*H04*m^2+36*H13*m)*(L^2*G+2*L*y) =
        2*poly e P I H04 H13 H22 H31 a3 L l G g m x y T k := by
  simp only [normF,hd.sub,hd.add,hd.mul,hd.neg,hd.div_ofNat,hd.ofNat,hd.one,hd.sq,hd.cube,
    he,hP,hI,hv,h13,h22,h31,dG,dg,dL,dm,dX,dY,dT,dK,zero_mul,mul_zero,zero_add,add_zero]
  unfold normD poly kdot κ
"""
bout+=f"""  linear_combination ({lean(2*QB)}) * hn + ({lean(2*RB)}) * hg + ({lean(2*SB)}) * hl

variable {{I w iw m f x y T J L G g k : K}} {{D : K → K}} {{c : Profile}}

theorem State.polynomial (r : State D I c w iw m f x y T J L G g k) :
    poly {pc} L L⁻¹ G g m x y T k = 0 := by
  have hd := r.s.hC.deriv
  have h := r.solve_rate
  unfold F Q at h
  rw [compare D hd _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    (hd.const _) (hd.const _) (hd.const _) (hd.const _) (hd.const _) (hd.const _) (hd.const _)
    r.norm r.heq (mul_inv_cancel₀ r.l0) r.dg r.dig r.dl (by rw [r.s.arc.dm,r.inv])
    (by rw [r.dx,r.beta]) (by rw [r.dy,r.beta]) (by rw [r.dt,r.beta]) r.dk] at h
  exact (mul_eq_zero.mp h).resolve_left two_ne_zero
"""
output('Polynomial',bout+tail)

