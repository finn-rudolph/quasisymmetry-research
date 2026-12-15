"""X204. Expand the triangular solves in a field, imposing the two rates and
K r = 1. Each step records the cofactor of that unit identity. The generated
Lean proof takes the frozen equations through the checked jet comparison."""
from gen import steps, emit, simp, balanced, con, env, degree, Disk
from flint import fmpq

def evaluate():
    r,rows=steps()
    # d.D reduces mod K r - 1. Take unreduced derivatives here, since the
    # cofactor in Lean must include reductions in the differentiated terms.
    value={}
    cof={}
    for k,f in rows.items():
        a=r.sub(f,**value)
        cof[k],value[k]=divmod(a,r.K*r.r-1)
        if k[0]!='R':value['D'+k]=r.D(value[k])
    return r,rows,value,cof

def jet(s):
    if s[0] in 'pt' and s[1:].isdigit():
        base='z.'+('p' if s[0]=='p' else 'T')
        for _ in range(int(s[1:])):
            base='z.D ('+base+')'
        return base
    if s in ('K','r','X'):return 'z.'+s
    if s[0] in 'WNLfR':return 'z.'+s
    if s.startswith('D'):return 'z.D ('+jet(s[1:])+')'
    return 'algebraMap ℝ F (z.c.'+con(s)+')'

def poly(r,f,nm=jet):
    def term(m,c):
        a=[nm(n) + (' ^ '+str(e) if e>1 else '') for n,e in zip(r.names,m) if e]
        if c!=1 or not a:a.insert(0,str(c) if c>0 and c.q==1 else '('+str(c)+')')
        return ' * '.join(a)
    return balanced([term(m,c) for m,c in f.terms()])

vs="""open QS.MomentField

variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F] {z : Jet F}

"""
flow="""structure Flow (z : Jet F) : Prop extends Rates z where
  der : IsRealDeriv z.D

"""
md='map_add map_sub map_mul map_div₀ map_neg map_pow map_ofNat map_one map_zero'.split()
dd='''h.der.mul h.der.add h.der.neg h.der.sub h.der.const h.der.zero h.der.one h.der.div_ofNat
 h.der.ofNat h.der.pow Nat.reduceAdd Nat.reduceSub Nat.cast_ofNat Nat.cast_one Nat.cast_zero
 zero_mul mul_zero zero_add add_zero pow_zero pow_one h.dX h.dK h.dr'''.split()
chunks={}
def unfold(k):
    return ['Jet.'+k]+chunks.get(k,[])
def defin(k,r,f,fn=jet):
    t=''
    terms=list(f.terms())
    rhs=poly(r,f,fn)
    if len(f)>55:
        chunks[k]=[]
        for i in range(0,len(terms),28):
            name=f'Jet.{k}_{i//28}'
            chunks[k].append(name)
            part=r.ctx.from_dict(dict(terms[i:i+28]))
            t+=f'def {name} (z : Jet F) : F :=\n    '+poly(r,part,fn)+'\n\n'
        rhs=balanced([s+' z' for s in chunks[k]])
    t+=f'def Jet.{k} (z : Jet F) : F :=\n    '+rhs+'\n\n'
    return t
def proof(k,r,rows,value,cof):
    deps=sorted({n.removeprefix('D') for n,e in zip(r.names,rows[k].degrees())
                   if e>0 and n.removeprefix('D') in rows})
    t=defin('v'+k,r,value[k])
    if len(cof[k])>55:
        t+=defin('co'+k,r,cof[k])
    t+=f"""set_option maxRecDepth 8192 in
set_option maxHeartbeats {2000000 if degree(k)==2 else 7500000} in -- differentiate the previous solves and collect over the unit relation
theorem Flow.val_{k} (h : Flow z) : z.{k} = z.v{k} := by
"""
    t+=simp(unfold(k)+unfold('v'+k)+['h.val_'+n for n in deps]+sum((unfold('v'+n) for n in deps),[])+md+dd)
    if len(cof[k])>55:
        t+='  linear_combination (norm := (simp only ['+', '.join(unfold('co'+k))+']; ring1)) z.co'+k+' * h.unit\n\n'
    elif cof[k]:t+='  linear_combination ('+poly(r,cof[k])+') * h.unit\n\n'
    else:t+='  try ring\n\n'
    return t

if __name__=='__main__':
    data=evaluate()
    r,rows,value,cof=data
    for k in rows:
        print(k,len(rows[k]),len(value[k]),len(cof[k]))
    prev='Two QS.Lib.MomentFieldDeriv'
    for name,m,tags in [('Low',2,'WNLfR'),('Mid',3,'WNL'),('MidPivot',3,'f'),('Raw32',3,'R32'),('Raw30',3,'R30')]:
        body=vs+(flow if name=='Low' else '')
        if name=='Mid':prev+=' ThreeRows'
        for k in rows:
            if degree(k)==m and (k==tags if tags.startswith('R') else k[0] in tags):
                body+=proof(k,*data)
        emit(name,prev,'Expand degree '+str(m)+' using the transverse rates.',body)
        prev=name
    prev='Raw30 FourRows'
    for k in rows:
        if degree(k)!=4 or k[0]!="W":continue
        if len(rows[k])>=90:
            chunks[k]=[f'Jet.{k}_{i//30}' for i in range(0,len(rows[k]),30)]
        name='Raw'+k
        body=vs+proof(k,*data).replace('7500000','18000000')
        emit(name,prev,'Expand '+k+' for the fourth transverse residual.',body)
        prev=name
    import grade
    grade.chunks.update(chunks)
    grade.build(data)
