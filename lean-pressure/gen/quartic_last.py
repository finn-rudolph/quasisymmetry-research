"""P6 columns at both speeds. The handwritten applications live in Proofs.
Run swarm/sw run X254 lean-pressure/gen/quartic_last.py from the repository root.
Both the old endpoint command and the old candidate command now emit only
the selected production data. Neither can replace an application.
"""
from quartic_conic import Curve, conic, mon, var, cO, b, free, adv, checked
from quartic_fixed import tab
from quartic_basis import basis, certificate, define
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


class Last(Curve):
    def emit(self, name, out, extra=''):
        if self.large:
            out = ['-- Several thousand terms in an entry and its comparison.\nset_option maxRecDepth 65536\n'] + out
        super().emit(name, out, extra)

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

    def half_shape(self, I, y):
        # HalfDirect uses the operation itself. No partial longitudinal table.
        for stage, pre, op, tables in [('Arc','ar','xlP',b.XlO(5,I,y)),
                                       ('Wind','wi','wP',b.WO(5,I,y))]:
            for k, t in zip('NLT', tables):
                self.table(stage+k, pre+k, t, f'({op} 5 (fifth 2) y5).{k}')
        self.emit('Y5', ['def ar : TTab := ⟨arN,arL,arT⟩',
                         'def wi : TTab := ⟨wiN,wiL,wiT⟩',
                         'def long5rOp : OTab := hcO 5 (lonOf 5 (fifth 2) wi ar)'],
                  'public import QS.Proofs.QuarticRigidityDisplacement')
        self.dep = 'HalfDirect'

    def full_shape(self, ca, cb, wb):
        self.table('Normal','a5',ca,
            'mulO B (fifth 1).k2i (hcO 5 (lonP 5 (fifth 1) y5))', correction=True)
        out = ['def z5 : TTab := ⟨addO y5.N a5,y5.L,y5.T⟩']
        checked(out, 'b5', cb,
            'mulO B (fifth 1).k (intVO (Nat.factorial 5) (hcO 4 (jacP 4 (fifth 1) z5)))', correction=True)
        out.append('def bf5 : TTab := ⟨z5.N,subO z5.L b5,z5.T⟩')
        self.emit('Binormal',out)
        for k,t in zip('NLT',wb):
            self.table('BeforeW'+k,'bw'+k,t,f'(wP 5 (fifth 1) bf5).{k}')
        self.emit('BeforeW',['def bw : TTab := ⟨bwN,bwL,bwT⟩'],
                  'public import QS.Proofs.QuarticRigidityLast')

    def free5(self, tm, wx):
        out = []
        checked(out,'f5',free(1,5,tm),'mulO B (cstO 20 [(1,256^1+256^3)]) (curl 3 1 pu32 pv41)')
        out.append("""def x5 : TTab := addFree bf5 5 f5
def wx : TTab := WaddLO 5 (fifth 1) bw (g5 f5)

theorem scale_before : scaleOk bf5.L = true := by decide +kernel
theorem scale_g5 : scaleOk (g5 f5) = true := by decide +kernel""")
        self.emit('Free5',out)
        self.table('FreeWind','freeL',wx[1],'(wP 5 (fifth 1) x5).L')
        self.emit('Ready5',['def wdone : TTab := ⟨wx.N,freeL,wx.T⟩'])

    def entry(self, I, X, W, j):
        # Column j uses [u^(4-j) v^(j+1)]Pu and [u^(5-j) v^j]Pv.
        names = []
        for k,(u,F) in enumerate([('u',b.PuOf),('v',b.PvOf)]):
            i = 4-j+k
            name = f'p{u}{i}{5-i}'
            names.append(name)
            value = coeffO(i,5-i,F(5,I,W,X))
            if self.a == 1:
                inputs = 'bw bf5' if j else 'wdone x5'
                self.table(name.upper(),name,value,f'coeffO {i} {5-i} (p{u}P 5 (fifth 1) {inputs})')
            else:
                assert j == 2
                out = []
                tab(out,name,value)
                out.append(f"""theorem {name}_check : eqvO
    (coeffO {i} {5-i} (p{u}P 5 (fifth 2) (wP 5 (fifth 2) rawBf5) rawBf5)) {name} = true :=
  Eq.trans (Split.out{u.upper()}_compare {name}) (by decide +kernel)""")
                self.emit(name.upper(),out,f'public import QS.Data.QuarticRigidityHalfSplitOUT{u.upper()}')
        return names

    def finish(self,I,bf,wb,tm,x5,wx,tm5,rows):
        if self.a==1:
            self.entry(I,bf,wb,1)
            self.free5(tm,wx)
            keys = [2,3,4,0]
        else:
            keys = [2]
        for j in keys:
            u,v = self.entry(I,x5 if not j else bf,wx if not j else wb,j)
            name = 'Q5' if not j else 'C5'+str(j)
            out = []
            self.jet(out,tm5,5,j,f'curl {4-j} {j} {u} {v}',True)
            self.emit('Jet'+name,out)
            L,jet = self.jets[name]
            q = certificate(rows.polys[name],jet,L)
            out = [define('quot'+name,q)]
            if self.a == 2:
                assert name == 'C52' and L == 48
                out.append("""theorem transferGuard :
    (RawHalf.pC52.all (fun t => valid t.2 (code t.2)) &&
      noCarry (orAll [(1, 20)]) (orAll jetC52) &&
      noCarry (orAll face) (orAll quotC52)) = true := by
  decide +kernel

theorem transferRemainder :
    isNil (redP (addP (mulP face quotC52)
      (addP (shiftP 48 0 (recode RawHalf.pC52)) (negP (mulP [(1,20)] jetC52))))) = true := by
  decide +kernel""")
                self.emit('QuotC52',out)
            else:
                out.append(f"""theorem transfer{name} : transfer RawFull.p{name} jet{name} quot{name} {L} = true := by
  decide +kernel""")
                self.emit('Basis'+name,out)

    def compute(self,x,pu,pv):
        I = fifth(self.a)
        et = addO(b.shiftUO(pu),b.shiftVO(pv))
        tt = mulO(b.B,cstO(5,const(1)),hcO(5,et))
        y = (x[0],x[1],subO(x[2],tt))
        e = hcO(5,b.longO(5,I,y))
        ca = b.mulR(b.B,I.k2i,e)
        z = (addO(x[0],ca),x[1],y[2])
        jac = hcO(4,b.jacO(4,I,z))
        cb = b.mulR(b.B,I.k,b.intVO(120,jac))
        bf = (z[0],subO(z[1],cb),z[2])
        wb = b.WO(5,I,bf)
        tm = b.terminalO(5,I,bf,5)
        x5 = adv(self.a,5,bf,tm)
        wx = b.WO(5,I,x5)
        tm5 = b.terminalO(5,I,x5,5)
        rows = Rows(self.a)
        rows.prepare()
        basis(self, rows, self.jets)
        self.large = True
        self.euler(pu,pv,et)
        if self.a == 1:
            self.full_shape(ca,cb,wb)
        else:
            self.half_shape(I,y)
        self.finish(I,bf,wb,tm,x5,wx,tm5,rows)


if __name__ == '__main__':
    import sys
    only = int(sys.argv[1]) if len(sys.argv)>1 else 0
    assert only in (0,1,2)
    for a in ((only,) if only else (1,2)):
        c = Last(a)
        c.compute(*c.fourth(*c.small()))
