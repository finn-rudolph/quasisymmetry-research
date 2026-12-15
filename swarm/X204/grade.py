"""Group the last solves by degree in profile constants. All operations
preserve degree, including D and replacement of K r by one. The last group
collects terms of degree at least three. The final equality recombines in
Lean, so no grading lemma or trust in the partition is needed."""
from gen import Disk,emit,simp,balanced,degree
from disk import Ring
from reduce import poly,jet,vs,defin,unfold,chunks,dd,md

limit=3
def w(n):
    if n in ('K','r','X') or n[0] in 'pt':return 0
    return 1

def blocks(r,f,wt=w):
    out={}
    ws=[wt(n) for n in r.names]
    for m,c in f.terms():
        j=min(limit,sum(a*b for a,b in zip(ws,m)))
        out.setdefault(j,{})[m]=c
    return {j:r.ctx.from_dict(v) for j,v in sorted(out.items())}

def adddefs(k,r,ps):
    return ''.join(defin(k+'g'+str(j),r,f) for j,f in ps.items())

def merge(k,ps):
    chunks[k]=sum((unfold(k+'g'+str(j)) for j in ps),[])
    return 'def Jet.'+k+' (z : Jet F) : F :=\n    '+balanced([f'z.{k}g{j}' for j in ps])+'\n\n'

def partition(r,value,need):
    t=vs
    for k in need:
        ps=blocks(r,value[k])
        if len(ps)<2:continue
        tag='v'+k
        t+=adddefs(tag,r,ps)
        rhs=balanced([f'z.{tag}g{j}' for j in ps])
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 5000000 in -- regroup the previous solve by degree
theorem Jet.sort_{k} (z : Jet F) : z.{tag} = {rhs} := by
'''
        t+=simp(unfold(tag)+sum((unfold(tag+'g'+str(j)) for j in ps),[]))+'  ring\n\n'
    return t

def deps(k,r,rows):
    return sorted({n.removeprefix('D') for n,e in zip(r.names,rows[k].degrees())
              if e>0 and n.removeprefix('D') in rows})

def split(k,r,rows,value,cof):
    needs=deps(k,r,rows)
    ps={n:blocks(r,value[n]) for n in needs}
    alt={n:{j:'v'+n+(f'g{j}' if len(p)>1 else '') for j in p} for n,p in ps.items()}
    tags={v:j for p in alt.values() for j,v in p.items()}
    u=Ring(r.names+list(tags)+['D'+v for v in tags])
    def wt(n):
        n=n.removeprefix('D')
        if n in tags:return tags[n]
        return w(n)
    def by(n):
        q=n.removeprefix('D')
        if q in alt:
            return sum((u.g[('D' if q!=n else '')+x] for x in alt[q].values()),u.zero)
        return u.g[n]
    def field(n):
        if n in tags:return 'z.'+n
        if n.startswith('Dv'):return 'z.D (z.'+n[1:]+')'
        return jet(n)
    def dep(n):return n.removeprefix('D')
    inp=blocks(u,rows[k].compose(*[by(n) for n in r.names]),wt)
    val=blocks(r,value[k])
    cf=blocks(r,cof[k])
    print(k,'graded input',[(j,len(p),len(val.get(j,r.zero)),len(cf.get(j,r.zero))) for j,p in inp.items()])
    t=vs
    for j,p in inp.items():
        name='v'+k+f'g{j}'
        lhs='in'+k+f'g{j}'
        c='co'+k+f'g{j}'
        t+=defin(lhs,u,p,field)
        if k=="R43" and j in (0,2):
            import finalrow
            t+=finalrow.split_last(j,r,u,p,ps,alt,tags,val[j])
            continue
        if j==1 and k in ("N31","N22","R43"):
            import linear
            t+=linear.solve(k,j,r,u,p,ps,alt,tags,val[j],cf[j])
            continue
        t+=defin(name,r,val.get(j,r.zero))
        t+=defin(c,r,cf.get(j,r.zero))
        used=sorted({dep(n) for n,a in zip(u.names,p.degrees()) if a>0 and dep(n) in tags})
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 12000000 in -- differentiate and collect this degree of the solve
theorem Flow.val_{k}g{j} (h : Flow z) : z.{lhs} = z.{name} := by
'''
        t+=simp(unfold(lhs)+unfold(name)+sum((unfold(n) for n in used),[])+dd)
        if j in cf:t+='  linear_combination (norm := (simp only ['+', '.join(unfold(c))+']; ring1)) z.'+c+' * h.unit\n\n'
        else:t+='  ring\n\n'
    t+=merge('v'+k,inp)
    t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 12000000 in -- recombine degrees by distributivity
theorem Flow.val_{k} (h : Flow z) : z.{k} = z.v{k} := by
'''
    t+=simp(['Jet.v'+k]+[f'← h.val_{k}g{j}' for j in inp]+unfold(k)+
       [f'h.val_{n}' for n in needs]+['Jet.v'+n if degree(n)==4 and n[0] in 'NL'
          else 'Jet.sort_'+n for n in needs if len(ps[n])>1]+
       sum((unfold('in'+k+f'g{j}') for j in inp),[])+md+['h.der.add'])
    t+='  ring\n\n'
    return t

def build(data):
    r,rows,value,cof=data
    last=[k for k in rows if degree(k)==4 and k not in ('N40','L31','f4','R42','R40') and k[0]!='W']
    need=sorted({n for k in last for n in deps(k,r,rows) if n not in last})
    prev='RawW04'
    for m in range(2,5):
        name='Grade'+str(m)
        emit(name,prev,'Group the degree '+str(m)+' solves by profile degree.',
            partition(r,value,[n for n in need if degree(n)==m]))
        prev=name
    for k in last:
        if len(rows[k])>=90:chunks[k]=[f'Jet.{k}_{i//30}' for i in range(0,len(rows[k]),30)]
        name='Raw'+k
        body=split(k,*data)
        if k in ("N31","N22","R43","N13","L22"):
            for j in range(limit+1):
                cut=body.index("def Jet.in"+k+"g"+str(j+1) if j<limit else "def Jet.v"+k+" (")
                tag=name+"Part"+str(j)
                if k=="R43" and j in (0,2):
                    for i,marker in enumerate(["def Jet.inR43g"+str(j)+"s"+str(q) for q in [1,2]]+["def Jet.vR43g"+str(j)+"_0 "]):
                        offset=body.index(marker)
                        piece=tag+"Block"+str(i)
                        emit(piece,prev,"Degree-four terms of R43.",body[:offset])
                        prev=piece
                        body=vs+body[offset:]
                        cut+=len(vs)-offset
                if j==1 and k in ("N31","N22","R43"):
                    for i,marker in enumerate(['def Jet.in'+k+'g1c'+str(q) for q in [1,2,3]]+
                            ['set_option maxRecDepth 8192 in\nset_option maxHeartbeats 7000000']):
                        offset=body.index(marker)
                        piece=tag+'Block'+str(i)
                        emit(piece,prev,'Linear terms in '+k+' by profile constant.',body[:offset])
                        prev=piece
                        body=vs+body[offset:]
                        cut+=len(vs)-offset
                emit(tag,prev,"Profile degree "+str(j)+" in "+k+".",body[:cut])
                prev=tag
                body=vs+body[cut:]
        emit(name,prev,"Expand "+k+" in profile degrees for R43.",body)
        prev=name
