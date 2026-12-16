"""P6 columns at both speeds. The handwritten applications live in Proofs.
Run swarm/sw run X254 lean-pressure/gen/quartic_last.py from the repository root.
Both the old endpoint command and the old candidate command now emit only
the selected production data. Neither can replace an application.
"""
from quartic_conic import Curve, conic, mon, var, cO, b, adv
from quartic_fixed import tab, checked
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

    def full(self,rows,x):
        I = fifth(1)
        bf = b.bfO(5,I,5,x)
        x5 = adv(1,5,bf,b.terminalO(5,I,bf,5))
        out = []
        self.degree(out,b.terminalO(5,I,x5,5),5)
        for name in ('C52','C53','C54','Q5'):
            L,jet = self.jets[name]
            out.append(define('quot'+name,certificate(rows.polys[name],jet,L)))
            out.append(f'''theorem transfer{name} : transfer RawFull.p{name} jet{name} quot{name} {L} = true := by
  decide +kernel''')
        self.dep = 'Recurrence'
        self.emit('Fifth',out,'public import QS.Data.QuarticRigidityFullRaw')

    def half_shape(self, I, y):
        # X225 checks the original ordered right folds. Preserve the order
        # of the three inputs, without generating the earlier intermediate tables.
        out = []
        orders = ([40,31,22,13,4,30,21,20,12,11,10,3,2],
                  [40,1,2,3,10,11,12,20,21,30,4,13,22,31],
                  [50,41,32,23,14,5,2,3,11,12,20,21,30,40,4,13,22,31])
        for k,t,order in zip('NLT',y,orders):
            name = 'y5'+k
            if k == 'T':
                # The common scale of the direct terminal is twice the old
                # Euler scale. Restore it for the exact ordered checkpoints.
                assert t[0] == 92160 and all(c % 2 == 0 for p in t[1].values() for c in p.values())
                t = (46080, {key: {m:c//2 for m,c in p.items()} for key,p in t[1].items()})
            tab(out,name,t)
            # b.emit_tab emits keys in lexicographic order. Only the list
            # of entries needs reordering. Each coefficient keeps its encoding.
            table = out[-2]
            header, entries = table.split(':=\n  [')
            bykey = dict(zip(sorted(t[1]),entries.rstrip().removesuffix(']').split(',\n    '),strict=True))
            assert set(bykey)=={divmod(code,10) for code in order}
            out[-2] = header+':=\n  ['+',\n    '.join(bykey[divmod(code,10)] for code in order)+']\n'
        out.append('''def y5 : TTab := ⟨y5N,y5L,y5T⟩

-- Compute the entire shape through the fifth Euler correction in one check.
set_option maxHeartbeats 240000000 in
set_option maxRecDepth 1000000 in
theorem y5_check : eqvT (start5 (four 2)) y5 = true := by
  decide +kernel''')
        for pre, op, tables in [('ar','xlP',b.XlO(5,I,y)),
                                       ('wi','wP',b.WO(5,I,y))]:
            for k, t in zip('NLT', tables):
                checked(out, pre+k, t, f'({op} 5 (fifth 2) y5).{k}')
        self.emit('Y5', out + ['def ar : TTab := ⟨arN,arL,arT⟩',
                         'def wi : TTab := ⟨wiN,wiL,wiT⟩',
                         'def long5rOp : OTab := hcO 5 (lonOf 5 (fifth 2) wi ar)'],
                  'public import QS.Proofs.QuarticRigidityDisplacement')
        self.dep = 'HalfDirect'

    def half(self,rows,x,pu,pv):
        I = fifth(2)
        et = addO(b.shiftUO(pu),b.shiftVO(pv))
        tt = mulO(b.B,cstO(5,const(1)),hcO(5,et))
        y = (x[0],x[1],subO(x[2],tt))
        self.half_shape(I,y)
        bf = b.bfO(5,I,5,x)
        wb = b.WO(5,I,bf)
        for i,u,F in [(2,'u',b.PuOf),(3,'v',b.PvOf)]:
            name = f'p{u}{i}{5-i}'
            value = coeffO(i,5-i,F(5,I,wb,bf))
            endpoint = []
            tab(endpoint,name,value)
            endpoint.append(f"""theorem {name}_check : eqvO
    (coeffO {i} {5-i} (p{u}P 5 (fifth 2) (wP 5 (fifth 2) rawBf5) rawBf5)) {name} = true :=
  Eq.trans (Split.out{u.upper()}_compare {name}) (by decide +kernel)""")
            self.emit(name.upper(),endpoint,f'public import QS.Data.QuarticRigidityHalfSplitOUT{u.upper()}')
        out = []
        Lcheck = self.jet(out,b.terminalO(5,I,bf,5),5,2)
        L,jet = self.jets['C52']
        assert L == 48 and Lcheck == 'finalCheck 64 64 jetC52 103680 0 2 2'
        out.append('''theorem jetC52_check :
    finalCheck 64 64 jetC52 17280 0 0 0 (curl 2 2 pu23 pv32) = true := by
  decide +kernel''')
        out.append(define('quotC52',certificate(rows.polys['C52'],jet,L)))
        out.append("""theorem transferGuard :
    (RawHalf.pC52.all (fun t => valid t.2 (code t.2)) &&
      noCarry (orAll [(1, 20)]) (orAll jetC52) &&
      noCarry (orAll face) (orAll quotC52)) = true := by
  decide +kernel

theorem transferRemainder :
    isNil (redP (addP (mulP face quotC52)
      (addP (shiftP 48 0 (recode RawHalf.pC52)) (negP (mulP [(1,20)] jetC52))))) = true := by
  decide +kernel""")
        self.emit('C52',out)

    def compute(self):
        x,pu,pv = self.lower()
        rows = Rows(self.a)
        rows.prepare()
        basis(self, rows, self.jets)
        self.large = True
        if self.a==1:
            self.full(rows,x)
        else:
            self.half(rows,x,pu,pv)


if __name__ == '__main__':
    import sys
    only = int(sys.argv[1]) if len(sys.argv)>1 else 0
    assert only in (0,1,2)
    for a in ((only,) if only else (1,2)):
        Last(a).compute()
