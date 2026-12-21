"""Generate compositional table proofs for the five families of scalar sources.

swarm/sw run X324 -u swarm/X324/emit_source.py
This is a small compiler of the literal operations in PressureSources.
Every normalization boundary is a proposition proved with decide +kernel.
The real-valued expression of each proof is determined by the Lean rules.
"""
from dataclasses import dataclass
import sys
import traceback

import adjoint as ad
from brief import lean_rows as r
from emit_arithmetic import CHART, terms, record, header, footer
from emit_values import pack, HERE
from emit_affine import source
from emit_lower import scalar_polys, sources
from factors import split_one

SCALARS=dict(I2='I₂',I4='I₄',I6='I₆',j2='j₂',j4='j₄',pp='pp',pp2='pp2',pp4='pp4')
CHARTVAL=dict(A='A',U='U',V='V',a2='p₂',b2='q₂',a4='p₄',b4='q₄')
CAP=5
P=r.P


def singleton(z):
    return r.scalar(z*r.ONE)


def literal(n,x):
    rows=[]
    for m in sorted(x.p):
        if m>CAP or not x.p[m]: continue
        vals=[]
        for i,k,e,key,z in split_one(n,m,x.p[m],metric=False):
            d,_=pack(z,CHART)
            vals.append(f'⟨{i},{k},{e},⟨{d}, {terms(d*z)}⟩⟩')
        rows+=[f'  | {m} => ['+',\n      '.join(vals)+']']
    return [f'def {n} : Tab']+rows+['  | _ => []','']


@dataclass
class Row:
    expr: object
    tab: str
    cert: str
    kind: str = 'Valid'


def icc(a,b):
    return f'show Finset.Icc ({a}:ℕ) {b} = '+'{'+','.join(map(str,range(a,b+1)))+'} by decide'


def code_int(n):
    return f'({n})' if n<0 else str(n)


class Program:
    def __init__(self,a):
        self.a=a
        self.ns=f'Speed{a}'
        self.prev=None
        self.num=0
        self.stash={}
        self.totalchecks=0
        self.p=r.Lean(a,c03=False)
        self.model={}
        self.open_file('Raw')

    def type(self):
        return f'Info d S {self.a} A ω U V p₂ q₂ p₄ q₄'

    def open_file(self,tag):
        self.file=f'FifthSrc{self.a}{tag}'
        imports=[self.prev] if self.prev else ['FifthAngles',f'FifthSeed{self.a}']
        self.out=header(self.ns,imports,'emit_source')+[
            'open Pressure Sparse QS.Fifth.SourceJet QS.Fifth.Affine','',
            'variable {d : PressureData} {S : Set ℝ} {A ω U V p₂ q₂ p₄ q₄ : ℝ}','']
        self.lemmas=[]

    def close(self):
        record(self.file,'\n'.join(self.out+footer(self.ns,*self.lemmas)))
        self.prev=self.file

    def begin(self,name):
        self.name=name
        self.code=[]
        self.loaded={}

    def fresh(self):
        self.num+=1
        return str(self.num)

    def bind(self,x,tab,proof,ty=None,kind='Valid'):
        n='s'+self.fresh()
        ann=f' : {kind} z.frame {tab} ({ty})' if ty else ''
        self.code+=[f'  have {n}{ann} := '+proof]
        return Row(x.through(CAP),tab,n,kind)

    def checked(self,x,condition,proof,kind='Valid',tab=None):
        n=self.fresh()
        if tab is None:
            tab='t'+n
            self.out+=literal(tab,x)
        name='ok'+n
        self.out+=[f'theorem {name} : {condition(tab)} = true := by decide +kernel','']
        self.totalchecks+=1
        return self.bind(x,tab,proof+' '+name,kind=kind)

    def finish(self,row,goal,proof=''):
        if not proof: proof='exact '+row.cert
        self.out += [f'theorem src_{self.name} (z : {self.type()}) :',
                     f'    Valid z.frame {row.tab} ({goal}) := by']+self.code+[
                     '  '+proof,'']
        self.stash[self.name]=Row(row.expr,row.tab,f'(src_{self.name} z)')
        self.lemmas.append('src_'+self.name)
        print('  ',self.name,'checks so far',self.totalchecks,'terms',sum(len(p) for p in row.expr.p.values()))
        return self.stash[self.name]

    def get(self,n):
        if n in self.stash: return self.stash[n]
        if n in self.loaded: return self.loaded[n]
        if n in [0,1,'u','v']:
            x,t,c={0:(P(),'noTerms','SourceJet.zero'),1:(singleton(1),'constOne','SourceJet.one'),
                   'u':(r.Pu_,'alongU','disk_u'),'v':(r.Pv_,'alongV','disk_v')}[n]
            return Row(x,t,f'({c} z.frame)')
        if n=='K': return Row(singleton(r.k**2),'(val0 2 0 1 1 0)','(SourceJet.K z.frame)','Axis')
        if n=='eta': return Row(singleton(-r.b),'(val0 0 1 1 (-1) 0)','(SourceJet.eta z.frame)','Axis')
        if n=='n':
            return Row(singleton(self.p.n),f'(val0 0 0 1 {self.a} (256^2))','(speed_const z.frame)')
        if n=='ni':
            return Row(singleton(self.p.ni),f'(val0 0 0 {self.a} 1 (256^3))','(speed_inv z.frame rfl)')
        if n=='ji':
            return Row(singleton(r.g['j2']*self.p.ni**2),
                       f'(val0 0 0 ({self.a}^2) 1 (256^3+256^3+256^10))','(shear_inv z.frame rfl)')
        if n=='c03':
            v=self.bind(P(),'noTerms','by\n    rw [z.small]\n    simpa [scalar, axial] using SourceJet.zero z.frame',
                        'scalar (d.profiles.b 0 3)')
        else:
            assert n in CHART
            i=CHART.index(n)
            if n in SCALARS:
                c='scalar d.profiles.'+SCALARS[n]
            elif n in CHARTVAL:
                c='fun _ => '+CHARTVAL[n]
            else:
                assert len(n)==3 and n[1:].isdigit()
                c=f'scalar (d.profiles.b {n[1]} {n[2]})'
            v=self.bind(singleton(r.g[n]),f'(coord {i})',f'variable_ok z.frame {i}',c,
                        'Axis' if n in CHARTVAL else 'Valid')
        self.loaded[n]=v
        return v

    def rat(self,c,d=1,axis=False):
        key='rat',c,d,axis
        if key in self.loaded: return self.loaded[key]
        x=singleton(r.Q(c,d))
        expr=f'({c}:ℝ)' if d==1 else f'({c}:ℝ)/{d}'
        tar=f'fun _ => {expr}' if axis else f'scalar ({expr})'
        proof=f'by\n    simpa [scalar] using number z.frame {code_int(c)} {d}'
        v=self.bind(x,f'(literal {code_int(c)} {d})',proof,tar,'Axis' if axis else 'Valid')
        self.loaded[key]=v
        return v

    def nat(self,c):
        return Row(singleton(c),f'(literal {c} 1)',f'(integer z.frame {c})')

    def op(self,code,u,v):
        assert u.kind==v.kind
        if code=='mul':
            x=u.expr*v.expr
            rhs=f'(times {u.tab} {v.tab})'
        elif code=='add':
            x=u.expr+v.expr
            rhs=f'(plus {u.tab} {v.tab} 1)'
        else:
            assert code=='sub'
            x=u.expr-v.expr
            rhs=f'(plus {u.tab} {v.tab} (-1))'
        return self.checked(x,lambda n:f'testEq {n} {rhs}',f'{u.kind}.{code} {u.cert} {v.cert}',u.kind)

    def add(self,*rows):
        x=rows[0]
        for y in rows[1:]: x=self.op('add',x,y)
        return x

    def sub(self,*rows):
        x=rows[0]
        for y in rows[1:]: x=self.op('sub',x,y)
        return x

    def mul(self,*rows):
        x=rows[0]
        for y in rows[1:]: x=self.op('mul',x,y)
        return x

    def neg(self,u):
        return self.checked(-u.expr,lambda n:f'testEq {n} (plus noTerms {u.tab} (-1))',f'Valid.neg {u.cert}')

    def rot(self,u):
        return self.checked(u.expr.R(),lambda n:f'spin {u.tab} {n}',f'Valid.rot {u.cert}')

    def eq(self,u,tar,proof):
        return self.bind(u.expr,u.tab,f'by\n    apply Valid.of_eq {u.cert}\n    '+proof,tar)

    def through(self,u,m):
        return Row(u.expr.through(m),f'(cut {u.tab} {m})',f'(Valid.through {u.cert} {m})')

    def degree(self,u,m):
        return Row(u.expr.part(m),f'(onlyDeg {u.tab} {m})',f'(Valid.degree {u.cert} {m})')

    def pick(self,u,i,j):
        return Row(singleton(u.expr.coeff(i,j)),f'(pick {u.tab} {i} {j})',
                   f'(Valid.pick {u.cert} {i} {j} (by decide))')

    def mean2(self,u):
        a,b = self.pick(u,2,0),self.pick(u,0,2)
        return self.mul(self.rat(1,2),self.add(a,b))

    def mean4(self,u):
        a,b,c = [self.pick(u,4-i,i) for i in [0,2,4]]
        return self.mul(self.rat(1,8),self.add(self.mul(self.nat(3),a),b,self.mul(self.nat(3),c)))

    def append_eq(self,u,tar,proof):
        return self.finish(u,tar,f'apply Valid.of_eq {u.cert}\n  '+proof)

    def build_strength(self):
        self.begin('q')
        u,v=self.get('u'),self.get('v')
        x=self.add(self.mul(u,u),self.mul(v,v))
        self.append_eq(x,'Pressure.q','unfold Pressure.q\n  ring')
        self.begin('strength')
        us,vs=[self.get(1),u],[self.get(1),v]
        for i in range(2,6):
            us.append(self.mul(us[-1],u))
            vs.append(self.mul(vs[-1],v))
        terms=[self.add(self.get(1),u)]
        for m in range(2,6):
            terms.append(self.add(*(self.mul(self.get(n),us[m-j],vs[j])
                                    for j,n in enumerate(r.strength_names[m]))))
        z=self.add(*terms)
        self.append_eq(z,'Pressure.strength d.profiles',
            'norm_num [strength, '+icc(2,5)+', Finset.sum_range_succ]\n  ring')
        self.begin('inv')
        delta=self.sub(self.get('strength'),self.get(1))
        xs=[self.get(1),delta]
        for m in range(2,6): xs.append(self.mul(xs[-1],delta))
        t=self.add(*(self.mul(self.rat((-1)**m*(m+1)),x) for m,x in enumerate(xs)))
        inv=self.through(t,5)
        self.finish(inv,'invStrengthSq d.profiles',
             f'apply Valid.through (r:=5)\n  apply Valid.of_eq {t.cert}\n'
             '  norm_num [Finset.sum_range_succ]\n  ring')
        self.close()

    def profiles(self):
        self.open_file('Profiles')
        self.begin('combined')
        g=self.get
        q=g('q')
        q2=self.mul(q,q)
        h2=self.sub(g(1),self.mul(self.rat(1,2),g('pp'),q))
        h2=self.eq(h2,'1 - scalar (d.profiles.pp / 2) * Pressure.q',
            'have e : scalar ((1:ℝ)/2) * scalar d.profiles.pp = scalar (d.profiles.pp / 2) := by\n'
            '      unfold scalar axial\n      rw [← map_mul]\n      congr 1\n'
            '      funext l\n      simp only [Pi.mul_apply]\n      ring\n    rw [e]')
        u=self.mul(g('inv'),h2)
        mu=self.mean2(u)
        mu=self.eq(mu,'mean₂ (invStrengthSq d.profiles * (1 - scalar (d.profiles.pp / 2) * Pressure.q))',
                  'unfold mean₂ axial\n    rw [map_add]')
        c=self.sub(self.mul(self.rat(2),g('j2'),g('I2')),g('pp2'))
        c=self.eq(c,'scalar (2 * d.profiles.j₂ * d.profiles.I₂ - d.profiles.pp2)',
            'unfold scalar axial\n    rw [← map_mul, ← map_mul, ← map_sub]\n    rfl')
        h4=self.add(h2,self.mul(self.rat(1,4),self.sub(c,self.mul(g('pp'),mu)),q2))
        self.finish(h4,'combined d.profiles',
               'unfold combined\n  apply Valid.tail\n  apply Valid.of_eq '+h4.cert+'\n  rw [sq]')
        self.begin('density')
        den=self.through(self.mul(g('inv'),g('combined')),5)
        assert den.expr.p==self.p.density.p
        self.finish(den,'density d.profiles')
        for name,c0,c1,c2 in [('speed','n','j2','j4'),('angular','I2','I4','I6'),
                              ('pressureSlope','pp','pp2','pp4')]:
            self.begin(name)
            z=self.add(g(c0),self.mul(g(c1),q),self.mul(g(c2),q,q))
            self.append_eq(z,'Pressure.'+name+' d.profiles','unfold Pressure.'+name+'\n  ring')
        self.begin('longitudinal')
        val=self.sub(g('combined'),self.mul(g('speed'),q,g('angular')))
        self.finish(self.through(val,6),'longitudinal d.profiles')
        self.close()

    def particular(self):
        self.open_file('Particular')
        self.begin('particular')
        g=self.get
        q,s=g('q'),g('density')
        mu=self.mean2(s)
        mu=self.eq(mu,'mean₂ (density d.profiles)','unfold mean₂ axial\n    rw [map_add]')
        h4=self.mean4(s)
        h4=self.eq(h4,'mean₄ (density d.profiles)','unfold mean₄\n    norm_num')
        f=self.mul(g('pressureSlope'),self.sub(s,g(1),self.mul(mu,q),self.mul(h4,q,q)))
        f=self.eq(f,'pressureSlope d.profiles * (density d.profiles - 1 - mean₂ (density d.profiles) * '
                  'Pressure.q - mean₄ (density d.profiles) * Pressure.q^2)','ring')
        w=[self.rot(self.degree(f,j)) for j in range(1,5)]
        def last(t,c,d):
            return self.mul(self.rat(1,d),self.add(self.mul(self.nat(c),t),self.rot(self.rot(t))))
        ainv=self.sub(self.neg(w[0]),self.mul(self.rat(1,4),w[1]),last(w[2],10,9),last(w[3],20,64))
        pref=self.sub(g('ni'),self.mul(g('ji'),q))
        out=self.through(self.mul(pref,ainv),4)
        self.finish(out,'particular d.profiles')
        self.close()

    def waves(self):
        self.open_file('Wave')
        self.begin('radial')
        a=self.a
        g=self.get
        self.code+=['  have hm := z.mid','  rw [ite_eq_'+('left rfl' if a==1 else 'right (by decide)')+'] at hm']
        ze=[(self.sub(g('K'),g('A')),g('eta'))]
        for j in range(a):
            p,q=ze[-1]
            ze.append((self.sub(self.mul(p,p),self.mul(q,q)),self.mul(self.rat(2,axis=True),p,q)))
        mode={}
        def rotate(j,m,n,c,s,h):
            x,t=ze[n]
            ww=[self.sub(self.mul(g(c),x),self.mul(g(s),t)),self.add(self.mul(g(s),x),self.mul(g(c),t))]
            for i,(w,lab) in enumerate(zip(ww,'ab')):
                target=f'axial (d.modes.{lab} {j} {m})'
                proof='by\n    apply Axis.rename '+w.cert+'\n    intro l hl\n    rw [('+h+' l hl).'+str(i+1)+']\n'
                proof+='    simp [powers, Quartic.reSq, Quartic.imSq, Quartic.ξ, pow_two]'
                mode[j,m,lab]=self.bind(w.expr,w.tab,proof,target)
        def absent(j,m,h):
            for i,lab in enumerate('ab'):
                proof=f'absent z.frame (f := d.modes.{lab} {j} {m}) (fun l hl => ({h} l hl).{i+1})'
                mode[j,m,lab]=self.bind(P(),'noTerms',proof)
        absent(1,1,'z.off11')
        absent(3,3,'z.off33')
        if a==1:
            rotate(2,2,0,'U','V','hm.1')
            absent(3,1,'hm.2')
        else:
            absent(2,2,'hm.1')
            rotate(3,1,0,'U','V','hm.2')
        rotate(4,2,a-1,'a2','b2','z.high2')
        rotate(4,4,a,'a4','b4','z.high4')
        harmonic=[(g(1),g(0))]
        for i in range(1,5):
            x,t=harmonic[-1]
            re=self.sub(self.mul(g('u'),x),self.mul(g('v'),t))
            im=self.add(self.mul(g('v'),x),self.mul(g('u'),t))
            harmonic.append((re,im))
        def trans(j,m):
            x,t=harmonic[m]
            w=self.add(self.mul(mode[j,m,'a'],x),self.mul(mode[j,m,'b'],t))
            return self.mul(g('q'),w) if j==m+2 else w
        z=self.add(*(trans(j,m) for j in range(1,5) for m in range(1,j+1) if m%2==j%2))
        value=self.add(g('particular'),z)
        assert not any((value.expr-self.p.radial).p.values())
        text='norm_num [radial, transported, harmonic, '+',\n    '.join(icc(1,j) for j in range(1,5))+']\n  ring'
        self.append_eq(value,'radial d',text)
        self.close()

    def targets(self):
        self.open_file('Finish')
        self.begin('tables')
        g=self.get
        sb=self.mul(g('density'),g('radial'))
        rows=[self.mul(g('q'),sb),self.mul(g('density'),g('longitudinal')),
              g('density'),self.rot(sb),self.mul(g('density'),g('angular'))]
        for m in range(2,6):
            expected=scalar_polys(self.p,m)
            for x,n in zip(rows,sources(m)):
                deg,w=expected[n]
                assert x.expr.p.get(deg,r.ZERO)==w,n
                # Use an independently checked equality at the final named list.
                # This also permits a different ordering of the same atoms.
                col=f'[⟨-1,[{source(n)}]⟩,⟨1,[{x.tab} {deg}]⟩]'
                self.out += [f'theorem srcCheck{n} : zeroHom SourceJet.den (-24) {deg}',
                             f'    {col} = true := by decide +kernel','']
        self.out += [f'theorem readSources (z : {self.type()}) :',
                     '    Sources d S ω (chart d A ω U V p₂ q₂ p₄ q₄) := by']+self.code+['  constructor']
        for m in range(2,6):
            for x,(n,(deg,expr)) in zip(rows,sources(m).items()):
                self.out += ['  · intro l hl',
                          f'    have e := z.frame.zero_hom hl (D:=SourceJet.den) (by decide) srcCheck{n}',
                          '    simp only [hom, Block.value, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,',
                          '      List.prod_cons, List.prod_nil, mul_one, add_zero, Int.cast_neg, Int.cast_one,',
                          '      map_neg, map_one, neg_one_mul, one_mul] at e',
                          f'    rw [← {x.cert} {deg} (by decide) l hl]',
                          '    exact (sub_eq_zero.mp (by rw [sub_eq_add_neg, add_comm]; exact e)).symm']
        self.lemmas.append('readSources')
        self.close()

    def run(self):
        print('Type',self.a)
        self.build_strength()
        self.profiles()
        self.particular()
        self.waves()
        self.targets()
        print('Arithmetic checks',self.totalchecks,'+ 20 endpoint identifications')


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    assert CHART[31:]==['a2','b2','a4','b4']
    for a in map(int,sys.argv[1] if len(sys.argv)>1 else '12'):
        Program(a).run()
    print('PASS. Source certificates generated against all physical input polynomials.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
