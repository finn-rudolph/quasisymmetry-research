"""Particular P6 input and verified checkpoint producers.
Run swarm/sw run X209 lean-pressure/gen/quartic_last.py 0 --endpoints
to reproduce the checked-in modules. Omit --endpoints to emit also
the candidate split reductions for the two half-speed entries.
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
    endpoints = False

    def emit(self,name,out,extra=''):
        # HalfDirect takes over at the first longitudinal checkpoint.
        if self.endpoints and self.dep == 'HalfLong5Part0':
            return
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

    def before(self,e,ca,minors,jac,cb):
        a = self.a
        self.emit('Y5',['def ar : TTab := ⟨arN,arL,arT⟩','def wi : TTab := ⟨wiN,wiL,wiT⟩'],
                  'public import QS.Proofs.QuarticRigidityDisplacement')
        self.parts('Long5','long5r',e,f'hcO 5 (lonOf 5 (fifth {a}) wi ar)',[1,2,3,4,5])
        self.parts('Normal','a5',ca,f'mulO B (fifth {a}).k2i long5r',[3] if a==1 else [2,4])
        self.emit('Z5',['def z5 : TTab := ⟨addO y5.N a5,y5.L,y5.T⟩'])
        for k,t in zip('NLT',minors):
            self.parts('Minor'+k,'mi'+k,t,f'(mTab z5).{k}',[2,3,4] if k=='T' else [2,4])
        self.emit('Minors',['def mi : TTab := ⟨miN,miL,miT⟩'])
        self.parts('Jac5','jac5r',jac,f'hcO 4 (subO (dotP 4 mi (clip 4 ar)) (fifth {a}).density)',[1,2,3,4])
        self.parts('Binormal','b5',cb,f'mulO B (fifth {a}).k (intVO (Nat.factorial 5) jac5r)',[3] if a==1 else [2,4])
        out = [f'''def bf5 : TTab := ⟨z5.N,subO z5.L b5,z5.T⟩

theorem before_rep {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑({a} : ℕ)) A ω l₀) :
    RepT (vars d A ω) J B (before5 d) bf5 := by
  have hi := fifth_ok h
  have hg := hi.env.guards
  have hy : RepT (vars d A ω) J B (Y d) y5 :=
    Ellipse.rep_Y (stage4 h).shape (t5_rep h)
  have hl : RepT (vars d A ω) J 5 (Pressure.Xl d (Y d)) ar :=
    repT_eqv hg (rep_xlP hi (hy.mono (by decide)))
      (triple_check arN_check arL_check arT_check)
  have hw : RepT (vars d A ω) J 5 (Pressure.W d (Y d)) wi :=
    repT_eqv hg (rep_wP hi (hy.mono (by decide)))
      (triple_check wiN_check wiL_check wiT_check)
  have hz : RepT (vars d A ω) J B (Z d) z5 :=
    Ellipse.rep_Z hy (rep_normal h hl hw long5r_check a5_check)
  exact rep_before5 hi hz hl (m := mi) (triple_check miN_check miL_check miT_check)
    jac5r_check b5_check''']
        self.emit('Before5',out)

    def W_before(self,wb):
        for k,t in zip('NLT',wb):
            cuts = [1,2,3,4,5] if k!='T' else [2,4]
            self.parts('BeforeW'+k,'bw'+k,t,f'(wP 5 (fifth {self.a}) bf5).{k}',cuts)
        self.emit('BeforeW',[f'''def bw : TTab := ⟨bwN,bwL,bwT⟩

theorem before {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑({self.a} : ℕ)) A ω l₀) :
    Before d J A ω bf5 bw := by
  have hi := fifth_ok h
  have hb := before_rep h
  exact ⟨hb, repT_eqv hi.env.guards (rep_wP hi (hb.mono (by decide)))
    (triple_check bwN_check bwL_check bwT_check)⟩'''])

    def half_entries(self,I,X,W):
        """Read the two pressure entries from the symbolic HalfDirect shape."""
        self.dep = 'HalfDirect'
        for u,i,j,F in [('u',2,3,b.PuOf), ('v',3,2,b.PvOf)]:
            name = f'p{u}{i}{j}'
            out = []
            tab(out,name,coeffO(i,j,F(5,I,W,X)))
            out.append(f'''theorem {name}_check : eqvO
    (coeffO {i} {j} (p{u}P 5 (fifth 2) (wP 5 (fifth 2) rawBf5) rawBf5)) {name} = true := sorry

theorem {name}_rep {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑(2 : ℕ)) A ω l₀) :
    Rep (vars d A ω) J B (Pressure.axial (Pressure.coeff (Pressure.P{u} d (before5 d)) {i} {j})) {name} := by
  have hi := fifth_ok h
  have hx := raw_before_rep h
  have hw := rep_wP hi (hx.mono (by decide))
  have hp := rep_p{u}P hi hw (hx.mono (by decide))
  exact rep_eqv hi.env.guards (rep_coeff hp (i := {i}) (j := {j}) (by decide)) {name}_check''')
            self.emit(name.upper(),out,'public import QS.Proofs.QuarticRigidityLast')
        return ['pu23','pv32']

    def entry(self,I,X,W,j):
        # Terminal column j uses [u^(4-j) v^(j+1)]Pu and [u^(5-j) v^j]Pv.
        if self.a == 2 and self.endpoints:
            assert j == 2
            return self.half_entries(I,X,W)
        names = []
        shape,wind,real,proof = ('x5','wx','Pressure.shape d 5','ready5') if not j else ('bf5','bw','before5 d','before')
        for k,u in enumerate('uv'):
            i = 4-j+k
            name = f'p{u}{i}{5-i}'
            names.append(name)
            dx = (b.XuO if k==0 else b.XvO)(X)
            for l,part in enumerate('NLT'):
                out = []
                if not j and k==0 and l==1:
                    # Resolve the differentiated free term before multiplying
                    # by Xu.L or Xv.L. The normal coefficient uses the old W.
                    self.parts('FreeWind','freeL',W[1],'(wP 5 (fifth 1) x5).L',[1,2,3,4,5])
                    self.emit('Ready5',['''def wdone : TTab := ⟨wx.N,freeL,wx.T⟩

theorem done5 {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}
    (h : ConicInput d J (↑(1 : ℕ)) A ω l₀) :
    Ready d J A ω 5 x5 wdone := by
  have hi := fifth_ok h
  have hr := ready5 h
  exact ⟨hr.shape, hr.W.1, rep_eqv hi.env.guards (rep_wP hi
    (hr.shape.mono (by decide))).2.1 freeL_check, hr.W.2.2⟩'''])
                    wind,proof = 'wdone','done5'
                entry = coeffO(i,5-i,b.mulR(5,W[l],dx[l]))
                checked(out,name+part,entry,f'(productAt {i} {5-i} {wind} (X{u}O {shape})).{part}')
                self.emit(name.upper()+part,out,'public import QS.Proofs.QuarticRigidityLast' if not l else '')
            out = [f'def {name}prod : TTab := ⟨{name}N,{name}L,{name}T⟩']
            pol = (b.PuOf if k==0 else b.PvOf)(5,I,W,X)
            checked(out,name,coeffO(i,5-i,pol),f'{u}At {i} {5-i} (fifth {self.a}) {name}prod')
            out.append(f'''theorem {name}_rep {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (h : ConicInput d J (↑({self.a} : ℕ)) A ω l₀) :
    Rep (vars d A ω) J B (Pressure.axial (Pressure.coeff (Pressure.P{u} d ({real})) {i} {5-i})) {name} := by
  have hi := fifth_ok h
  have hp := {proof} h
  exact rep_eqv hi.env.guards (rep_at_{u} (i := {i}) (j := {5-i}) (c := {name}prod) hi hp.W
    (hp.shape.mono (by decide)) (by decide) (triple_check {name}N_check {name}L_check {name}T_check))
    {name}_check''')
            self.emit(name.upper(),out)
        return names

    def free5(self,tm):
        out = []
        checked(out,'f5',free(1,5,tm),'mulO B (cstO 20 [(1,256^1+256^3)]) (curl 3 1 pu32 pv41)')
        out.append('''def x5 : TTab := addFree bf5 5 f5
def wx : TTab := WaddLO 5 (fifth 1) bw (g5 f5)

theorem scale_before : scaleOk bf5.L = true := by decide +kernel
theorem scale_g5 : scaleOk (g5 f5) = true := by decide +kernel

theorem ready5 {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}
    (h : ConicInput d J (↑(1 : ℕ)) A ω l₀) :
    Ready d J A ω 5 x5 wx :=
  add5 h (before h) (pu32_rep h) (pv41_rep h) f5_check scale_before scale_g5''')
        self.emit('Free5',out)

    def finish(self,I,bf,wb,tm,x5,wx,tm5,rows):
        if self.a==1:
            self.entry(I,bf,wb,1)
            self.free5(tm)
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
            print(name,L,len(q))
            out = [define('quot'+name,q),
                   f'''theorem transfer{name} : transfer Raw{self.ns}.p{name} jet{name} quot{name} {L} = true := by
  decide +kernel''']
            if self.a == 2:
                # The final comparison has its own hand-written module.
                assert name == 'C52' and L == 48
                self.emit('QuotC52',[out[0],'''theorem transferGuard :
    (RawHalf.pC52.all (fun t => valid t.2 (code t.2)) &&
      noCarry (orAll [(1, 20)]) (orAll jetC52) &&
      noCarry (orAll face) (orAll quotC52)) = true := by
  decide +kernel'''])
                self.dep = 'HalfBasisC52'
            else:
                self.emit('Basis'+name,out)
        calls = [f'c5 h (i := {4-j}) (j := {j}) (L := {self.jets["C5"+str(j)][0]//6}) (by decide) (by decide) (by decide)\n      (pu{4-j}{1+j}_rep h) (pv{5-j}{j}_rep h) jetC5{j}_check transferC5{j}' for j in keys if j]
        if self.a==1:
            calls.append('qlarge h (m := 5) (by decide)\n      (rep_row5 (i := 4) (j := 0) (by decide) (pu41_rep h) (pv50_rep h)) jetQ5_check transferQ5')
        out = [f'''theorem last {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
    (hc : ConicInput d J {self.a} A ω l₀) : Raw{self.ns}.Last d J A ω := by
  have h : ConicInput d J (↑({self.a} : ℕ)) A ω l₀ := by simpa using hc
  exact ⟨'''+',\n    '.join(calls)+'⟩']
        self.emit('Last',out)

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
        self.before(e,ca,minors,jac,cb)
        self.W_before(wb)
        rows = Rows(self.a)
        rows.prepare()
        self.finish(I,bf,wb,tm,x5,wx,tm5,rows)


if __name__ == '__main__':
    import sys
    only = int(sys.argv[1]) if len(sys.argv)>1 else 0
    for a in ((only,) if only else (1,2)):
        c = Last(a)
        c.endpoints = '--endpoints' in sys.argv[2:]
        c.compute(*c.fourth(*c.small()))
