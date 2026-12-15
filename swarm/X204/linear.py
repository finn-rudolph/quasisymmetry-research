"""Resolve the linear part of N31 by which profile parameter occurs.
Grouping the independent coefficients keeps the calculation reviewable.
"""
from gen import emit,balanced,simp
from disk import Ring
from reduce import defin,unfold,jet,dd,vs,chunks
def solve(k,j,r,u,p,ps,alt,tags,answer,cofactor):
    from grade import blocks
    assert j==1
    t=''
    # A linear term contains I, one of P and j, or another coefficient.
    def gr(n):
        if n in ['K','r','X'] or n[0] in 'pt':return 0
        return 1 if n=='I' else 2 if n in ('P','j') else 3
    pieces={}
    used={n.removeprefix('D') for n,a in zip(u.names,p.degrees()) if a>0}
    for n,xx in alt.items():
        if j in xx and xx[j] in used:
            tag=xx[j]
            pieces[tag]=blocks(r,ps[n][j],gr)
    ls={}
    rew=[]
    for tag,gs in pieces.items():
        if len(gs)==1:
            ls[tag]={next(iter(gs)):tag}
            continue
        ls[tag]={i:tag+k+'c'+str(i) for i in gs}
        for i,f in gs.items():t+=defin(ls[tag][i],r,f)
        rhs=balanced(['z.'+n for n in ls[tag].values()])
        rew.append('Jet.split'+tag+k)
        t+=f'''set_option maxHeartbeats 3500000 in -- collect the linear profile terms
theorem Jet.split{tag}{k} (z : Jet F) : z.{tag} = {rhs} := by
'''
        t+=simp(unfold(tag)+sum((unfold(n) for n in ls[tag].values()),[]))+'  try ring\n\n'
    new={v:i for l in ls.values() for i,v in l.items()}
    fresh=[n for n in new if n not in tags]
    b=Ring(u.names+fresh+['D'+n for n in fresh])
    def by(n):
        x=n.removeprefix('D')
        return sum((b.g[('D' if x!=n else '')+v] for v in ls[x].values()),b.zero) if x in ls else b.g[n]
    def weight(n):
        n=n.removeprefix('D')
        return new.get(n,tags.get(n,gr(n)))
    def field(n):
        if n.startswith('Dv'):return 'z.D (z.'+n[1:]+')'
        if n.startswith('v'):return 'z.'+n
        return jet(n)
    inp=blocks(b,p.compose(*[by(n) for n in u.names]),weight)
    val=blocks(r,answer,gr)
    co=blocks(r,cofactor,gr)
    lhs='in'+k+'g1'
    name='v'+k+'g1'
    t+=defin(name,r,answer)
    for i,a in inp.items():
        q=lhs+'c'+str(i)
        v=name+'c'+str(i)
        c='co'+v
        use=sorted({n.removeprefix('D') for n,x in zip(b.names,a.degrees()) if x>0 and n.removeprefix('D').startswith('v')})
        t+=defin(q,b,a,field)+defin(v,r,val[i])+defin(c,r,co[i])
        print(k,'linear slice',i,len(a),len(val[i]),len(co[i]))
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in -- collect one class of linear profile terms
theorem Flow.val_{v} (h : Flow z) : z.{q} = z.{v} := by
'''
        t+=simp(unfold(q)+unfold(v)+sum((unfold(n) for n in use),[])+dd)
        t+='  linear_combination (norm := (simp only ['+', '.join(unfold(c))+']; ring1)) z.'+c+' * h.unit\n\n'
    t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 7000000 in -- recombine the independent linear terms
theorem Flow.val_{k}g1 (h : Flow z) : z.{lhs} = z.{name} := by
  calc
    z.{lhs} = {balanced(['z.'+lhs+'c'+str(i) for i in inp])} := by
'''
    t+=simp(unfold(lhs)+rew+['h.der.add']+sum((unfold(lhs+'c'+str(i)) for i in inp),[]),indent=6)+'      try ring\n'
    t+='    _ = z.'+name+' := by\n'
    t+=simp(['h.val_'+name+'c'+str(i) for i in inp]+unfold(name)+sum((unfold(name+'c'+str(i)) for i in inp),[]),indent=6)+'      try ring\n\n'
    return t
