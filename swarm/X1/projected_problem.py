"""Physical planar S5 problem for the separate variable-projection experiment."""
import json,os
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from decimal_tower import DecimalTower
from operator_jacobian import operator_jacobian,differential_orders
from order4_projection import columns,project_order4
from projected_jacobian import full_projected_jacobian

class ProjectedProblem:
    def __init__(self,source,digits):
        data=json.load(open(source));assert data['N']==5 and data['planar'] and not data.get('infl',False)
        self.K=data['K'];self.digits=digits;getcontext().prec=digits
        self.tw=ArbTower(5,self.K,True,digits=digits+30)
        self.decimal=DecimalTower(5,self.K,True,digits=digits)
        self.x=np.array([Decimal(v) for v in data['xf']],dtype=object)
        gauge={self.tw.sl['g4'].start,self.tw.sl['lam4'].start}
        if os.environ.get('X1_ORDER2_FIXED','0')=='1':
            gauge|={self.tw.sl['g2'].start,self.tw.sl['lam2'].start}
        assert all(self.x[i]==0 for i in gauge),'supply an already gauged source'
        self.idx=np.array([int(i) for i in self.tw.ifree if int(i) not in gauge])
        lookup={int(i):j for j,i in enumerate(self.tw.ifree)}
        self.opcols=[lookup[int(i)] for i in self.idx]
        affine=set(int(i) for i in columns(self.tw))
        self.affine_positions=[j for j,i in enumerate(self.idx) if int(i) in affine]
        self.units=[self.tw.sl['sig'].start+1,self.tw.sl['kap'].start,
                    self.tw.sl['j1'].start,self.tw.sl['P1'].start]
    def array(self,a):
        def dec(v):return Decimal(v.mid().str(self.digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v))
        return np.array([dec(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def evaluate(self,x):
        r,J=operator_jacobian(self.tw,x,orders=differential_orders(self.tw))
        return self.array(r),self.array(J[:,self.opcols])
    def project(self,x,w):return project_order4(self.tw,x,w,self.digits)
    def initial_weights(self,r,J,x):
        scales=np.array([max(Decimal(1),abs(x[i])) for i in self.idx],dtype=object)
        return np.array([1/max(Decimal(1),abs(v),max(abs(a) for a in row))
            for v,row in zip(r,J*scales[None,:])],dtype=object)
    def scales(self,J,w):
        norms=[max(abs(v) for v in col) for col in (J*w[:,None]).T]
        return np.array([1/v if v>Decimal('1e-60') else Decimal(1) for v in norms],dtype=object)
    def projected_jacobian(self,x,r,J,w,scales,progress=None):
        if os.environ.get('X1_MIXED_OPERATOR','0')=='1':
            from projected_mixed_fast import fast_projected_jacobian
            return fast_projected_jacobian(x,J,r,self.idx,w,scales,self.affine_positions,
                lambda y:self.evaluate(y)[1],self.digits,self.tw.sl['g4'].start,
                list(self.tw.labels),progress)
        return full_projected_jacobian(x,J,r,self.idx,w,scales,self.affine_positions,
            lambda y:self.evaluate(y)[1],self.digits,progress)
