"""The remaining profile and row partitions in the generated 13 and 14 identities.
All transformations are checked by Lean on the original final statements.
"""
import re
from cases import src,rename,joined
from other import heart,simp_lists,single_simp,pair
from pilot import match
cap=240000000
ns='QS.RankTransverse.V.'
prefix='QS.Proofs.TransverseInv'
opts='set_option maxRecDepth 32768 in\nset_option maxHeartbeats 240000000 in -- whole polynomial\n'


def weights(r):
    s=heart(src('QS.Proofs.MixedArcWeight'+r.upper()),cap)
    pat=r'-- The proof compares the two weights[^\n]*\nset_option [^\n]*\nprivate theorem (r\d+_\d+)_wt :.*?  have hsum := (.*?)\n  unfold Data\.\1\n  apply hsum.congr\n  ring\n\n'
    parts=dict(re.findall(pat,s,re.S))
    assert len(parts)==s.count("private theorem")>1
    t=re.sub(pat,'',s,flags=re.S)
    for name,x in parts.items():
        old='h.'+name+'_wt c '+('(f := f)' if r=='r31' else 'hf')
        assert t.count(old)==1
        t=t.replace(old,'('+x+')')
    t=t.replace('  unfold Data.'+r+'\n','  unfold Data.'+r+' '+' '.join('Data.'+n for n in parts)+'\n')
    t=t.replace('theorem '+r+'_part :','set_option maxRecDepth 32768 in\ntheorem '+r+'_part :')
    return pair(s,t,['QS.RankMixed.MixedArc.WeightedInputs.'+r+'_part'])[::-1]


def grab(s,pat):
    """Drop the indicated intermediate lemmas together with enclosing options."""
    rx=r'^(?:set_option [^\n]+ in[^\n]*\n)*(theorem (?:'+pat+r')\b.*?\n)\n'
    parts=re.findall(rx,s,re.S|re.M)
    return re.sub(rx,'',s,flags=re.S|re.M),parts


def edit(s,name,pr):
    key='theorem '+name+' '
    start=s.index(key)
    stop=s.index('\n\n',start)
    header=s[start:s.index(':= by',start)+5]
    return s[:start]+opts+header+'\n'+pr.rstrip()+s[stop:]


def n():
    s=heart(src(prefix+'N'),cap)
    t,parts=grab(s,r'Flow\.identity_Ng[0-3]')
    assert len(parts)==4
    sx=simp_lists(t[t.index('theorem Flow.identity_N '):])
    assert len(sx)==1
    rules=[v for v in sx[0] if not v.startswith('← h.')]
    co=[]
    for p in parts:
        r,c=simp_lists(p)
        rules.extend(r)
        co.extend(c)
    pr=single_simp(rules)
    pr+='  linear_combination (norm := (simp only ['+', '.join(co)+']; ring1)) (z.coNg0 + z.coNg1 + z.coNg2 + z.coNg3) * h.unit'
    one=edit(t,'Flow.identity_N',pr)
    return pair(s,one,[ns+'Flow.identity_N'])[::-1]


def group(k,pat):
    last=k+'N'+('1' if k=='Weight' else '')
    ps={prefix+f'{k}Ng{i}':heart(src(prefix+f'{k}Ng{i}'),cap) for i in range(4)}
    ps[prefix+last]=heart(src(prefix+last),cap)
    split=rename(ps)
    s=joined(split.values())
    t,parts=grab(s,pat)
    return split,t,parts


def weightN():
    split,t,parts=group('Weight',r'Jet\.weightNg[0-3]_eq')
    assert len(parts)==4
    rules=['weightN1','Jet.N']
    for p in parts:
        rules+=simp_lists(p)[0]
    one=edit(t,'Jet.weightN1_eq',single_simp(rules)+'  ring')
    return match(split,one,[ns+'Jet.weightN1_eq',ns+'map_weightN1'])


def scaleN():
    split,t,parts=group('Scale',r'AtPole\.(?:hom|val)_Ng[0-3]')
    assert len(parts)==8
    # The same rescaling identity, once for the entire polynomial. Apply all the
    # original jet substitution equations in the original order.
    hs=['Jet.N']
    zs=[[],[],[]]
    co=[]
    for p in parts:
        rows=simp_lists(p)
        if 'AtPole.hom_' in p:
            hs+=rows[0]
        else:
            assert rows[-1][0]=='Jet.params' and rows[-2][0].startswith('poleN')
            co+=rows[-1]
            for i,r in enumerate(rows[:-2]):
                zs[i]+=r
    expr=' + '.join(f'Jet.wtNg{i} z E A' for i in range(4))
    pr=f'  have hx : {expr} = E ^ 7 * z.N := by\n    rw [← h.a]\n  '+single_simp(hs)+'    ring\n'
    for r in zs:
        pr+=single_simp(r).rstrip()+' at hx\n'
    goal=[v for v in simp_lists(t[t.index('theorem AtPole.val_N '):])[-1] if not v.startswith('poleNg')]
    pr+=single_simp(goal)
    fix=' + '.join(f'coefNg{i}fix z.params E A B' for i in range(4))
    pr+='  linear_combination (norm := (simp only ['+', '.join(dict.fromkeys(co))+']; ring1)) (960) * hx + ('+fix+') * h.unit'
    one=edit(t,'AtPole.val_N',pr)
    return match(split,one,[ns+'AtPole.val_N'])


def signedN():
    split,t,parts=group('Signed',r'Signed\.(?:hom|top)_Ng[0-3](?:u\d)?')
    hom=[p for p in parts if '.hom_' in p]
    top=[p for p in parts if 'linear_combination' in p]
    assert len(hom)==4 and len(top)==11 and not re.search('theorem Signed.(?:hom|top)_Ng',t), (len(hom),len(top),len(parts))
    def pre(p):
        return p[p.index('  intro f'):p.index('  simp only [signedTop')]
    hp=pre(hom[0])+single_simp(['signedTopN','signedBaseN','Jet.N']+sum([simp_lists(p)[-1] for p in hom],[]))+'  ring'
    one=edit(t,'Signed.hom_N',hp)
    rules=['signedTopN','signedFrontN']+[a+'Ng'+str(i) for a in ['signedTop','signedFront'] for i in range(4)]
    co=[]
    cofactors=[]
    for p in top:
        r,c=simp_lists(p)
        rules+=r
        co+=c
        cofactors.append(re.search(r'; ring1\)\) (.*) \* j',p)[1])
    tp=pre(top[0])+single_simp(rules)+'  linear_combination (norm := (simp only ['
    tp+=', '.join(co)+']; ring1)) ('+' + '.join(cofactors)+') * j'
    one=edit(one,'Signed.top_N',tp)
    return match(split,one,[ns+'Signed.'+f+'_N' for f in ('hom','top','val')])


def tests():
    return {**{r:weights(r) for r in ('r31','r42','r43')},
            'weightN':weightN(),'signedN':signedN(),'scaleN':scaleN(),'correctN':n()}
