"""Lay out long equations on multiple lines. Only TeX spacing and alignment may change.
Apply to the public pages before the first layout pass."""
from measure import *
def unchanged(s):
    # Preserve the order and spelling of all mathematical symbols.
    no_env=re.sub(r'\\(?:begin|end)\{(?:aligned|gathered)\}', '',s)
    return re.sub(r'\s|\\q?quad\b(?:\{\})?|&|\\\\','',no_env)
def layout(n,s):
    gather=r'\begin{gathered}'
    align=r'\begin{aligned}'
    endg=r'\end{gathered}'
    enda=r'\end{aligned}'
    def split_at(*places):
        nonlocal s
        chunks=[]
        for mark in places:
            where=s.index(mark)
            part=s[:where].rstrip()
            chunks.append(re.sub(r'\\q?quad$','',part))
            s=s[where:]
        return chunks+[s.strip()]
    def rows(marks,aligned=False):
        chunks=split_at(*marks)
        if aligned:chunks=[chunk.replace('=','&=',1) for chunk in chunks]
        return '\n'.join([align if aligned else gather,' '+('\\\\\n '.join(chunks)),enda if aligned else endg])
    breaks={
       'PROOF:106':[r'\mathbf B\cdot K'],
       'PROOF:219':[r'\tau='],
       'ActiveClockField:111':['(a_{22}'],
       'AngularRigidity:128':[r'\Gamma='],
       'CoreActionExtension:58':['X(v,z)=X(w,y)'],
       'FamilyTranslation:37':[r'D\Phi_v'],
       'IsodynamicJoinInputs:74':[r'D_\epsilon=','F_'],
       'ParticularAlgebraicity:31':['p_d='],
       'PressureRows:68':['S_*='],
       'QuasisymmetricMarking:48':['J='],
       'RadialTransport:73':['(Da_'],
       'RankOneDisk:61':['a(H)q='],
       'RegularAngularAction:53':[r'D\Phi_v'],
       'Rigidity:211':[r'\Gamma='],
       'ZeroHessianMoments:88':['(p_0'],
       'ZeroHessianRotation:57':['A(t)'],
    }
    equations={
       'RadialTransport:25':[r'G_\psi+\omega I_\psi=',r'(G+\omega I)_\psi='],
       'RankOneDisk:88':['H_3=','H_m='],
       'RankOneDisk:156':[r'\Delta n=',r'\Delta v='],
       'PressureRows:77':['h_4=','h_6='],
    }
    if n in breaks:return rows(breaks[n])
    if n in equations:return rows(equations[n],True)
    if n=='BinormalMixedRigidity:63':
        return align+'\n '+s.replace('=','&=',1).replace('\n       +4',r'\\'+'\n '+r'&\qquad{}+4')+'\n'+enda
    if n=='ConicFifthSlots:39':
        return s.replace('\n     -4A',r'\\'+'\n  '+r'&\quad{}-4A')
    if n=='IsodynamicJoinTests:39':
        return r'''\begin{aligned}
 k&=N\cdot DT[T], & q&=N\cdot DT[N],& t&=T\rho/\rho,\\
 z&=N\rho/\rho, & g&=Tb/b, & m&=X\omega-\ell k\omega,\\
 \beta&=k-\eta z,& H&=\rho(g-\eta t),& B_0&=-\rho^{-2},\\
 c_0&=-\ell,& f&=-\ell(1+\eta),& p_d&=-2\omega z,\\
 p_u&=2\eta t,& j_d&=\ell q,& j_u&=XL+\ell k L .
\end{aligned}'''
    if n=='IsodynamicJoinTests:52':
        return r'''\begin{aligned}
 J&=(-b\rho)\beta f,& \gamma&=A_* H c_0,\\
 \Delta&=\beta J-\gamma^2 B_0,& I'&=(-\ell\rho)B_0,\\
 M_0&=(-b\rho)(-m-j_uB_0),& V_1&=B_0 j_u+p_d f-m,\\
 C&=B_0 j_d-T(c_0 B_0)+p_u c_0 B_0,\\
 C_y&=-T(f B_0)-(Tf+f p_u)B_0,& C_e&=M_0 c_0-(f p_d+m)-m .
\end{aligned}'''
    return s
if __name__=='__main__':
    data={}
    changed=0
    for p,n,s in formulas():
        new=layout(f'{p.stem}:{n}',s)
        assert unchanged(s)==unchanged(new),(p,n,s,new)
        if s!=new:
            changed+=1
            prev=data.get(p,(ROOT/p).read_text())
            assert prev.count(s)==1,(p,n)
            data[p]=prev.replace(s,new)
    print(f'{changed} displays in {len(data)} files, identical math after removing TeX layout commands and whitespace.')
    for p,v in data.items():
        (ROOT/p).write_text(v)
