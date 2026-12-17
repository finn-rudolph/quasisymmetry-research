"""Collapse intermediate tables between the Euler correction and beforeFree.
One direct reduction per correction, using X209's existing rep_beforeP lemma.
"""
from cases import prefix,q,external
from pilot import walk,match


def outputs(mode,link=False):
    bound=mode=="Bound"
    fifth=mode=="Full"
    n,p,z=(5,'','(fifth 1)') if fifth else (4,'b','(jetIns 4)') if bound else (4,'','(input 2 4)')
    start=mode+('Top5' if fifth else 'Euler' if bound else 'Pv')
    finish=mode+('Before5' if fifth else 'Jac')
    ns='QS.Quartic.'+('Tables' if bound else 'Ellipse.'+mode)
    scope=f'namespace {ns}\nopen QS.Cert PressureInput'+('' if bound else ' Tables')+'\nnoncomputable section\n'
    tail=f'\nend\nend {ns}\n'
    srcs=walk(prefix+finish,lambda k:k.startswith(prefix+mode) and k!=prefix+start)
    assert prefix+start in external(srcs)
    x=p+'x'+str(n-1)
    a,b,t,y,goal=[p+s+str(n) for s in ('a','b','t','y','bf')]
    first=q(mode+('NormalPart0' if fifth else 'LongPart0' if bound else 'Long'))
    last=q(mode+('BinormalPart0' if fifth else 'Jac'))
    def literal(src,name):
        i=src.index('def '+name+'_')
        j=src.index('\n',src.index('def '+name+' : OTab :=',i))
        return src[i:j]+'\n'
    ab=literal(first,a)+literal(last,b)
    assert 'theorem' not in ab
    defs=ab+f'def {goal} : TTab := ⟨addO {x}.N {a}, subO {x}.L {b}, subO {x}.T {t}⟩\n'
    L=f'⟨{x}.N,{x}.L,subO {x}.T {t}⟩'
    Z=f'⟨addO {x}.N {a},{x}.L,subO {x}.T {t}⟩'
    eq1=f'eqvO (mulO B {z}.k2i (hcO {n} (lonP {n} {z} {L}))) {a} = true'
    eq2=f'eqvO (mulO B {z}.k (intVO (Nat.factorial {n}) (hcO ({n}-1) (jacP ({n}-1) {z} {Z})))) {b} = true'
    def check(key,pred):
        if link:
            return f'variable ({key} : {pred})\ninclude {key}\n'
        return f'''
set_option maxRecDepth 1000000 in
set_option maxHeartbeats 240000000 in -- all derivatives and minors of this component at once
theorem {key} : {pred} := by
  decide +kernel
'''
    imports=f'module\npublic import {prefix+start}\npublic import QS.Lib.QuarticRigidityPlain\n'
    target='before_rep' if fifth else 'benchBefore'
    if fifth:
        imports+='public import QS.Proofs.QuarticRigidityDisplacement\n'
        orig=q(finish)
        statement=orig[orig.index('theorem before_rep'):orig.index('  have hi := fifth_ok')]
        use='(fifth_ok h) (stage4 h).shape (by decide) (by decide) (t5_rep h)'
    else:
        statement=f'''
theorem benchBefore {{x : ℕ → ℝ → ℝ}} {{J : Set ℝ}} {{d : PressureData}}
    (hi : InsOk x J d 4 {z}) (hx : RepT x J B (Pressure.shape d 3) {x})
    (htt : Rep x J B (Pressure.scalar (1 / ((4 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 3)) 4) {t}) :
    RepT x J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) {goal} := by
'''
        s=q('Bounded' if bound else 'HalfLower')
        block=s[s.index('  have ha : GoodA'):s.index('  have hh : RepT' if bound else '  have hx : RepT')]
        block=block.replace('(coords d (jets d))','x').replace('(vars d A ω)','x')
        added=scope+statement+'  have hg := hi.env.guards\n'+block+'  exact rep_beforeAB hx htt ha hb\n'+tail
        if link:
            srcs={'Bench0':f'module\npublic import {prefix+finish}\npublic section\n'}
        srcs[list(srcs)[-1]]+='\n'+added.replace('namespace','public section\nnamespace',1)
        use='hi hx (by decide) (by decide) htt'
    if link:
        # Reuse only table names and the two reduction statements in the smoke test.
        imports=f'module\npublic import {prefix+finish}\n'
        defs=''
        if fifth:
            srcs={}
            statement=statement.replace('theorem before_rep','theorem benchFifth')
            target='benchFifth'
    scope+='-- As in FullBefore5, terms in coefficients are large.\nset_option maxRecDepth 65536\n'
    direct=imports+'\n@[expose] public section\n'+scope+defs+check('benchA',eq1)+check('benchB',eq2)
    direct+=statement+f'  exact rep_beforeP {use} benchA benchB\n'+tail
    rs=[ns+'.'+target]
    if not srcs: return [('one',{'Bench0':direct},{'Bench0':rs})]
    return match(srcs,direct,rs)


def clipped(link=False):
    """Maintain the original Jacobian input through the degree required by Xl.
    The two partial derivatives Xu, Xv still use the full degree-four shape.
    """
    one,split=outputs("Bound",link)
    direct=one[1]["Bench0"]
    tag='jacP (4-1) (jetIns 4) ⟨addO bx3.N ba4,bx3.L,subO bx3.T bt4⟩'
    assert direct.count(tag)==1
    direct=direct.replace(tag,'jacOf 3 (jetIns 4) benchZ (xlP 3 (jetIns 4) (clip 3 benchZ))')
    direct=direct.replace("public import QS.Lib.QuarticRigidityPlain",
                          "public import QS.Lib.QuarticRigidityJacobian")
    pos=direct.index('variable (benchA' if link else 'set_option maxRecDepth 1000000')
    direct=direct[:pos]+'''def benchY : TTab := ⟨bx3.N, bx3.L, subO bx3.T bt4⟩
def benchZ : TTab := ⟨addO bx3.N ba4, bx3.L, subO bx3.T bt4⟩

'''+direct[pos:]
    pr='''  have ha : GoodA x J d 4 benchY ba4 := by
    intro X hX
    exact rep_eqv hi.env.guards (rep_mul (hi.k2i B)
      (rep_hc (n' := B) (rep_lonP hi (hX.mono (by decide))) le_rfl)) benchA
  have hb : GoodB x J d 4 benchZ bb4 := by
    intro X hX
    have hk := hi.mono (k := 3) (by decide) (by decide)
    have hd := rep_xlP hk (rep_clip (hX.mono (by decide)))
    have hy := hX.mono (m := 3+1) (by decide)
    have he : Rep x J 3 (Pressure.jacResidual d X)
        (jacOf 3 (jetIns 4) benchZ (xlP 3 (jetIns 4) (clip 3 benchZ))) :=
      rep_sub (rep_detP (rep_Xu hy) (rep_Xv hy) hd) hk.density
    exact rep_eqv hi.env.guards (rep_mul (hi.k B) (rep_intV (n := 63)
      (rep_hc he le_rfl))) benchB
  exact rep_beforeAB hx htt ha hb'''
    k='  exact rep_beforeP hi hx (by decide) (by decide) htt benchA benchB'
    assert direct.count(k)==1
    one[1]["Bench0"]=direct.replace(k,pr)
    return [one] if link else [one,split]
