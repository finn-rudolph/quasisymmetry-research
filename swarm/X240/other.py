"""Matched reductions of other generated proof families."""
from cases import q,prefix,src,variants,external,rename,joined,header
from meter import imports,imp_re
import re
from pathlib import Path


def pair(s,t,rs):
    return [('split',{'Bench0':s},{'Bench0':rs}), ('one',{'Bench0':t},{'Bench0':rs})]


def heart(s,cap=96000000):
    # Account for the unpartitioned polynomial, still bounded.
    return re.sub(r'set_option maxHeartbeats [0-9]+ in.*',
                  f'set_option maxHeartbeats {cap} in -- same finite limit for the full polynomial and pieces',s)


def rows(fast):
    k='Regular' if fast else 'Slow'
    s=src('QS.Proofs.MixedArc'+k+'Rows')
    pattern=r'-- The generated proof follows[^\n]*\nset_option [^\n]*\nprivate theorem (r\d+_\d+)_part :.*?  have hsum := (.*?)\n  unfold Data\.\1\n  apply hsum.congr <;> ring\n'
    groups=dict(re.findall(pattern,s,re.S))
    assert len(groups)==(13 if fast else 3)
    t=re.sub(pattern,'',s,flags=re.S)
    for n,h in groups.items():
        assert t.count('h.'+n+'_part')==1
        t=t.replace('h.'+n+'_part','('+h+')')
    names=['r31']+(['r43'] if fast else [])
    for r in names:
        chunks=' '.join('Data.'+n for n in groups if n.startswith(r+'_'))
        t=t.replace('  unfold Data.'+r+'\n','  unfold Data.'+r+' '+chunks+'\n')
    return pair(heart(s),heart(t),['QS.RankMixed.MixedArc.'+k+'Jets.'+r+'_expansion' for r in names])


def early():
    s=src('QS.Proofs.TransverseAlgEarly')
    s=s.replace("set_option maxHeartbeats 2000000 in -- recombine profile degrees", "set_option maxRecDepth 8192 in\nset_option maxHeartbeats 2000000 in -- recombine profile degrees")
    parts=re.split(r'(?=set_option maxRecDepth 8192 in\nset_option maxHeartbeats \d+ in[^\n]*\ntheorem readN)',s)
    assert len(parts)==6
    head,tail=parts[0],parts[-1]
    raw=[]
    for i,b in enumerate(parts[1:-1]):
        one,after=b.split('  refine s.change ?_')
        raw.append(one.split('  have s := ')[1].rstrip())
        assert 'theorem readNg'+str(i) in one
        if i==0:
            norm=after[:after.index('  apply Four.ext')]
        assert after.startswith(norm)
    for i,v in enumerate(raw):
        tail=tail.replace(f'(w.readNg{i} c)','('+v+')')
    t=head+tail.replace('  apply Four.ext <;> simp only [Four.add] <;> ring',norm+
                        '  apply Four.ext <;> dsimp only <;> ring')
    return pair(heart(s),heart(t),['QS.RankTransverse.V.Fast.Frame.readN'])


def dot(name):
    """All component computations feed the same Rep conclusion in both arms."""
    f=name.startswith('Full')
    n=5 if f else 4
    t=name[-4:].lower()
    u,i,j=t[1:]
    ns='QS.Quartic.Ellipse.Full' if f else 'QS.Quartic.Tables'
    ins='(fifth 1)' if f else 'deepIns'
    bodies={prefix+name+k:q(name+k) for k in ('N','L','T','')}
    # FreeWind lies between pu41N and pu41L. Move N after the shared
    # prebuilt FreeWind in a separate namespace of *declarations*.
    if name=='FullPU41':
        for key,s in bodies.items():
            s=s.replace('pu41N','bench41N')
            if key.endswith('N'):
                s=s.replace(prefix+'FullBasisC54',prefix+'FullReady5')
            if key.endswith('L'):
                s=s.replace(prefix+'FullReady5',prefix+'FullPU41N')
            bodies[key]=s
    first=bodies[prefix+name+'N']
    last=bodies[prefix+name]
    pat=r'\(productAt '+i+' '+j+r' (\w+) \(X'+u+r'O (\w+)\)\)'
    w,x=re.search(pat,bodies[prefix+name+'T']).groups()
    for k in 'NLT':
        z=re.search(pat,bodies[prefix+name+k]).groups()
        assert z==(w,x) or (name=='FullPU41' and z==('wx','x5'))
    if not f:
        rep=f'''theorem {t}_rep {{x : ℕ → ℝ → ℝ}} {{J : Set ℝ}} {{d : PressureData}} {{X : Pressure.Triple}}
    (hi : InsOk x J d 4 deepIns) (hw : RepT x J 4 (Pressure.W d X) {w})
    (hx : RepT x J (4+1) X {x}) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.P{u} d X) {i} {j})) {t} := by
  exact rep_eqv hi.env.guards (rep_at_{u} (i := {i}) (j := {j}) (c := {t}prod) hi hw
    hx (by decide) (triple_check {t}N_check {t}L_check {t}T_check))
    {t}_check
'''
        off=last.rindex('\nend\n')
        last=last[:off]+rep+last[off:]
        bodies[prefix+name]=last
    one=header(first)+last[last.index('/-!'):]
    one=re.sub(r'def '+t+r'prod : TTab := .*?\n','',one)
    assert one.count(f'({u}At {i} {j} {ins} {t}prod)')==1
    one=one.replace(f'({u}At {i} {j} {ins} {t}prod)',f'(coeffO {i} {j} (p{u}P {n} {ins} {w} {x}))')
    args='hp.W (hp.shape.mono (by decide))' if f else 'hw hx'
    new=f'''  have hentry := rep_p{u}P hi {args}
  exact rep_eqv hi.env.guards (rep_coeff hentry (i := {i}) (j := {j}) (by decide)) {t}_check'''
    one=re.sub('  exact rep_eqv hi.env.guards .*?\n    '+t+'_check',new,one,flags=re.S)
    assert one.count('rep_coeff hentry')==1
    return variants(bodies,[ns+'.'+t+'_rep'],one)


def dotall():
    return sorted(p.stem[len('QuarticRigidity'):] for p in Path('QS/Proofs').glob('QuarticRigidity*')
                  if re.fullmatch(r'QuarticRigidity(?:FullP|BoundB)[UV]\d\d', p.stem))


def simp_lists(s):
    return [[' '.join(item.split()) for item in l.split(',')]
            for l in re.findall(r'simp only \[([^\]]+)\]',s,re.S)]


def single_simp(xs):
    return '  simp only ['+', '.join(dict.fromkeys(xs))+']\n'


def high42():
    H='QS.Proofs.RankMixedFourHigh42'
    R='QS.Proofs.RankMixedFourRow42'
    high,low=heart(src(H)),heart(src(R))
    parts={H:high,R:low}
    rhs=['QS.RankMixed.Four.eqR42']
    a,b=simp_lists(high)
    c,d,e=simp_lists(low)
    def cof(s):
        return re.search(r'  linear_combination (.+) \* H.unit p',s,re.S)[1]
    # collectedR42 is high42 plus the other terms. Use the same
    # substitution lemmas and the sum of the two Laurent cofactors.
    one=low[:low.index('  simp only [')].replace(H,imports(high)[0]).replace(', eval_high42 H p','')
    one+=single_simp(c)
    one+=single_simp([v for v in a+d if not v.startswith('highJets42')])
    one+=single_simp(b+e)
    one+='  linear_combination ('+cof(high)+' + '+cof(low)+') * H.unit p\n\nend\n\nend QS.RankMixed.Four\n'
    vs=variants(parts,rhs,one)
    return vs


def raw(k,j=None):
    """Undo X204's subpartition of a homogeneous component or all four.
    The cofactor of the unit identity is additive. Copy the original
    polynomial and derivative rules and retain no subcase result."""
    base='QS.Proofs.TransverseInvRaw'+k
    chain=[]
    for i in (range(4) if j is None else [j]):
        st=base+'Part'+str(i)
        for m in range(4):
            if Path((st+'Block'+str(m)).replace('.','/')+'.lean').is_file():
                chain.append(st+'Block'+str(m))
        chain.append(st)
    if j is None: chain.append(base)
    parts={name:heart(src(name),160000000) for name in chain}
    target=k if j is None else k+'g'+str(j)
    h=parts[chain[0]]
    alltext='\n'.join(parts.values())
    defs=re.findall(r'^(def Jet\.(\w+) .*?\n\n)',alltext,re.M|re.S)
    assert len(defs)==alltext.count('def Jet.')
    want=r'(?:co(?:v)?'+k+r'g\d(?:[cs]\d)?|v'+k+r'(?:g\d)?'+(r'|in'+target if j is not None else '')+r')(?:_\d+)?'
    ds={n:t for t,n in defs if re.fullmatch(want,n)}
    assert 'v'+target in ds
    cuts=re.findall(r'; ring1\)\) z\.(\w+) \* h.unit',alltext)
    assert len(cuts)==alltext.count('linear_combination') and all(n in ds for n in cuts)
    data=[]
    defined={n for _,n in defs}
    # Drop rewrites to the auxiliary case proofs. Use the original unsliced
    # inputs for each variable via its full definition, including its chunks.
    for v in sum(simp_lists(alltext),[]):
        if v.startswith('Jet.'):
            if v.startswith('Jet.split'): continue
            if v[4:] in defined and v[4:] not in ds: continue
        if '← h.val_' in v or v.startswith('h.val_v'+k+'g'): continue
        if v.startswith('Jet.co'): continue
        data.append(v)
    data += ['Jet.'+n for n in ds if not n.startswith('co')]
    th='theorem Flow.val_'+target
    stmt=parts[chain[-1]].split(th)[1].split(':= by')[0]
    one=h[:h.index('def Jet.')]+''.join(ds.values())
    one+='set_option maxRecDepth 8192 in\nset_option maxHeartbeats 160000000 in -- combined polynomial\n'
    one+=th+stmt+':= by\n'+single_simp(data)
    co=', '.join('Jet.'+n for n in ds if n.startswith('co'))
    one+='  linear_combination (norm := (simp only ['+co+']; ring1)) ('+' + '.join('z.'+n for n in cuts)+') * h.unit\n\nend\n\nend QS.RankTransverse.V\n'
    return variants(parts,['QS.RankTransverse.V.Flow.val_'+target],one)


def slices(k):
    """Only the main Trim conclusion. All component bounds for later
    consumers are excluded from both arms."""
    s=src('QS.Proofs.TransverseEndSlice'+k)
    eqpat=r'set_option maxRecDepth 16384 in\nset_option maxHeartbeats [^\n]+\ntheorem eq_terms\w+ :\n    .+?\n  simp only \[(.*?)\]\n  (.*?)\n\n'
    eqs=re.findall(eqpat,s,flags=re.S)
    assert eqs and len(eqs)==s.count('theorem eq_terms')
    # No use of a same-file bound in main. The generated prefix of main
    # bounds the input and writes it as a sum of the retained products.
    s=re.sub(r'set_option maxHeartbeats [^\n]+\ntheorem boundpiece\w+ :\n.*?\n\n','',s,flags=re.S)
    m=re.search(r'  simp only \[d.eq_terms[^\n]*\]\n  all_goals ring\n',s)
    assert m and 'theorem boundpiece' not in s[:m.end()]
    tail='\nend Survey\n\nend\n\nend QS.RankTransverse.V\n'
    split=heart(s[:m.end()]+tail,240000000)
    co=[]
    data=[]
    for names,t in eqs:
        data+=names.split(',')
        if t!='all_goals ring':
            assert t.startswith('linear_combination (') and t.endswith(')*d.data.flow.unit')
            co.append(t[len('linear_combination '):-len('*d.data.flow.unit')])
    one=re.sub(eqpat,'',s[:m.start()],flags=re.S)+single_simp(data)
    one+='  linear_combination ('+' + '.join(co)+') * d.data.flow.unit\n' if co else '  all_goals ring\n'
    one=heart(one+tail,240000000)
    assert 'eq_terms' not in one
    return pair(split,one,['QS.RankTransverse.V.Survey.main'+k])
