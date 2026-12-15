"""X226. Higher Taylor rows. Run using PYTHONPATH="$PWD/swarm/X157"
swarm/sw run X226 swarm/X226/table.py with optional --check.
"""
from generate_high import render,indices,extra
from fast_higher import out,wt,jets,calc,r,rows
from late import file,maps
from reduce import jet
from grade import blocks

def conv():
    s='''namespace Tape

variable (a b : Tape F)

'''
    for i in range(10):
        target=' + '.join(f'a.get {j} * b.get {i-j}' for j in range(i+1))
        s+=f'''theorem product{i} : (a.mul b).get {i} =
    {target} := by
  norm_num [get_mul,Finset.sum_range_succ]

theorem upper{i} : a.up.get {i} = {"a.get "+str(i-1) if i else "0"} := rfl
theorem constant{i} (x : F) : (Tape.pure x).get {i} = {"0" if i else "x"} := rfl

'''
    file('Convolution','Tape',s+'end Tape\n\n')

def start():
    return '''open QS.ParticularAlg.Fast HahnSeries LaurentSeries

variable [CharZero F] [Algebra ℂ F] [Algebra ℝ F] [IsScalarTower ℝ ℂ F] [CharZero F⸨X⸩]
  {w : Frame F} {c : Profile}

'''

arith='''Nat.reduceSub,map_zero,map_one,Nat.cast_zero,Nat.cast_one,Nat.cast_ofNat,
      zero_mul,mul_zero,one_mul,mul_one,add_zero,zero_add,neg_zero'''
center='''w.center.1,w.center.2.1,w.center.2.2,s.x₁,s.x₂,s.x₃,s.v₁,s.v₃,s.u₂'''
slots='''Tape.get_add,Tape.get_series,Tape.pow,
      '''+', '.join('Tape.'+s+str(i) for s in ('product','upper','constant') for i in range(10))+''',
      Tape.pure_mul,Tape.mul_pure'''
logs='''shift,map_add,map_neg,map_sub,map_zero,log_real w.L,w.L.leibniz,w.L.leibniz_pow,
      w.L.map_intCast,w.L.map_natCast,w.log_num,w.L.map_one_eq_zero,nsmul_eq_mul,
      smul_eq_mul,smul_zero,w.first.2.2,s.v₂,s.u₃'''
def joint(ts):
    return ' ∧\n    '.join(ts)
def proof(ts):
    x=ts[-1]
    for y in reversed(ts[:-1]):x=f'(And.intro {y}\n    {x})'
    return x

def generate_jets():
    s=start()+'''namespace Frame

variable (w) (c)

'''
    specs={'p':'(Tape.series w.x).add (Tape.series w.v)','t':'Tape.series w.u'}
    for t in 'pt':
        for i in range(1,6):
            n=t+str(i)
            prev=specs[t] if i==1 else f'w.{t}Tape{i-1}'
            raw=jet(n).replace('z.','(w.state c).')
            old='expansion'+t.upper() if i==1 else 'expansion'+t+str(i-1)
            s+=f'''def {t}Tape{i} := w.negative.mul (({prev}).phase {i} w.L)

theorem expansion{n} : Expand {i+1} ({raw}) w.{t}Tape{i} :=
  w.expansionD c (w.{old} c)

'''
    s+='''variable {w c} (s : Initial w c)
include s

'''
    for t in 'pt':
        for i in range(1,6):
            n=t+str(i)
            max_i=9 if i<=3 else 6
            parts=[f'w.{t}Tape{i}.get {k} = {render(jets[n][k])}' for k in range(max_i+1)]
            old=f'coeff{t}{i-1} s,' if i>1 else ''
            s+=f'''set_option maxHeartbeats 5000000 in -- evaluate the derivative at all needed slots
theorem coeff{n} :
    {joint(parts)} := by
  simp only [{t}Tape{i},negative,Tape.get_phase,{old}{slots},
      {center},{arith}]
  simp only [{logs},{arith}]
  simp only [defect,{maps},Int.cast_sub,Int.cast_ofNat,Int.cast_zero,Int.cast_one,{arith}]
  refine ⟨{','.join('?_ ' for _ in parts)}⟩ <;> first | exact True.intro | ring

'''
    file('TableJets','Convolution Resonance',s+'end Frame\n\n')

def term(m,c,k):
    atoms=[]
    d=k
    if c!=1 or not any(m):
        h='(Expand.one (F := F))' if abs(c.p)==1 else f'(Expand.num (F := F) {abs(c.p)})'
        if c<0:h=f'({h}.neg)'
        if c.q!=1:h=f'({h}.frac {c.q})'
        atoms.append(h)
    for n,e in zip(r.names,m):
        if not e:continue
        d-=wt(n)*e
        if n in jets:
            u={'r':'R','p0':'P','t0':'T'}.get(n,n)
            h=f'(w.expansion{u} c)'
        else:
            h=f'(Expand.real (F := F) (c.{jet(n).split("z.c.")[1]})'
        if e>1:h=f'({h}.pow {e})'
        atoms.append(h)
    assert d>=0
    p=atoms[0]
    for h in atoms[1:]:p=f'({p}.mul {h})'
    return '('+p+'.up'*d+')' if d else p

def combine(ts):
    m=len(ts)
    if m==1:return ts[0]
    i=m-1 if m<=4 else m//2
    if m-i<=4:
        t=combine(ts[:i])
        for q in ts[i:]:t=f'({t}.add\n    {q})'
        return t
    return f'({combine(ts[:i])}.add\n    {combine(ts[i:])})'

def witness(f,k):
    terms=[term(m,c,k) for m,c in f.terms()]
    if len(terms)>55:terms=[combine(terms[j:j+28]) for j in range(0,len(terms),28)]
    return combine(terms)

def expand(d):
    known=', '.join('Frame.coeff'+t+str(i)+' s' for t in 'pt' for i in range(1,d+1))
    return f'''  simp only [{slots},
      {known},{center},s.flat,{arith}] at u
  simp only [profile,{maps},{arith}] at u ⊢
'''

def equations(k):
    return [i for n,i in [(q,i) for q,t,i in indices]+extra if k==n]

def mainrow(k):
    js=equations(k)
    types=joint([render(out[k][i])+' = 0' for i in js])
    a=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 14000000 in -- expand selected coefficients of the corrected {k} row
theorem row{k} :
    {types} := by
'''
    if k=='Ric':
        a+='''  have f := (w.expansionD c (w.expansionX c)).add
    (((((w.expansionX c).pow 2).add (((Expand.num 2).mul (w.expansionR c)).mul
      (w.expansionT c)).up.up.up).add
      (((w.expansionR c).pow 2).neg.up.up.up.up.up.up)).neg)
  have g := f.vanish (by
    change (w.state c).D (w.state c).X + -((w.state c).X^2 +
        2*(w.state c).r*(w.state c).T + -((w.state c).r^2)) = 0
    rw [← sub_eq_add_neg,← sub_eq_add_neg,sub_eq_zero]
    exact h.tilt)
'''
    else:
        a+=f'''  have f := {witness(rows[k],dict(Q=4,C=5,M=5)[k])}
  have g := f.vanish h.{k}
'''
    a+='  have u := '+proof([f'(g {i})' for i in js])+'\n'
    if k=='Ric':
        a+=f'''  simp only [Frame.negative,Tape.get_phase,{slots},{center},{arith}] at u
  simp only [{logs},{arith}] at u
  simp only [{maps},Int.cast_sub,Int.cast_one,Int.cast_ofNat,Int.cast_zero,{arith}] at u ⊢
'''
    else:a+=expand(3)
    a+='  obtain ⟨'+','.join('e'+str(i) for i in js)+'⟩ := u\n'
    a+='  refine ⟨'+','.join('?_' for i in js)+'⟩\n'
    for i in js:a+='  · linear_combination e'+str(i)+'\n'
    return a+'\n'

def lastrow():
    s=''
    ps=blocks(r,rows["N"])
    for i,f in ps.items():
        g=calc(f,7)
        s+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 12000000 in -- extract orders four and six in the existing profile degree
omit h in
theorem last{i} :
    ∃ y : Tape F, Expand 7 (w.state c).Ng{i} y ∧
    y.get 4 = {render(g[4])} ∧
    y.get 6 = {render(g[6])} := by
  have f := {witness(f,7)}
  refine ⟨_,f,?_⟩
  simp only [{slots},
      {', '.join('Frame.coeff'+t+str(i)+' s' for t in 'pt' for i in range(1,6))},
      {center},s.flat,{arith}]
  simp only [profile,{maps},{arith}]
  constructor <;> first | exact True.intro | ring

'''
    s+=f'''set_option maxHeartbeats 4000000 in -- recombine the four profile degrees
theorem rowN :
    {render(out["N"][4])} = 0 ∧
    {render(out["N"][6])} = 0 := by
'''
    for i in ps:s+=f'  obtain ⟨_,f{i},a{i},b{i}⟩ := last{i} s\n'
    s+='''  have g := (((f0.add f1).add f2).add f3).vanish h.N
  have a := g 4
  have b := g 6
  simp only [Tape.get_add,a0,a1,a2,a3,b0,b1,b2,b3,profile,'''+maps+'''] at a b ⊢
  constructor
  · linear_combination a
  · linear_combination b

'''
    return s

def raw():
    s=start()+'''namespace Rows

variable (h : Rows w c) (s : Initial w c)
include h s

'''
    for k in ['Ric','Q','C','M']:s+=mainrow(k)
    s+=lastrow()
    s+='''set_option maxHeartbeats 4000000 in -- assemble the five rows in recurrence order
theorem moments : Moments w c := by
'''
    for k in ['Ric','Q','C','M','N']:s+='  obtain ⟨'+','.join(k+str(i) for i in equations(k))+'⟩ := h.row'+k+' s\n'
    s+='  exact ⟨'+','.join(k+str(i) for k,i in [(q,i) for q,t,i in indices]+extra)+'⟩\n\n'
    file('TableRows','Moments TableJets',s+'end Rows\n\n')
conv()
generate_jets()
raw()
