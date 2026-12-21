"""Stage-by-stage proof of the displacement using only homogeneous products.

swarm/sw run X324 -u swarm/X324/emit_lower.py
At m = 2,3,4 the checked equations are E(X)+mT, G(Y)-2kN,
J(Z)+k^-1 dv L, and the degree m-1 column 1 of curl(trial).
Only data already checked on the open arc enter a derivative. There is
no hypothesis about an intermediate shape or any other terminal column.
"""
from collections import defaultdict
from itertools import product
import re
import sys
import traceback

import adjoint as ad
from brief import lean_rows as r
from emit_arithmetic import CHART, header, footer, terms, record
from emit_values import pack, HERE
from emit_physical import ident
from emit_affine import source, COMP
from factors import frame, split_one, factors
from raw_contract import data

# Large enough to be divisible by all atomic denominator products (checked).
D = 2**30*3**16*5**5
SHIFT = -24


def head(a,imports):
    return header(f'Speed{a}',imports,'emit_lower')+[
        'open Sparse QS.Fifth.Affine Pressure RankDisk DiskRows Quartic Step','']


def atom_literal(name,m,z):
    row = []
    for i,k,e,key,x in split_one(name,m,z,metric=False):
        d,_ = pack(x,CHART)
        assert e<=1 and d>0
        row.append(f'⟨{i},{k},{e},⟨{d}, {terms(d*x)}⟩⟩')
    return [f'def {source(name)} : List Atom :=','  ['+',\n   '.join(row)+']','']


def sources(m):
    return {f'qSB{m-2}':(m,'Pressure.q * (density d.profiles * radial d)'),
            f'SG{m}':(m,'density d.profiles * longitudinal d.profiles'),
            f'S{m-1}':(m-1,'density d.profiles'),
            f'RSB{m-1}':(m-1,'R (density d.profiles * radial d)'),
            f'SJ{m-1}':(m-1,'density d.profiles * angular d.profiles')}


def scalar_polys(p,m):
    sb = p.density*p.radial
    polys = (r.q*sb,p.density*p.longitudinal,p.density,sb.R(),p.density*p.angular)
    return {n:(deg,f.p.get(deg,r.ZERO)) for (n,(deg,_)),f in zip(sources(m).items(),polys)}


def vname(j,c,t='V'):
    return f'{t}{j}.{c}'


def vel_names(j):
    for t in 'VFW':
        for c in COMP:
            name = vname(j,c,t)
            yield name
            if j and t in 'VW':
                yield 'du.'+name
                yield 'dv.'+name


def fields(m):
    return ['V0.'+c for c in COMP]+[n for j in range(1,m+1) for n in vel_names(j)]


def expr(n,X='X'):
    u = re.fullmatch(r'(?:(du|dv)\.)?([VWF])(\d)\.([NLt])',n)
    assert u
    t,j,c = u[2],int(u[3]),u[4].upper()
    v = dict(V=X,F=f'(Xl d {X})',W=f'(W d {X})')[t]+'.'+c
    return (j-1,u[1]+' '+v) if u[1] else (j,v)


def cell(n,X='X'):
    m,z = expr(n,X)
    ns = '[]' if n.startswith('V0') else source(n)
    return f'Cell d S ω y {ns} {m} ({z})'


def move(n):
    m,u = expr(n)
    t = n.split('.')[-2][0]
    h = dict(V='h',W='(vel_close d h)',F='(frame_close d h)')[t]
    if n.startswith('d'): h=f'({n[:2]}_close {h})'
    return f'stay j.{ident(n)} (by decide) {h}.{n[-1].upper()}'


def jet(a,m):
    out = [f'structure Jet{m} (d : PressureData) (S : Set ℝ) (ω : ℝ) (y : ℕ → ℝ) (X : Triple) : Prop where']
    out.extend(f'  {ident(n)} : {cell(n)}' for n in fields(m))
    out += ['',f'theorem Jet{m}.stayAt {{X Y : Triple}} (j : Jet{m} d S ω y X)',
            f'    (h : Close {m+1} X Y) : Jet{m} d S ω y Y where']
    for n in fields(m): out.append(f'  {ident(n)} := {move(n)}')
    out += ['',f'theorem finish{m} {{X : Triple}} (ctx : Frame d S {a} A ω y)']
    if m>1: out += [f'    (j : Jet{m-1} d S ω y X)']
    else: out+=['    (h : Close 1 origin X)']
    for c in COMP: out+=[f'    (hV{m}_{c} : {cell(vname(m,c))})']
    out += [f'    : Jet{m} d S ω y X := by']
    if m==1:
        for c in COMP:
            out += [f'  have hV0_{c} : {cell(vname(0,c))} := by',
                    f'    intro l hl',
                    f'    rw [data_zero, part_central l h.{c.upper()}]',
                    '    simp [origin, part_zero, cf_zero]']
    def fetch(n):
        if n.startswith(f'V{m}.') or m==1: return 'h'+ident(n)
        return 'j.'+ident(n)
    N,L,T = [fetch(vname(m,c)) for c in COMP]
    out += [f'  have hF{m}_N := ctx.of_N (X:=X) {N} {L} {T} bit{m}N check_F{m}_N',
            f'  have hF{m}_L := ctx.of_L (X:=X) {N} {L} bit{m}L check_F{m}_L',
            f'  have hF{m}_t := ctx.of_T (X:=X) (by decide) {N} {T} bit{m}t check_F{m}_t']
    for c in COMP:
        vs = ' '.join(fetch(vname(max(0,m-i),c)) for i in [0,2,4])
        out += [f'  have hW{m}_{c} : {cell(vname(m,c,"W"))} :=',
                f'    ctx.of_W (m:={m}) hF{m}_{c} {vs} check_W{m}_{c}']
    out += ['  exact {']
    for n in fields(m):
        k=ident(n)
        if m>1 and n in fields(m-1): val='j.'+k
        elif n.startswith('d'):
            val=f'ctx.of_{n[1]} (m:={m-1}) h{ident(n[3:])} check_{k}'
        else: val='h'+k
        out.append(f'    {k} := {val}')
    out+=['  }','']
    if m==1:
        out+=['theorem begin1 (ctx : Frame d S '+str(a)+' A ω y) : Jet1 d S ω y (shape d 1) := by',
              '  obtain ⟨hn,hl,ht⟩ := initial ctx',
              '  exact finish1 ctx (leading_center d) hn hl ht','']
    return out


VARS = 'variable {d : PressureData} {S : Set ℝ} {A ω : ℝ} {y : ℕ → ℝ}'


def basis(a,p,X):
    bank = {}
    for _,_,fs in factors(p,X,metric=False,pruned=False):
        for n,m,z in fs:
            if n in bank: assert bank[n]==(m,z)
            else: bank[n]=(m,z)
    def add(n,m,z):
        assert n not in bank
        bank[n]=(m,z)
        out.extend(atom_literal(n,m,z))
    out=head(a,['FifthStart']+[f'FifthMove{a}{c}' for c in 'WUV'])
    for m in range(2,6):
        for n,(deg,z) in scalar_polys(p,m).items():
            if m==5: assert bank[n]==(deg,z)
            else: add(n,deg,z)
    for m in range(2,5):
        nt=bank[f'V{m}.N'][1]
        for t in 'FW':
            n=f'{t}{m}.t'
            add('short'+ident(n),m,r.normal(bank[n][1]+r.k*nt))
        out += [f'theorem shortF{m} : agrees 144 input_shortF{m}_t (termsT [] input_V{m}_t) = true := by',
                '  decide +kernel','',
                f'theorem shortW{m} : agrees 144 input_shortW{m}_t',
                f'    (termsW {a} {m} input_shortF{m}_t input_V{m}_t '+
                (f'input_V{m-2}_t' if m>2 else '[]')+' []) = true := by decide +kernel','']
    for c in COMP:
        n='W1.'+c
        for op in 'uv':
            key='d'+op+'.'+n
            add(key,0,bank[n][1].derivative(r.IX[op]))
            q=' 1' if op=='u' else ''
            out += [f'theorem check_{ident(key)} : agrees 144 {source(key)}',
                    f'    ({op}Terms {source(n)}{q}) = true := by decide +kernel','']
    out+=['structure Sources (d : PressureData) (S : Set ℝ) (ω : ℝ) (y : ℕ → ℝ) : Prop where']
    for m in range(2,6):
        for n,(j,P) in sources(m).items():
            out += [f'  {n} : Cell d S ω y {source(n)} {j} ({P})']
    out+=['',VARS,'']
    out+=jet(a,1)
    record(f'FifthSeed{a}','\n'.join(out+footer(f'Speed{a}','begin1')))
    return bank


def recipes(m):
    groups=defaultdict(list)
    def add(h,c,*args): groups[h].append((c,list(args)))
    add('E',-1,f'qSB{m-2}')
    add('E',m,f'V{m}.t')
    add('G',-1,f'SG{m}')
    add('G',1,f'shortW{m}_t')
    add('G',1,f'shortF{m}_t')
    add('G',-2,'kp',f'V{m}.N')
    add('J',-1,f'S{m-1}')
    add('J',1,'kn',f'dv.V{m}.L')
    add('C',1,f'RSB{m-1}')
    add('C',-(m+1),f'SJ{m-1}')
    for i in range(1,m):
        for c in COMP:
            add('E',m-i,f'W{i}.{c}',f'V{m-i}.{c}')
            add('G',1,f'W{i}.{c}',f'F{m-i}.{c}')
    for i in range(1,m+1):
        for j in range(1,m+2-i):
            k=m+1-i-j
            for z,c in enumerate(COMP):
                if k==0 and c!='t': continue
                for sign,ix in [(1,1),(-1,2)]:
                    a,b = COMP[(z+ix)%3], COMP[(z-ix)%3]
                    if (i==m and a=='L') or (j==m and b=='L'): continue
                    add('J',sign,f'du.V{i}.{a}',f'dv.V{j}.{b}',*([f'F{k}.{c}'] if k else []))
        for c in COMP:
            add('C',1,f'du.W{i}.{c}',f'dv.V{m+1-i}.{c}')
            add('C',-1,f'dv.W{i}.{c}',f'du.V{m+1-i}.{c}')
    return groups


def literal(n):
    return n if n in ('kp','kn') else source(n)


def recipe(a,bank,m,h,rows):
    z=r.ZERO
    count,work=0,0
    for c,names in rows:
        t = r.ONE*c
        slots=[]
        deg=0
        for n in names:
            d,x={'kp':(0,r.k),'kn':(0,r.ki)}[n] if n in ('kp','kn') else bank[n]
            deg+=d
            t*=x
            slots.append(split_one(n,d,x,metric=False))
        assert deg==m-int(h in 'JC')
        z+=t
        for args in product(*slots):
            if h=='C' and sum(arg[0] for arg in args)!=1: continue
            cost=1
            for arg in args: cost*=len(arg[-1])
            count+=1
            work+=cost
    z=r.normal(z)
    if h=='C': z=r.P.of(z).coeff(m-2,1)
    assert not z,(h,m,str(z)[:180])
    print(' ',h,m,len(rows),'blocks',count,'raw summands',work,'profile products')
    terms0=[f'⟨{c},['+', '.join(map(literal,ns))+']⟩' for c,ns in rows]
    check = f'zeroColumn {D} ({SHIFT}) raw{h}{m} 1' if h=='C' else (
        f'zeroHom {D} ({SHIFT}) {m-int(h=="J")} raw{h}{m}')
    return [f'def raw{h}{m} : List Block :=','  ['+',\n   '.join(terms0)+']','',
            f'theorem checked{h}{m} : {check} = true := by decide +kernel','']


def match_proof(a,m,h,rows):
    actual = dict(E=f'old d {m}',G=f'withT d {m}',J=f'withN d {m}',
                  C=f'test d {m} ω y input_V{m}_L')[h]
    prev = m-1 if h!='C' else m
    ns = f'raw{h}{m}'
    val = 'factor y (d.k l) (-η d ω l)'
    reqs = {
        'E':f'part l {m} (Pressure.euler d ({actual})) + Polynomial.C (({m}:ℕ):ℝ) * {val} input_V{m}_t',
        'G':f'part l {m} (longResidual d ({actual})) - Polynomial.C (2 * d.k l) * {val} input_V{m}_N',
        'J':f'part l {m-1} (jacResidual d ({actual})) + Polynomial.C ((d.k l)⁻¹) * {val} input_dv_V{m}_L',
        'C':f'part l {m-1} (du (Pv d ({actual})) - dv (Pu d ({actual})))',
    }
    out=[f'theorem identify{h}{m} (j : Jet{prev} d S ω y ({actual}))',
         '    (src : Sources d S ω y)']
    if h=='G':
        for t,lbl in [('F','Xl'),('W','W')]:
            out += [f'    (h{t} : Cell d S ω y input_short{t}{m}_t {m} ({lbl} d ({actual})).T)']
    if h=='J':
        for op in ('du','dv'):
            n=f'{op}.V{m}.N'
            out += [f'    (h{op}_N : {cell(n,"("+actual+")")})']
    out += [f'    (l : ℝ) (hl : l ∈ S) : hom y (d.k l) (-η d ω l) {ns} =',
            f'    {reqs[h]} := by']
    repl=['hom',ns,'Block.value','List.map_cons','List.map_nil','List.sum_cons',
          'List.sum_nil','List.prod_cons','List.prod_nil','mul_one','add_zero']
    target={'E':f'V{m}.t','G':f'V{m}.N','J':f'dv.V{m}.L','C':'-'}[h]
    for n in dict.fromkeys(n for c,xs in rows for n in xs):
        if n==target: continue
        if n in sources(m): expr0=f'src.{n} l hl'
        elif n in ('kn','kp'): expr0=n+'_ok'
        elif n.startswith('short'): expr0='h'+n[5]+' l hl'
        elif n in fields(prev): expr0=f'j.{ident(n)} l hl'
        else:
            assert h=='J'
            expr0=f'h{n[:2]}_{n[-1]} l hl'
        repl.append(expr0)
    out+=['  simp only ['+',\n    '.join(', '.join(repl[i:i+4]) for i in range(0,len(repl),4))+']']
    simps = ['part_add','part_sub','part_mul','Finset.sum_range_succ','Finset.sum_range_zero',
             'Nat.reduceAdd','Nat.reduceSub']
    if h=='E':
        out+=[f'  obtain ⟨zN,zL,zT,hN,hL,hT⟩ := vanish d (m:={m}) (by decide) l',
              '  rw [euler_products]']
        simps+=['part_euler','zN','zL','zT','hN','hL','hT']
    if h=='G':
        out+=[f'  obtain ⟨⟨zN,zL,zT⟩,⟨zN\',zL\',zT\'⟩⟩ := atT d (m:={m}) (by decide) l',
              '  simp only [longResidual, Pressure.dot]']
        simps+=['zN','zL','zT',"zN'","zL'","zT'"]
    if h=='J':
        out+=[f'  obtain ⟨zN,zL,zT,hU,hV⟩ := atN d (m:={m}) (by decide) l',
              '  simp only [jacResidual, det, Xu, Xv, sub_mul]']
        simps+=['zN','zL','zT','hU','hV']
    if h=='C':
        out+=['  rw [curl_products]', '  unfold skew']
        simps+=['part_euler']
    out+=['  simp only ['+', '.join(simps)+']',
          '  norm_num [map_ofNat, map_mul]' if h=='G' else '  norm_num [map_ofNat]',
          '  ring','']
    return out


def prove_stage(a,m):
    k=m-1
    inp=f'input_V{m}_L'
    return [f'theorem advance{m} (ctx : Frame d S {a} A ω y) (src : Sources d S ω y)',
            f'    (j : Jet{k} d S ω y (shape d {k})) : Jet{m} d S ω y (shape d {m}) := by',
            f'  have ht : Cell d S ω y input_V{m}_t {m} (pre d {m}).T := by',
            '    apply stepT (by decide)',
            '    intro l hl',
            f'    rw [← identifyE{m} j src l hl]',
            f'    exact ctx.zero_hom hl (by decide) checkedE{m}',
            f'  have jt := j.stayAt (closeT d (m:={m}) (by decide))',
            f'  have hn : Cell d S ω y input_V{m}_N {m} (pre d {m}).N := by',
            f'    have hF := ctx.of_T (X := withT d {m}) (m:={m}) (by decide)',
            f'      (zero_low (bounds d (m:={m}) (by decide)).1 (by decide)) ht bit{m}t shortF{m}',
            f'    have hW := ctx.of_W (m:={m}) hF ht jt.V{m-2}_t jt.V0_t shortW{m}',
            '    apply stepN ctx.clk.reg (by decide)',
            '    intro l hl',
            f'    rw [← identifyG{m} jt src hF hW l hl]',
            f'    exact ctx.zero_hom hl (by decide) checkedG{m}',
            f'  have jn := j.stayAt (closeN d (m:={m}) (by decide))',
            f'  have hL : Cell d S ω y {inp} {m} (test d {m} ω y {inp}).L := by',
            f'    apply stepL ctx (by decide) check_dv_V{m}_L',
            '    intro l hl',
            f'    rw [← identifyJ{m} jn src',
            *[f'        (ctx.of_{op} (m:={k}) hn check_d{op}_V{m}_N)' for op in 'uv'],
            '        l hl]',
            f'    exact ctx.zero_hom hl (by decide) checkedJ{m}',
            f'  have jx := finish{m} ctx (j.stayAt (closeTrial d (m:={m}) (by decide) ω y {inp})) hn hL ht',
            f'  have final : Cell d S ω y {inp} {m} (shape d {m}).L := by',
            '    apply stepFinal ctx.clk.reg (by decide) hL',
            '    intro l hl',
            f'    rw [← identifyC{m} jx src l hl]',
            f'    exact ctx.zero_col hl (by decide) checkedC{m}',
            f'  exact finish{m} ctx (j.stayAt (closeShape d (by decide)))',
            '    (stepN_end (by decide) hn) final (stepT_end (by decide) ht)','']


def stages(a,bank):
    ns=f'Speed{a}'
    prev=f'FifthSeed{a}'
    for m in range(2,5):
        groups=recipes(m)
        out=head(a,[prev])+[VARS,'']+jet(a,m)
        for h,rows in groups.items():
            out+=recipe(a,bank,m,h,rows)
            out+=match_proof(a,m,h,rows)
        out+=prove_stage(a,m)
        prev=f'FifthStage{a}{m}'
        record(prev,'\n'.join(out+footer(ns,f'advance{m}')))
    out=head(a,[prev,f'FifthFilled{a}'])+[VARS,'',
        f'theorem build (ctx : Frame d S {a} A ω y) (src : Sources d S ω y) : Base d S ω y := by',
        '  have j := advance4 ctx src (advance3 ctx src (advance2 ctx src (begin1 ctx)))',
        '  exact {']
    for n in sources(5): out+=[f'    {n} := src.{n}']
    for i in range(1,5):
        for c in COMP: out += [f'    V{i}_{c} := j.V{i}_{c}']
    out+=['  }','']
    record(f'FifthBuild{a}','\n'.join(out+footer(ns,'build')))


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    for a in map(int,sys.argv[1] if len(sys.argv)>1 else '12'):
        print('Type',a)
        p,X = data(a)
        bank = basis(a,p,X)
        stages(a,bank)
    print('PASS. All 24 raw lower-stage equations verified over Q.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
