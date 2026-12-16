"""Undivided cubic and quartic pressure columns on the constant-k chart.
Run swarm/sw run X254 lean-pressure/gen/quartic_bound.py
"""
from quartic_fixed import inp, b, emit, row, mon
from quartic_circle import define
from quartic_pole import cost
from quartic_fixed import checked, triple
from quartic_conic import Curve
from math import gcd,lcm


class Bound(Curve):
    def __init__(self):
        self.dep = 'JetRows'

    def emit(self,name,out,extra=''):
        tag = 'Bound'+name
        body = ['-- Long unspecialized jet tables in the checks.\nset_option maxRecDepth 65536\n'] + out
        emit(tag,self.dep,'\n'.join(body),extra)
        self.dep = tag

    def third(self):
        I = inp(3)
        x = b.shapeO(3, I, 2)
        y = b.advTab(3,I,3,b.bfO(3,I,3,x))
        out = []
        triple(out,'bx3',y,'advT 3 (jetIns 3) 3 jbf')
        self.emit('Advance',out,'public import QS.Lib.QuarticRigidityPlain')
        pu,pv = b.PuO(3,I,y),b.PvO(3,I,y)
        print('cubic',b.size(pu), b.size(pv))
        self.table('Pu','bpu',pu,'PuO 3 (jetIns 3) bx3')
        self.table('Pv','bpv',pv,'PvO 3 (jetIns 3) bx3')
        out = ['''def bt4 : OTab :=
  mulO B (cstO 4 [(1, 0)]) (hcO 4 (addO (shiftUO bpu) (shiftVO bpv)))''']
        self.emit('Euler',out)
        tt = b.mulO(b.B,b.cstO(4,b.const(1)),b.hcO(4,b.addO(b.shiftUO(pu),b.shiftVO(pv))))
        return y,tt,b.termOf(3,pu,pv,3)

    def fourth(self,x,tt):
        I = inp(4)
        y = (x[0],x[1],b.subO(x[2],tt))
        a = b.mulR(b.B,I.k2i,b.hcO(4,b.longO(4,I,y)))
        z = (b.addO(x[0],a),x[1],y[2])
        jp = b.hcO(3,b.jacO(3,I,z))
        bb = b.mulR(b.B,I.k,b.intVO(24,jp))
        bf = (z[0],b.subO(z[1],bb),z[2])
        # Only Xl needs clipping. Xu and Xv must see the degree-four correction.
        out = ['def by4 : TTab := ⟨bx3.N, bx3.L, subO bx3.T bt4⟩']
        checked(out, 'ba4', a, 'mulO B (jetIns 4).k2i (hcO 4 (lonP 4 (jetIns 4) by4))', correction=True)
        out.append('def bz4 : TTab := ⟨addO bx3.N ba4, bx3.L, subO bx3.T bt4⟩')
        self.emit('Long', out, 'public import QS.Lib.QuarticRigidityJacobian')
        out = []
        checked(out, 'bb4', bb, """mulO B (jetIns 4).k (intVO (Nat.factorial 4)
      (hcO 3 (jacOf 3 (jetIns 4) bz4 (xlP 3 (jetIns 4) (clip 3 bz4)))))""", correction=True)
        out.append('def bbf4 : TTab := ⟨addO bx3.N ba4, subO bx3.L bb4, subO bx3.T bt4⟩')
        self.emit('Jac',out)
        # The two last uses of W require derivatives seven and eight.
        b.RS = b.RS + [(11,{mon(62):1}),(62,{mon(63):1})]
        self.emit('Short',['''theorem shape_short :
    shortO bbf4.N && shortO bbf4.L && shortO bbf4.T := by decide +kernel'''],
             'public import QS.Proofs.QuarticRigidityDeep')
        tm = b.terminalO(4,I,bf,4)
        x = b.advTOf(I,4,bf,tm)
        for pre,shape,Y,i in [('bw','bbf4',bf,2),('bwx','bx4',x,3)]:
            w = b.WO(4,I,Y)
            print(pre, *[b.size(k) for k in w])
            for l,k in enumerate('NLT' if i==2 else 'NL'):
                self.table(pre.upper()+k,pre+k,w[l],f'(wP 4 deepIns {shape}).{k}')
            self.emit(pre.upper(),[f'def {pre} : TTab := ⟨{pre}N,{pre}L,bwT⟩'],
                      'public import QS.Lib.QuarticRigidityTerminal')
            for j,u in enumerate('uv'):
                r = i+j
                entry = b.coeffO(r,4-r,(b.PuO if not j else b.PvO)(4,I,Y))
                name = f'b{u}{r}{4-r}'
                print(name,b.size(entry))
                self.table(name.upper(), name, entry,
                           f'coeffO {r} {4-r} (p{u}P 4 deepIns {pre} {shape})')
            if i==2:
                out = ['''def bfTab : OTab :=
  mulO B (cstO 12 deepIns.nk)
    (subO (mulO B (cstO 1 [(3, 0)]) bv31) (mulO B (cstO 1 [(2, 0)]) bu22))''']
                checked(out,'bfree',b.freeO(I,4,tm),'bfTab')
                out.append('def bx4 : TTab := addFree bbf4 4 bfree')
                self.emit('Free',out)
        return b.terminalO(4,I,x,4)

    def rows(self,tm3,tm4):
        def multiplier(tm,key,scale,m):
            den,tab = tm
            p = b.pred(b.pmul(tab[key],{m:scale}))
            return den//gcd(den,*p.values())
        m3 = mon(0,0,2,2)
        m4 = mon(2,2,2,2)
        L = lcm(multiplier(tm3,(2,0),24,m3),multiplier(tm4,(3,0),180,m4))
        print('factor',L)
        q3 = row(tm3,(2,0),L*24,m3)
        q4 = row(tm4,(3,0),L*180,m4)
        mix = b.padd(q4,b.pmul(q3,{mon(6,6,6,6):189}))
        top = {m:c for m,c in mix.items() if cost(m,0)>=10 and
            (cost(m,0)>10 or not b.variables({m:1}) & {5,7,8,9,10,11})}
        print('combined',len(q3),len(q4),len(mix),top)
        assert top == {mon(2)+10*mon(6):-414720*L}
        tail = {m:c for m,c in mix.items() if m not in top}
        self.emit('Q3',[define('bq3',q3),f'''theorem bq3_check :
    finalCheck 64 64 bq3 {24*L} (2 * 256 ^ 0 + 2 * 256 ^ 2) 2 0 (termOf 3 bpu bpv 3) = true := by
  decide +kernel'''])
        self.emit('Q4',['def bqTab : OTab := subO (mulO B (cstO 1 [(4, 0)]) bv40) bu31\n',
                   define('bq4',q4),f'''theorem bq4_check :
    finalCheck 64 64 bq4 {36*L} (4 * 256 ^ 2) 0 0 bqTab = true := by
  decide +kernel'''])
        p7 = {m-mon(62):c for m,c in tail.items() if b.digit(m,62)}
        p8 = {m-mon(63):c for m,c in tail.items() if b.digit(m,63)}
        tail = {m:c for m,c in tail.items() if not b.digit(m,62) and not b.digit(m,63)}
        assert L==1
        self.emit('Sum',[define('brest',tail),define('bp7',p7),define('bp8',p8),f'''theorem brest_weight :
    Pole.Place.small 0 10 brest = true := by decide +kernel

theorem bp7_weight : Pole.Place.limited 0 3 bp7 = true := by decide +kernel
theorem bp8_weight : Pole.Place.limited 0 2 bp8 = true := by decide +kernel
theorem brest_short : shortP brest && shortP bp7 && shortP bp8 && shortP bq3 := by decide +kernel

theorem bsum_check : checkSum [
    ([(1, 0)], [({-414720*L},Pole.topCode)]), ([(1, 0)], brest),
    (atom 62, bp7), (atom 63, bp8),
    ([(-189, 4 * 256 ^ 6)], bq3),
    ([(-1, 0)], bq4)] = true := by decide +kernel'''],
            'public import QS.Lib.QuarticRigidityWeight\npublic import QS.Proofs.QuarticRigidityArc')


if __name__ == '__main__':
    cur = Bound()
    x,tt,t3 = cur.third()
    cur.rows(t3,cur.fourth(x,tt))
