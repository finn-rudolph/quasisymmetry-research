"""Generate scratch-only direct application proofs, conditional on the trial checks.
Use the cached launch imports. The six old basis transfers and the quintic
transfers are on the same polynomial literals as the revised branch.
"""
from pathlib import Path
src = Path('swarm/X254/DirectProofs.lean').read_text()
s = src.replace('import Mathlib.Tactic.Ring', '''import Mathlib.Tactic.Ring
import QS.Proofs.QuarticRigidityHalfLast
import QS.Proofs.QuarticRigidityFullLast
import QS.Proofs.QuarticRigidityBounded''')
s += '''
namespace QS.Quartic.Tables
open QS.Cert PressureInput

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

theorem c32_direct_val (h : FixedK d J k) (l : ℝ) (hl : l ∈ J)
    (hc : finalCheck 64 64 jc32 24 0 0 2
      (terminalO 3 (jetIns 3) (shapeO 3 (jetIns 3) 3) 3) = true) :
    val (coords d (jets d)) l jc32 = 24 * Pressure.C d 3 2 l := by
  have hi := jet_ins_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards l hl
  have hv := finalCheck_sound (rep_row hi (by decide) le_rfl (by decide)) hc (by decide) hl hg.1 hg.2
  rw [hv, mono_zero]
  change ((24 : ℤ) : ℝ) * 1 * Pressure.C d 3 2 l = _
  push_cast
  ring

theorem direct_vanish (h : FixedK d J k) (l : ℝ) (hl : l ∈ J)
    (h₃ : finalCheck 64 64 bq3 24 (2 * 256 ^ 0 + 2 * 256 ^ 2) 2 0
      (terminalO 3 (jetIns 3) (shapeO 3 (jetIns 3) 3) 3) = true)
    (h₄ : finalCheck 64 64 bq4 180 (4 * 256 ^ 2) 3 0
      (terminalO 4 deepIns (advT 4 deepIns 4 bounded) 4) = true) :
    val (coords d (jets d)) l bq3 = 0 ∧ val (deep d) l bq4 = 0 := by
  have hi := jet_ins_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards l hl
  have ha := finalCheck_sound (rep_row hi (by decide) le_rfl (by decide)) h₃ (by decide) hl hg.1 hg.2
  have hd := (deep_env h).guards l hl
  have hb := finalCheck_sound (bounded_row h) h₄ (by decide) hl hd.1 hd.2
  have h3 : Pressure.C d 3 0 l = 0 := (mul_eq_zero.mp (h.rows.1.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  have h4 : Pressure.C d 4 0 l = 0 := (mul_eq_zero.mp (h.rows.2 l hl).2.2).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  change (Pressure.terminal d (Pressure.shape d 3) 3).coeff (key 2 0) l = 0 at h3
  change (Pressure.terminal d (Pressure.shape d 4) 4).coeff (key 3 0) l = 0 at h4
  simp only [ha,hb,h3,h4,mul_zero,and_self]
end QS.Quartic.Tables

#print axioms QS.Quartic.Tables.c32_direct_val
#print axioms QS.Quartic.Tables.direct_vanish
'''
for a, speed in [(1,'Full'),(2,'Half')]:
    ns = 'QS.Quartic.Ellipse.'+speed
    s += f'''
namespace {ns}
open QS.Cert PressureInput Tables

variable {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}
'''
    for side, labels in [('Lower',['Q2','C32','Q3','C42','C43','Q4']),
                         ('Last',['C52','C53','C54','Q5'] if a==1 else ['C52'])]:
        checks = []
        proofs = []
        steps = []
        for m,num in enumerate(['two','three','four','five'],2):
            used = [key for key in labels if int(key[1])==m]
            if not used: continue
            inp = f'input {a} {m}' if m<5 else f'fifth {a}'
            arg = f'(input_ok h (n := {m}) (by decide) (by decide))' if m<5 else '(fifth_ok h)'
            if m==5:
                steps.append('  have hb := rep_bf (fifth_ok h) (four_ok h) le_rfl (by decide) (by decide)')
                steps.append('  have ht := rep_terminal (fifth_ok h) (hb.mono (by decide)) le_rfl (by decide)')
            if m<5 or a==1:
                steps.append(f'  have t{m} := rep_terminal {arg} (({num}_ok h).mono (by decide)) le_rfl (by decide)')
            for key in used:
                i = 0 if key[0]=='Q' else int(key[2])
                before = m==5 and i>0
                L = (5 if m==4 else (48 if a==2 else (12 if key=='C54' else 6)) if m==5 else 1)
                scale = 2160*L*(a*(m-1) if i==0 else 1)
                shape = f'bfO 5 (fifth {a}) 5 (four {a})' if before else f'{num} {a}'
                checks.append(f'    (h{key} : finalCheck 64 64 jet{key} {scale} {0 if i else 65536} {m-1-i} {i}\n'
                              f'      (terminalO {m} ({inp}) ({shape}) {m}) = true)')
                which = f'c_before (i := {i})' if before else (f'c_direct (i := {i})' if i else 'q_direct')
                args = '(by decide) '* (3 if before else 2)
                proofs.append(f'{which} (L := {L}) h {args}{"ht" if before else "t"+str(m)} h{key} transfer{key}')
        s += f'\ntheorem trial{side} (hc : ConicInput d J {a} A ω l₀)\n'+'\n'.join(checks)
        s += f' :\n    Raw{speed}.{side} d J A ω := by\n'
        s += f'  have h : ConicInput d J (↑({a} : ℕ)) A ω l₀ := by simpa using hc\n'
        s += '\n'.join(steps)+'\n  exact ⟨'+',\n    '.join(proofs)+'⟩\n\n'
        s += f'#print axioms trial{side}\n'
    s += f'end {ns}\n'
Path('lean-pressure/scratch/DirectUse.lean').write_text(s)
