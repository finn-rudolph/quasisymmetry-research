"""Particular P6 input and verified checkpoint producers.
Run swarm/sw run X209 lean-pressure/gen/quartic_last.py.
"""
from quartic_conic import Curve, conic, mon, var, cO, b, free, adv, checked, tab
from quartic_basis import certificate, define
from quartic_pivots import Rows
from pressure_input_tables import (ONE, qO, const, cstO, addO, subO, negO, mulO, powO,
                                   coeffO, hcO, RO, mean2O)


def fifth(a):
    I = conic(5,a)
    q2 = powO(4,qO,2)
    I.angular = addO(I.angular,mulO(4,cO(var(7)),q2))
    # Longitudinal receives I6 times q^3 starting only at degree six.
    pp = addO(addO(cO(var(16)),mulO(4,cO(var(17)),qO)),mulO(4,cO(var(8)),q2))
    s = conic(4,a).density
    three = cO(const(3))
    m4 = mulO(4,cstO(8,const(1)),addO(
        addO(mulO(4,three,coeffO(4,0,s)),coeffO(2,2,s)),mulO(4,three,coeffO(0,4,s))))
    centered = mulO(4,pp,subO(subO(subO(s,ONE),mulO(4,mean2O(s),qO)),mulO(4,m4,q2)))
    r = [RO(hcO(i,centered)) for i in range(5)]
    inv = subO(negO(r[1]),mulO(4,cstO(4,const(1)),r[2]))
    for i,m,c in ((3,9,10),(4,64,20)):
        inv = subO(inv,mulO(4,cstO(m,const(1)),addO(mulO(4,cO(const(c)),r[i]),RO(RO(r[i])))))
    pref = subO(cstO(a,var(3)),mulO(4,cstO(a*a,{mon(3,3,14):1}),qO))
    I.radial = mulO(4,pref,inv)
    return I


def describe(name,*args):
    print(name,' '.join(str((b.size(t),[len(v) for k,v in sorted(t[1].items())
                                 if sum(k)==max(map(sum,t[1]))])) for t in args),flush=True)


def minor(n,x,i):
    a,c = b.XuO(x),b.XvO(x)
    j,k = (i+1)%3,(i+2)%3
    return b.subO(b.mulR(n,a[j],c[k]),b.mulR(n,a[k],c[j]))


class Last(Curve):
    def emit(self,name,out,extra=''):
        if getattr(self,'large',False):
            out = ['-- Several thousand terms in an entry and its comparison.\nset_option maxRecDepth 65536\n'] + out
        super().emit(name,out,extra)

    def euler(self,pu,pv,e):
        extra = 'public import QS.Proofs.QuarticRigidityQuintic\npublic import QS.Lib.QuarticRigidityGrade'
        for k,i in [('u',2),('u',4),('v',0),('v',3)]:
            out = []
            label = f'x{k}{i}{4-i}'
            checked(out,label,coeffO(i,4-i,pu if k=='u' else pv),
                    f'coeffO {i} {4-i} (p{k}P 4 (input {self.a} 4) xw x4)')
            self.emit('Entry'+label,out,extra)
            extra = ''
        out = []
        for k in ('u','v'):
            rows = ' '.join(f'x{k}{i}{4-i}_T' for i in range(5))
            out.append(f'def top{k} : OTab := hcO 4 (batch x{k}04_N {rows})')
        checked(out,'t5',mulO(b.B,cstO(5,const(1)),hcO(5,e)),
                'mulO B (cstO 5 [(1,0)]) (addO (shiftUO topu) (shiftVO topv))')
        out.append('def y5 : TTab := ⟨x4.N,x4.L,subO x4.T t5⟩')
        self.emit('Euler5',out)
        out = []
        for k in 'uv':
            lines = []
            for i in range(5):
                label = f'x{k}{i}{4-i}'
                lines.append(f'    (rep_eqv hg (rep_coeff hp (i := {i}) (j := {4-i}) (by decide)) {label}_check)')
            out.append(f'''theorem top{k}_rep {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑({self.a} : ℕ)) A ω l₀) :
    Rep (vars d A ω) J 63 (Pressure.degreePart (Pressure.P{k} d (Pressure.shape d 4)) 4) top{k} := by
  have hi := input_ok h (n := 4) (by decide) le_rfl
  have hg := hi.env.guards
  have hr := stage4 h
  have hp := rep_p{k}P hi hr.W (hr.shape.mono (by decide))
  exact batch_rep
'''+'\n'.join(lines)+'\n')
        out.append(f'''theorem t5_rep {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑({self.a} : ℕ)) A ω l₀) :
    Rep (vars d A ω) J B (Pressure.scalar (1 / ((5 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 4)) 5) t5 := by
  have he := grade_euler (topu_rep h) (topv_rep h)
  exact rep_eqv (env h).guards (rep_mul (rep_scalar_inv (by decide)) he) t5_check''')
        self.emit('Top5',out)

    def derivatives(self,l,w):
        for st,pre,op,table in [('Arc','ar','xlP',l),('Wind','wi','wP',w)]:
            for i,k in enumerate('NLT'):
                cuts = ([] if k=='L' else ([3] if self.a==1 else [2,4]))
                self.parts(st+k,pre+k,table[i],f'({op} 5 (fifth {self.a}) y5).{k}',cuts)

    def compute(self,x,pu,pv):
        I = fifth(self.a)
        et = addO(b.shiftUO(pu),b.shiftVO(pv))
        tt = mulO(b.B,cstO(5,const(1)),hcO(5,et))
        y = (x[0],x[1],subO(x[2],tt))
        l,w = b.XlO(5,I,y),b.WO(5,I,y)
        e = hcO(5,b.longO(5,I,y))
        ca = b.mulR(b.B,I.k2i,e)
        z = (addO(x[0],ca),x[1],y[2])
        minors = tuple(minor(4,z,i) for i in range(3))
        jac = hcO(4,b.jacO(4,I,z))
        cb = b.mulR(b.B,I.k,b.intVO(120,jac))
        bf = (z[0],subO(z[1],cb),z[2])
        wb = b.WO(5,I,bf)
        tm = b.terminalO(5,I,bf,5)
        x5 = adv(self.a,5,bf,tm)
        wx = b.WO(5,I,x5)
        tm5 = b.terminalO(5,I,x5,5)
        describe('PuPv',pu,pv)
        describe('tt',tt)
        describe('xl',*l)
        describe('w',*w)
        describe('ca',ca)
        describe('minors',*minors)
        describe('cb',cb)
        describe('wb',*wb)
        describe('x5',*x5)
        describe('wx',*wx)
        describe('pu5',b.PuOf(5,I,wx,x5),b.PvOf(5,I,wx,x5))
        describe('tm5',tm5)
        self.dep = self.ns+'Lower'
        self.large = True
        self.euler(pu,pv,et)
        self.derivatives(l,w)
        out = []
        rows = Rows(self.a)
        rows.prepare()
        for j in ((0,2,3,4) if self.a==1 else (2,)):
            self.jet(out,tm5,5,j,'row5'+str(j),True)
            name = 'Q5' if j==0 else 'C5'+str(j)
            L,jet = self.jets[name]
            q = certificate(rows.polys[name],jet,L)
            print(name,L,len(q))


if __name__ == '__main__':
    for a in (1,2):
        c = Last(a)
        c.compute(*c.fourth(*c.small()))
