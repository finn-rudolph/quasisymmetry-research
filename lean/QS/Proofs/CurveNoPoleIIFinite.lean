module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Proofs.CurveNoPoleIIReplayCheck0
public import QS.Proofs.CurveNoPoleIIReplayCheck1
public import QS.Proofs.CurveNoPoleIIReplayCheck2
public import QS.Proofs.CurveNoPoleIIReplayCheck3
public import QS.Proofs.CurveNoPoleIIReplayCheck4
public import QS.Proofs.CurveNoPoleIIReplayCheck5
public import QS.Proofs.CurveNoPoleIIReplayCheck6
public import QS.Proofs.CurveNoPoleIIReplayCheck7
public import QS.Proofs.CurveNoPoleIIReplayCheck8
public import QS.Proofs.CurveNoPoleIIReplayCheck9
public import QS.Proofs.CurveNoPoleIIReplayCheck10
public import QS.Proofs.CurveNoPoleIIReplayCheck11
public import QS.Proofs.CurveNoPoleIIReplayCheck12
public import QS.Proofs.CurveNoPoleIIReplayCheck13
public import QS.Proofs.CurveNoPoleIIReplayCheck14
public import QS.Proofs.CurveNoPoleIIReplayCheck15
public import QS.Proofs.CurveNoPoleIIReplayCheck16
public import QS.Proofs.CurveNoPoleIIReplayCheck17
public import QS.Proofs.CurveNoPoleIIReplayCheck18
public import QS.Proofs.CurveNoPoleIIReplayCheck19
public import QS.Proofs.CurveNoPoleIIReplayCheck20
public import QS.Proofs.CurveNoPoleIIReplayCheck21
public import QS.Proofs.CurveNoPoleIIReplayCheck22
public import QS.Proofs.CurveNoPoleIIReplayCheck23
public import QS.Proofs.CurveNoPoleIIReplayCheck24
public import QS.Proofs.CurveNoPoleIIReplayCheck25
public import QS.Proofs.CurveNoPoleIIReplayCheck26
public import QS.Proofs.CurveNoPoleIIReplayCheck27
public import QS.Proofs.CurveNoPoleIIReplayCheck28
public import QS.Proofs.CurveNoPoleIIReplayCheck29
public import QS.Proofs.CurveNoPoleIIReplayCheck30
public import QS.Proofs.CurveNoPoleIIReplayCheck31
public import QS.Proofs.CurveNoPoleIIReplayCheck32
public import QS.Proofs.CurveNoPoleIIReplayCheck33
public import QS.Proofs.CurveNoPoleIIReplayCheck34
public import QS.Proofs.CurveNoPoleIIReplayCheck35
public import QS.Proofs.CurveNoPoleIIReplaySeedDa
public import QS.Proofs.CurveNoPoleIIReplaySeedDv
public import QS.Proofs.CurveNoPoleIIReplaySeedDe
public import QS.Proofs.CurveNoPoleIIReplaySeedR0
public import QS.Proofs.CurveNoPoleIIReplaySeedR1
public import QS.Proofs.CurveNoPoleIIReplaySeedR2
public import QS.Proofs.CurveNoPoleIIReplaySeedR5
public import QS.Proofs.CurveNoPoleIIReplaySeedR7
public import QS.Proofs.CurveNoPoleIIAuxiliary
public import QS.Proofs.CurveNoPoleIIResultR0
public import QS.Proofs.CurveNoPoleIIResultY45
public import QS.Proofs.CurveNoPoleIIResultR1
public import QS.Proofs.CurveNoPoleIIResultRVY3P
public import QS.Proofs.CurveNoPoleIIResultRVY34
public import QS.Proofs.CurveNoPoleIIResultRVY45
public import QS.Proofs.CurveNoPoleIIResultRVzY3P
public import QS.Proofs.CurveNoPoleIIResultRUzY3P
public import QS.Proofs.CurveNoPoleIIResultRVzY34
public import QS.Proofs.CurveNoPoleIIResultRUzY34
public import QS.Proofs.CurveNoPoleIIResultRUY3PY34
public import QS.Proofs.CurveNoPoleIIResultRUY3PY45
public import QS.Proofs.CurveNoPoleIIEnd0
public import QS.Proofs.CurveNoPoleIIEnd1
public import QS.Proofs.CurveNoPoleIIEnd2

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- The flattened replay retains the previously verified equations used on each branch.
set_option maxRecDepth 8000 in
-- Assemble the certified implications on the three branches.
set_option maxHeartbeats 8000000 in
theorem finite {x : ℕ → ℂ} (h : Initial x) : False := by
  let y := normalized weights x
  obtain ⟨_,hc,_,hdl⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  have z0 : eval y p0 = 0 := seed0 h hc
  have z1 : eval y p1 = 0 := seed1 h hc
  have z2 : eval y p2 = 0 := seed2 h hc
  have z3 : eval y p3 = 0 := seed3 h hc
  have z4 : eval y p4 = 0 := seed4 h hc
  have z7 : eval y p5 = 0 := seed7 h hc
  have z8 : eval y p6 = 0 := seed8 h hc
  have z9 : eval y p7 = 0 := seed9 h hc
  have z10 : eval y p8 = 0 := seed10 h hc
  have z11 : eval y p9 = 0 := seed11 h hc
  have z13 : eval y p10 = 0 := seed13 h hc
  have z14 : eval y p11 = 0 := seed14 h hc
  have z15 : eval y p12 = 0 := seed15 h hc
  have z16 : eval y p13 = 0 := seed16 h hc
  have z17 : eval y p14 = 0 := seed17 h hc
  have z19 : eval y p15 = 0 := seed19 h hc
  have z20 : eval y p16 = 0 := seed20 h hc
  have z21 : eval y p17 = 0 := seed21 h hc
  have z22 : eval y p18 = 0 := seed22 h hc
  have z23 : eval y p19 = 0 := seed23 h hc
  have z24 : eval y p20 = 0 := seed24 h hc
  have z25 : eval y p21 = 0 := seed25 h hc
  have z26 : eval y p22 = 0 := seed26 h hc
  have z27 : eval y p23 = 0 := seed27 h hc
  have z28 : eval y p24 = 0 := seed28 h hc
  have z29 : eval y p25 = 0 := seed29 h hc
  have z30 : eval y p26 = 0 := seed30 h hc
  have z31 : eval y p27 = 0 := seed31 h hc
  have z32 : eval y p28 = 0 := seed32 h hc
  have z34 : eval y p29 = 0 := seed34 h hc
  have z35 : eval y p30 = 0 := auxiliary35 h
  have z36 : eval y p31 = 0 := auxiliary36 h
  have z37 : eval y p32 = 0 := consequence2 y relation37 (unitTerm y (2) (by decide +kernel)) z1 z35
  have z38 : eval y p36 = 0 := consequence2 y relation38 (unitTerm y (1) (by decide +kernel)) z2 z35
  have z39 : eval y p39 = 0 := consequence2 y relation39 (unitTerm y (1) (by decide +kernel)) z3 z35
  have z40 : eval y p41 = 0 := consequence2 y relation40 (unitTerm y (1) (by decide +kernel)) z4 z35
  have z43 : eval y p43 = 0 := consequence2 y relation43 (unitTerm y (1) (by decide +kernel)) z7 z35
  have z44 : eval y p45 = 0 := consequence2 y relation44 (unitTerm y (1) (by decide +kernel)) z8 z35
  have z45 : eval y p47 = 0 := consequence2 y relation45 (unitTerm y (1) (by decide +kernel)) z9 z35
  have z46 : eval y p49 = 0 := consequence2 y relation46 (unitTerm y (1) (by decide +kernel)) z10 z35
  have z47 : eval y p51 = 0 := consequence2 y relation47 (unitTerm y (1) (by decide +kernel)) z11 z35
  have z49 : eval y p53 = 0 := consequence2 y relation49 (unitTerm y (1) (by decide +kernel)) z13 z35
  have z50 : eval y p55 = 0 := consequence2 y relation50 (unitTerm y (1) (by decide +kernel)) z14 z35
  have z51 : eval y p57 = 0 := consequence2 y relation51 (unitTerm y (1) (by decide +kernel)) z15 z35
  have z52 : eval y p59 = 0 := consequence2 y relation52 (unitTerm y (1) (by decide +kernel)) z16 z35
  have z53 : eval y p61 = 0 := consequence2 y relation53 (unitTerm y (1) (by decide +kernel)) z17 z35
  have z55 : eval y p63 = 0 := consequence2 y relation55 (unitTerm y (1) (by decide +kernel)) z19 z35
  have z56 : eval y p65 = 0 := consequence2 y relation56 (unitTerm y (1) (by decide +kernel)) z20 z35
  have z57 : eval y p67 = 0 := consequence2 y relation57 (unitTerm y (2) (by decide +kernel)) z21 z35
  have z58 : eval y p69 = 0 := consequence2 y relation58 (unitTerm y (1) (by decide +kernel)) z22 z35
  have z59 : eval y p71 = 0 := consequence2 y relation59 (unitTerm y (1) (by decide +kernel)) z23 z35
  have z60 : eval y p73 = 0 := consequence2 y relation60 (unitTerm y (1) (by decide +kernel)) z24 z35
  have z61 : eval y p75 = 0 := consequence2 y relation61 (unitTerm y (1) (by decide +kernel)) z25 z35
  have z62 : eval y p77 = 0 := consequence2 y relation62 (unitTerm y (1) (by decide +kernel)) z26 z35
  have z63 : eval y p79 = 0 := consequence2 y relation63 (unitTerm y (1) (by decide +kernel)) z27 z35
  have z64 : eval y p81 = 0 := consequence2 y relation64 (unitTerm y (1) (by decide +kernel)) z28 z35
  have z65 : eval y p83 = 0 := consequence2 y relation65 (unitTerm y (1) (by decide +kernel)) z29 z35
  have z66 : eval y p85 = 0 := consequence2 y relation66 (unitTerm y (1) (by decide +kernel)) z30 z35
  have z67 : eval y p87 = 0 := consequence2 y relation67 (unitTerm y (1) (by decide +kernel)) z31 z35
  have z68 : eval y p89 = 0 := consequence2 y relation68 (unitTerm y (2) (by decide +kernel)) z32 z35
  have z70 : eval y p91 = 0 := consequence2 y relation70 (unitTerm y (1) (by decide +kernel)) z34 z35
  have z71 : eval y p93 = 0 := consequence2 y relation71 (unitTerm y (1) (by decide +kernel)) z0 z36
  have z72 : eval y p94 = 0 := consequence2 y relation72 (unitTerm y (2) (by decide +kernel)) z43 z36
  have z73 : eval y p96 = 0 := consequence2 y relation73 (unitTerm y (1) (by decide +kernel)) z44 z36
  have z74 : eval y p98 = 0 := consequence2 y relation74 (unitTerm y (1) (by decide +kernel)) z45 z36
  have z75 : eval y p100 = 0 := consequence2 y relation75 (unitTerm y (1) (by decide +kernel)) z46 z36
  have z76 : eval y p102 = 0 := consequence2 y relation76 (unitTerm y (1) (by decide +kernel)) z47 z36
  have z78 : eval y p104 = 0 := consequence2 y relation78 (unitTerm y (2) (by decide +kernel)) z49 z36
  have z79 : eval y p106 = 0 := consequence2 y relation79 (unitTerm y (2) (by decide +kernel)) z50 z36
  have z80 : eval y p108 = 0 := consequence2 y relation80 (unitTerm y (1) (by decide +kernel)) z51 z36
  have z81 : eval y p110 = 0 := consequence2 y relation81 (unitTerm y (2) (by decide +kernel)) z52 z36
  have z82 : eval y p112 = 0 := consequence2 y relation82 (unitTerm y (1) (by decide +kernel)) z53 z36
  have z84 : eval y p114 = 0 := consequence2 y relation84 (unitTerm y (2) (by decide +kernel)) z55 z36
  have z85 : eval y p116 = 0 := consequence2 y relation85 (unitTerm y (1) (by decide +kernel)) z56 z36
  have z86 : eval y p118 = 0 := consequence2 y relation86 (unitTerm y (1) (by decide +kernel)) z57 z36
  have z87 : eval y p120 = 0 := consequence2 y relation87 (unitTerm y (1) (by decide +kernel)) z58 z36
  have z88 : eval y p122 = 0 := consequence2 y relation88 (unitTerm y (1) (by decide +kernel)) z59 z36
  have z89 : eval y p124 = 0 := consequence2 y relation89 (unitTerm y (1) (by decide +kernel)) z60 z36
  have z90 : eval y p126 = 0 := consequence2 y relation90 (unitTerm y (2) (by decide +kernel)) z61 z36
  have z91 : eval y p128 = 0 := consequence2 y relation91 (unitTerm y (1) (by decide +kernel)) z62 z36
  have z92 : eval y p130 = 0 := consequence2 y relation92 (unitTerm y (1) (by decide +kernel)) z63 z36
  have z93 : eval y p132 = 0 := consequence2 y relation93 (unitTerm y (1) (by decide +kernel)) z64 z36
  have z94 : eval y p134 = 0 := consequence2 y relation94 (unitTerm y (2) (by decide +kernel)) z65 z36
  have z95 : eval y p136 = 0 := consequence2 y relation95 (unitTerm y (2) (by decide +kernel)) z66 z36
  have z96 : eval y p138 = 0 := consequence2 y relation96 (unitTerm y (2) (by decide +kernel)) z67 z36
  have z97 : eval y p140 = 0 := consequence2 y relation97 (unitTerm y (1) (by decide +kernel)) z68 z36
  have z99 : eval y p142 = 0 := consequence2 y relation99 (unitTerm y (2) (by decide +kernel)) z70 z36
  have z100 : eval y p144 = 0 := consequence2 y relation100 (unitTerm y (1) (by decide +kernel)) z37 z71
  have z101 : eval y p145 = 0 := consequence2 y relation101 (unitTerm y (1) (by decide +kernel)) z38 z71
  have z102 : eval y p147 = 0 := consequence2 y relation102 (unitTerm y (1) (by decide +kernel)) z39 z71
  have z103 : eval y p149 = 0 := consequence2 y relation103 (unitTerm y (1) (by decide +kernel)) z40 z71
  have z106 : eval y p151 = 0 := consequence2 y relation106 (unitTerm y (1) (by decide +kernel)) z72 z71
  have z107 : eval y p152 = 0 := consequence2 y relation107 (unitTerm y (1) (by decide +kernel)) z73 z71
  have z108 : eval y p154 = 0 := consequence2 y relation108 (unitTerm y (1) (by decide +kernel)) z74 z71
  have z109 : eval y p156 = 0 := consequence2 y relation109 (unitTerm y (1) (by decide +kernel)) z75 z71
  have z110 : eval y p158 = 0 := consequence2 y relation110 (unitTerm y (1) (by decide +kernel)) z76 z71
  have z112 : eval y p160 = 0 := consequence2 y relation112 (unitTerm y (1) (by decide +kernel)) z78 z71
  have z113 : eval y p162 = 0 := consequence2 y relation113 (unitTerm y (1) (by decide +kernel)) z79 z71
  have z114 : eval y p164 = 0 := consequence2 y relation114 (unitTerm y (1) (by decide +kernel)) z80 z71
  have z115 : eval y p166 = 0 := consequence2 y relation115 (unitTerm y (1) (by decide +kernel)) z81 z71
  have z116 : eval y p168 = 0 := consequence2 y relation116 (unitTerm y (1) (by decide +kernel)) z82 z71
  have z118 : eval y p170 = 0 := consequence2 y relation118 (unitTerm y (1) (by decide +kernel)) z84 z71
  have z119 : eval y p172 = 0 := consequence2 y relation119 (unitTerm y (1) (by decide +kernel)) z85 z71
  have z120 : eval y p174 = 0 := consequence2 y relation120 (unitTerm y (1) (by decide +kernel)) z86 z71
  have z121 : eval y p176 = 0 := consequence2 y relation121 (unitTerm y (1) (by decide +kernel)) z87 z71
  have z122 : eval y p178 = 0 := consequence2 y relation122 (unitTerm y (1) (by decide +kernel)) z88 z71
  have z123 : eval y p180 = 0 := consequence2 y relation123 (unitTerm y (1) (by decide +kernel)) z89 z71
  have z124 : eval y p182 = 0 := consequence2 y relation124 (unitTerm y (1) (by decide +kernel)) z90 z71
  have z125 : eval y p184 = 0 := consequence2 y relation125 (unitTerm y (1) (by decide +kernel)) z91 z71
  have z126 : eval y p186 = 0 := consequence2 y relation126 (unitTerm y (1) (by decide +kernel)) z92 z71
  have z127 : eval y p188 = 0 := consequence2 y relation127 (unitTerm y (1) (by decide +kernel)) z93 z71
  have z128 : eval y p190 = 0 := consequence2 y relation128 (unitTerm y (1) (by decide +kernel)) z94 z71
  have z129 : eval y p192 = 0 := consequence2 y relation129 (unitTerm y (1) (by decide +kernel)) z95 z71
  have z130 : eval y p194 = 0 := consequence2 y relation130 (unitTerm y (1) (by decide +kernel)) z96 z71
  have z131 : eval y p196 = 0 := consequence2 y relation131 (unitTerm y (1) (by decide +kernel)) z97 z71
  have z133 : eval y p198 = 0 := consequence2 y relation133 (unitTerm y (1) (by decide +kernel)) z99 z71
  have z134 : eval y p200 = 0 := consequence2 y relation134 (unitTerm y (1) (by decide +kernel)) z107 z106
  have z135 : eval y p201 = 0 := consequence2 y relation135 (unitTerm y (1) (by decide +kernel)) z108 z106
  have z136 : eval y p203 = 0 := consequence2 y relation136 (unitTerm y (1) (by decide +kernel)) z109 z106
  have z137 : eval y p205 = 0 := consequence2 y relation137 (unitTerm y (1) (by decide +kernel)) z110 z106
  have z139 : eval y p207 = 0 := consequence2 y relation139 (unitTerm y (4) (by decide +kernel)) z112 z106
  have z140 : eval y p209 = 0 := consequence2 y relation140 (unitTerm y (1) (by decide +kernel)) z113 z106
  have z141 : eval y p211 = 0 := consequence2 y relation141 (unitTerm y (1) (by decide +kernel)) z114 z106
  have z142 : eval y p213 = 0 := consequence2 y relation142 (unitTerm y (2) (by decide +kernel)) z115 z106
  have z143 : eval y p215 = 0 := consequence2 y relation143 (unitTerm y (1) (by decide +kernel)) z116 z106
  have z145 : eval y p217 = 0 := consequence2 y relation145 (unitTerm y (1) (by decide +kernel)) z118 z106
  have z146 : eval y p219 = 0 := consequence2 y relation146 (unitTerm y (1) (by decide +kernel)) z119 z106
  have z147 : eval y p221 = 0 := consequence2 y relation147 (unitTerm y (1) (by decide +kernel)) z120 z106
  have z148 : eval y p223 = 0 := consequence2 y relation148 (unitTerm y (1) (by decide +kernel)) z121 z106
  have z149 : eval y p225 = 0 := consequence2 y relation149 (unitTerm y (1) (by decide +kernel)) z122 z106
  have z150 : eval y p227 = 0 := consequence2 y relation150 (unitTerm y (1) (by decide +kernel)) z123 z106
  have z151 : eval y p229 = 0 := consequence2 y relation151 (unitTerm y (2) (by decide +kernel)) z124 z106
  have z152 : eval y p231 = 0 := consequence2 y relation152 (unitTerm y (1) (by decide +kernel)) z125 z106
  have z153 : eval y p233 = 0 := consequence2 y relation153 (unitTerm y (1) (by decide +kernel)) z126 z106
  have z154 : eval y p235 = 0 := consequence2 y relation154 (unitTerm y (1) (by decide +kernel)) z127 z106
  have z155 : eval y p237 = 0 := consequence2 y relation155 (unitTerm y (8) (by decide +kernel)) z128 z106
  have z156 : eval y p240 = 0 := consequence2 y relation156 (unitTerm y (1) (by decide +kernel)) z129 z106
  have z157 : eval y p242 = 0 := consequence2 y relation157 (unitTerm y (2) (by decide +kernel)) z130 z106
  have z158 : eval y p244 = 0 := consequence2 y relation158 (unitTerm y (1) (by decide +kernel)) z131 z106
  have z160 : eval y p246 = 0 := consequence2 y relation160 (unitTerm y (4) (by decide +kernel)) z133 z106
  have z161 : eval y p248 = 0 := consequence2 y relation161 (unitTerm y (4) (by decide +kernel)) z102 z139
  have z162 : eval y p250 = 0 := consequence2 y relation162 (unitTerm y (1) (by decide +kernel)) z134 z139
  have z163 : eval y p252 = 0 := consequence2 y relation163 (unitTerm y (1) (by decide +kernel)) z135 z139
  have z164 : eval y p254 = 0 := consequence2 y relation164 (unitTerm y (1) (by decide +kernel)) z136 z139
  have z165 : eval y p256 = 0 := consequence2 y relation165 (unitTerm y (1) (by decide +kernel)) z137 z139
  have z167 : eval y p258 = 0 := consequence2 y relation167 (unitTerm y (1) (by decide +kernel)) z140 z139
  have z168 : eval y p260 = 0 := consequence2 y relation168 (unitTerm y (1) (by decide +kernel)) z141 z139
  have z169 : eval y p262 = 0 := consequence2 y relation169 (unitTerm y (1) (by decide +kernel)) z142 z139
  have z170 : eval y p264 = 0 := consequence2 y relation170 (unitTerm y (1) (by decide +kernel)) z143 z139
  have z172 : eval y p266 = 0 := consequence2 y relation172 (unitTerm y (1) (by decide +kernel)) z145 z139
  have z173 : eval y p267 = 0 := consequence2 y relation173 (unitTerm y (1) (by decide +kernel)) z146 z139
  have z174 : eval y p269 = 0 := consequence2 y relation174 (unitTerm y (1) (by decide +kernel)) z147 z139
  have z175 : eval y p271 = 0 := consequence2 y relation175 (unitTerm y (2) (by decide +kernel)) z148 z139
  have z176 : eval y p273 = 0 := consequence2 y relation176 (unitTerm y (1) (by decide +kernel)) z149 z139
  have z177 : eval y p275 = 0 := consequence2 y relation177 (unitTerm y (1) (by decide +kernel)) z150 z139
  have z178 : eval y p277 = 0 := consequence2 y relation178 (unitTerm y (1) (by decide +kernel)) z151 z139
  have z179 : eval y p279 = 0 := consequence2 y relation179 (unitTerm y (1) (by decide +kernel)) z152 z139
  have z180 : eval y p281 = 0 := consequence2 y relation180 (unitTerm y (1) (by decide +kernel)) z153 z139
  have z181 : eval y p283 = 0 := consequence2 y relation181 (unitTerm y (1) (by decide +kernel)) z154 z139
  have z182 : eval y p285 = 0 := consequence2 y relation182 (unitTerm y (1) (by decide +kernel)) z155 z139
  have z183 : eval y p287 = 0 := consequence2 y relation183 (unitTerm y (1) (by decide +kernel)) z156 z139
  have z184 : eval y p289 = 0 := consequence2 y relation184 (unitTerm y (1) (by decide +kernel)) z157 z139
  have z185 : eval y p291 = 0 := consequence2 y relation185 (unitTerm y (1) (by decide +kernel)) z158 z139
  have z187 : eval y p293 = 0 := consequence2 y relation187 (unitTerm y (1) (by decide +kernel)) z160 z139
  have z189 : eval y p295 = 0 := consequence2 y relation189 (unitTerm y (2) (by decide +kernel)) z170 z165
  have z191 : eval y p297 = 0 := consequence2 y relation191 (unitTerm y (1) (by decide +kernel)) z176 z165
  have z192 : eval y p299 = 0 := consequence2 y relation192 (unitTerm y (2) (by decide +kernel)) z179 z165
  have z193 : eval y p301 = 0 := consequence2 y relation193 (unitTerm y (2) (by decide +kernel)) z181 z165
  have z194 : eval y p303 = 0 := consequence2 y relation194 (unitTerm y (2) (by decide +kernel)) z185 z165
  have z195 : eval y p305 = 0 := consequence2 y relation195 (unitTerm y (1) (by decide +kernel)) z191 z103
  have z196 : eval y p306 = 0 := consequence2 y relation196 (unitTerm y (1) (by decide +kernel)) z192 z103
  have z197 : eval y p308 = 0 := consequence2 y relation197 (unitTerm y (1) (by decide +kernel)) z193 z103
  have z198 : eval y p309 = 0 := consequence2 y relation198 (unitTerm y (1) (by decide +kernel)) z194 z103
  have z199 : eval y p311 = 0 := consequence2 y relation199 (unitTerm y (1) (by decide +kernel)) z169 z164
  have z200 : eval y p312 = 0 := consequence2 y relation200 (unitTerm y (1) (by decide +kernel)) z189 z164
  have z201 : eval y p314 = 0 := consequence2 y relation201 (unitTerm y (1) (by decide +kernel)) z175 z164
  have z202 : eval y p316 = 0 := consequence2 y relation202 (unitTerm y (1) (by decide +kernel)) z195 z164
  have z203 : eval y p318 = 0 := consequence2 y relation203 (unitTerm y (1) (by decide +kernel)) z178 z164
  have z204 : eval y p320 = 0 := consequence2 y relation204 (unitTerm y (1) (by decide +kernel)) z196 z164
  have z205 : eval y p322 = 0 := consequence2 y relation205 (unitTerm y (1) (by decide +kernel)) z180 z164
  have z206 : eval y p324 = 0 := consequence2 y relation206 (unitTerm y (1) (by decide +kernel)) z197 z164
  have z207 : eval y p326 = 0 := consequence2 y relation207 (unitTerm y (1) (by decide +kernel)) z184 z164
  have z208 : eval y p328 = 0 := consequence2 y relation208 (unitTerm y (1) (by decide +kernel)) z198 z164
  have z209 : eval y p331 = 0 := consequence2 y relation209 (unitTerm y (1) (by decide +kernel)) z202 z200
  have z210 : eval y p333 = 0 := consequence2 y relation210 (unitTerm y (1) (by decide +kernel)) z204 z200
  have z211 : eval y p335 = 0 := consequence2 y relation211 (unitTerm y (1) (by decide +kernel)) z206 z200
  have z212 : eval y p337 = 0 := consequence2 y relation212 (unitTerm y (1) (by decide +kernel)) z201 z161
  have z213 : eval y p339 = 0 := consequence2 y relation213 (unitTerm y (1) (by decide +kernel)) z209 z161
  have z214 : eval y p341 = 0 := consequence2 y relation214 (unitTerm y (1) (by decide +kernel)) z203 z161
  have z215 : eval y p343 = 0 := consequence2 y relation215 (unitTerm y (1) (by decide +kernel)) z210 z161
  have z216 : eval y p345 = 0 := consequence2 y relation216 (unitTerm y (1) (by decide +kernel)) z205 z161
  have z217 : eval y p346 = 0 := consequence2 y relation217 (unitTerm y (1) (by decide +kernel)) z211 z161
  have z218 : eval y p348 = 0 := consequence2 y relation218 (unitTerm y (1) (by decide +kernel)) z207 z161
  have z219 : eval y p350 = 0 := consequence2 y relation219 (unitTerm y (1) (by decide +kernel)) z208 z161
  have z220 : eval y p352 = 0 := consequence2 y relation220 (unitTerm y (2) (by decide +kernel)) z168 z163
  have z221 : eval y p353 = 0 := consequence2 y relation221 (unitTerm y (1) (by decide +kernel)) z199 z163
  have z222 : eval y p355 = 0 := consequence2 y relation222 (unitTerm y (1) (by decide +kernel)) z174 z163
  have z223 : eval y p356 = 0 := consequence2 y relation223 (unitTerm y (1) (by decide +kernel)) z212 z163
  have z224 : eval y p358 = 0 := consequence2 y relation224 (unitTerm y (1) (by decide +kernel)) z213 z163
  have z225 : eval y p360 = 0 := consequence2 y relation225 (unitTerm y (2) (by decide +kernel)) z177 z163
  have z226 : eval y p362 = 0 := consequence2 y relation226 (unitTerm y (1) (by decide +kernel)) z214 z163
  have z227 : eval y p364 = 0 := consequence2 y relation227 (unitTerm y (1) (by decide +kernel)) z215 z163
  have z228 : eval y p366 = 0 := consequence2 y relation228 (unitTerm y (1) (by decide +kernel)) z216 z163
  have z229 : eval y p368 = 0 := consequence2 y relation229 (unitTerm y (1) (by decide +kernel)) z217 z163
  have z230 : eval y p370 = 0 := consequence2 y relation230 (unitTerm y (1) (by decide +kernel)) z183 z163
  have z231 : eval y p372 = 0 := consequence2 y relation231 (unitTerm y (1) (by decide +kernel)) z218 z163
  have z232 : eval y p374 = 0 := consequence2 y relation232 (unitTerm y (1) (by decide +kernel)) z219 z163
  have z233 : eval y p376 = 0 := consequence2 y relation233 (unitTerm y (1) (by decide +kernel)) z223 z221
  have z234 : eval y p377 = 0 := consequence2 y relation234 (unitTerm y (1) (by decide +kernel)) z224 z221
  have z235 : eval y p379 = 0 := consequence2 y relation235 (unitTerm y (2) (by decide +kernel)) z226 z221
  have z236 : eval y p381 = 0 := consequence2 y relation236 (unitTerm y (1) (by decide +kernel)) z227 z221
  have z237 : eval y p383 = 0 := consequence2 y relation237 (unitTerm y (2) (by decide +kernel)) z228 z221
  have z238 : eval y p385 = 0 := consequence2 y relation238 (unitTerm y (1) (by decide +kernel)) z229 z221
  have z239 : eval y p387 = 0 := consequence2 y relation239 (unitTerm y (1) (by decide +kernel)) z232 z221
  have z240 : eval y p389 = 0 := consequence2 y relation240 (unitTerm y (1) (by decide +kernel)) z222 z101
  have z241 : eval y p390 = 0 := consequence2 y relation241 (unitTerm y (1) (by decide +kernel)) z233 z101
  have z242 : eval y p392 = 0 := consequence2 y relation242 (unitTerm y (1) (by decide +kernel)) z234 z101
  have z243 : eval y p394 = 0 := consequence2 y relation243 (unitTerm y (1) (by decide +kernel)) z225 z101
  have z244 : eval y p396 = 0 := consequence2 y relation244 (unitTerm y (1) (by decide +kernel)) z235 z101
  have z245 : eval y p398 = 0 := consequence2 y relation245 (unitTerm y (1) (by decide +kernel)) z236 z101
  have z246 : eval y p400 = 0 := consequence2 y relation246 (unitTerm y (1) (by decide +kernel)) z237 z101
  have z247 : eval y p402 = 0 := consequence2 y relation247 (unitTerm y (1) (by decide +kernel)) z238 z101
  have z248 : eval y p404 = 0 := consequence2 y relation248 (unitTerm y (1) (by decide +kernel)) z230 z101
  have z249 : eval y p406 = 0 := consequence2 y relation249 (unitTerm y (1) (by decide +kernel)) z231 z101
  have z250 : eval y p408 = 0 := consequence2 y relation250 (unitTerm y (1) (by decide +kernel)) z239 z101
  have z251 : eval y p410 = 0 := consequence2 y relation251 (unitTerm y (1) (by decide +kernel)) z220 z162
  have z252 : eval y p411 = 0 := consequence2 y relation252 (unitTerm y (1) (by decide +kernel)) z240 z162
  have z253 : eval y p413 = 0 := consequence2 y relation253 (unitTerm y (1) (by decide +kernel)) z241 z162
  have z254 : eval y p415 = 0 := consequence2 y relation254 (unitTerm y (1) (by decide +kernel)) z242 z162
  have z255 : eval y p417 = 0 := consequence2 y relation255 (unitTerm y (1) (by decide +kernel)) z243 z162
  have z256 : eval y p419 = 0 := consequence2 y relation256 (unitTerm y (1) (by decide +kernel)) z244 z162
  have z257 : eval y p421 = 0 := consequence2 y relation257 (unitTerm y (1) (by decide +kernel)) z245 z162
  have z258 : eval y p423 = 0 := consequence2 y relation258 (unitTerm y (1) (by decide +kernel)) z246 z162
  have z259 : eval y p425 = 0 := consequence2 y relation259 (unitTerm y (1) (by decide +kernel)) z247 z162
  have z260 : eval y p427 = 0 := consequence2 y relation260 (unitTerm y (1) (by decide +kernel)) z182 z162
  have z261 : eval y p429 = 0 := consequence2 y relation261 (unitTerm y (1) (by decide +kernel)) z248 z162
  have z262 : eval y p431 = 0 := consequence2 y relation262 (unitTerm y (1) (by decide +kernel)) z249 z162
  have z263 : eval y p433 = 0 := consequence2 y relation263 (unitTerm y (1) (by decide +kernel)) z250 z162
  have z264 : eval y p435 = 0 := consequence2 y relation264 (unitTerm y (2) (by decide +kernel)) z187 z162
  have z265 : eval y p437 = 0 := consequence2 y relation265 (unitTerm y (1) (by decide +kernel)) z251 z100
  have z266 : eval y p439 = 0 := consequence2 y relation266 (unitTerm y (1) (by decide +kernel)) z173 z100
  have z267 : eval y p440 = 0 := consequence2 y relation267 (unitTerm y (1) (by decide +kernel)) z252 z100
  have z268 : eval y p442 = 0 := consequence2 y relation268 (unitTerm y (1) (by decide +kernel)) z253 z100
  have z269 : eval y p444 = 0 := consequence2 y relation269 (unitTerm y (1) (by decide +kernel)) z254 z100
  have z270 : eval y p446 = 0 := consequence2 y relation270 (unitTerm y (1) (by decide +kernel)) z255 z100
  have z271 : eval y p448 = 0 := consequence2 y relation271 (unitTerm y (1) (by decide +kernel)) z256 z100
  have z272 : eval y p450 = 0 := consequence2 y relation272 (unitTerm y (1) (by decide +kernel)) z257 z100
  have z273 : eval y p452 = 0 := consequence2 y relation273 (unitTerm y (1) (by decide +kernel)) z258 z100
  have z274 : eval y p454 = 0 := consequence2 y relation274 (unitTerm y (1) (by decide +kernel)) z259 z100
  have z275 : eval y p456 = 0 := consequence2 y relation275 (unitTerm y (1) (by decide +kernel)) z260 z100
  have z276 : eval y p458 = 0 := consequence2 y relation276 (unitTerm y (1) (by decide +kernel)) z261 z100
  have z277 : eval y p460 = 0 := consequence2 y relation277 (unitTerm y (1) (by decide +kernel)) z262 z100
  have z278 : eval y p462 = 0 := consequence2 y relation278 (unitTerm y (1) (by decide +kernel)) z263 z100
  have z279 : eval y p464 = 0 := consequence2 y relation279 (unitTerm y (1) (by decide +kernel)) z264 z100
  have z280 : eval y p466 = 0 := consequence2 y relation280 (unitTerm y (1) (by decide +kernel)) z275 z172
  have z281 : eval y p468 = 0 := consequence2 y relation281 (unitTerm y (1) (by decide +kernel)) z276 z172
  have z282 : eval y p470 = 0 := consequence2 y relation282 (unitTerm y (1) (by decide +kernel)) z277 z172
  have z283 : eval y p472 = 0 := consequence2 y relation283 (unitTerm y (1) (by decide +kernel)) z278 z172
  have z285 : eval y p474 = 0 := consequence2 y relation285 (unitTerm y (1) (by decide +kernel)) z279 z172
  have z286 : eval y p476 = 0 := auxiliary286 h
  have z287 : eval y p477 = 0 := consequence2 y relation287 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z167 z286
  have z288 : eval y p479 = 0 := consequence2 y relation288 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z265 z286
  have z289 : eval y p481 = 0 := consequence2 y relation289 (unitTerm y (1) (by decide +kernel)) z266 z286
  have z290 : eval y p483 = 0 := consequence2 y relation290 (unitTerm y (1) (by decide +kernel)) z267 z286
  have z291 : eval y p485 = 0 := consequence2 y relation291 (unitTerm y (1) (by decide +kernel)) z268 z286
  have z292 : eval y p487 = 0 := consequence2 y relation292 (unitTerm y (1) (by decide +kernel)) z269 z286
  have z293 : eval y p489 = 0 := consequence2 y relation293 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z270 z286
  have z294 : eval y p491 = 0 := consequence2 y relation294 (unitTerm y (1) (by decide +kernel)) z271 z286
  have z295 : eval y p493 = 0 := consequence2 y relation295 (unitTerm y (1) (by decide +kernel)) z272 z286
  have z296 : eval y p495 = 0 := consequence2 y relation296 (unitTerm y (1) (by decide +kernel)) z273 z286
  have z297 : eval y p497 = 0 := consequence2 y relation297 (unitTerm y (1) (by decide +kernel)) z274 z286
  have z298 : eval y p499 = 0 := consequence2 y relation298 (unitTerm y (1) (by decide +kernel)) z280 z286
  have z299 : eval y p501 = 0 := consequence2 y relation299 (unitTerm y (1) (by decide +kernel)) z281 z286
  have z300 : eval y p503 = 0 := consequence2 y relation300 (unitTerm y (1) (by decide +kernel)) z282 z286
  have z301 : eval y p505 = 0 := consequence2 y relation301 (unitTerm y (1) (by decide +kernel)) z283 z286
  have z302 : eval y p507 = 0 := consequence2 y relation302 (unitTerm y (1) (by decide +kernel)) z285 z286
  have z303 : eval y p509 = 0 := auxiliary303 h
  have z304 : eval y p510 = 0 := consequence2 y relation304 (unitTerm y (1) (by decide +kernel)) z290 z303
  have z305 : eval y p512 = 0 := consequence2 y relation305 (unitTerm y (1) (by decide +kernel)) z291 z303
  have z306 : eval y p514 = 0 := consequence2 y relation306 (unitTerm y (1) (by decide +kernel)) z292 z303
  have z307 : eval y p516 = 0 := consequence2 y relation307 (unitTerm y (1) (by decide +kernel)) z294 z303
  have z308 : eval y p518 = 0 := consequence2 y relation308 (unitTerm y (1) (by decide +kernel)) z295 z303
  have z309 : eval y p520 = 0 := consequence2 y relation309 (unitTerm y (1) (by decide +kernel)) z296 z303
  have z310 : eval y p522 = 0 := consequence2 y relation310 (unitTerm y (1) (by decide +kernel)) z297 z303
  have z311 : eval y p524 = 0 := consequence2 y relation311 (unitTerm y (1) (by decide +kernel)) z299 z303
  have z312 : eval y p526 = 0 := consequence2 y relation312 (unitTerm y (1) (by decide +kernel)) z300 z303
  have z313 : eval y p528 = 0 := consequence2 y relation313 (unitTerm y (1) (by decide +kernel)) z301 z303
  have z314 : eval y p530 = 0 := auxiliary314 h
  have z315 : eval y p531 = 0 := consequence2 y relation315 (unitTerm y (1) (by decide +kernel)) z305 z314
  have z316 : eval y p533 = 0 := consequence2 y relation316 (unitTerm y (1) (by decide +kernel)) z306 z314
  have z317 : eval y p535 = 0 := consequence2 y relation317 (unitTerm y (1) (by decide +kernel)) z307 z314
  have z318 : eval y p537 = 0 := consequence2 y relation318 (unitTerm y (1) (by decide +kernel)) z308 z314
  have z319 : eval y p539 = 0 := consequence2 y relation319 (unitTerm y (1) (by decide +kernel)) z309 z314
  have z320 : eval y p541 = 0 := consequence2 y relation320 (unitTerm y (1) (by decide +kernel)) z310 z314
  have z321 : eval y p543 = 0 := consequence2 y relation321 (unitTerm y (1) (by decide +kernel)) z312 z314
  have z322 : eval y p545 = 0 := consequence2 y relation322 (unitTerm y (1) (by decide +kernel)) z313 z314
  have z323 : eval y p547 = 0 := auxiliary323 h
  have z324 : eval y p548 = 0 := consequence2 y relation324 (unitTerm y (1) (by decide +kernel)) z287 z323
  have z325 : eval y p549 = 0 := consequence2 y relation325 (unitTerm y (1) (by decide +kernel)) z288 z323
  have z326 : eval y p550 = 0 := consequence2 y relation326 (unitTerm y (1) (by decide +kernel)) z289 z323
  have z327 : eval y p552 = 0 := consequence2 y relation327 (unitTerm y (1) (by decide +kernel)) z304 z323
  have z328 : eval y p554 = 0 := consequence2 y relation328 (unitTerm y (1) (by decide +kernel)) z315 z323
  have z329 : eval y p556 = 0 := consequence2 y relation329 (unitTerm y (1) (by decide +kernel)) z316 z323
  have z330 : eval y p558 = 0 := consequence2 y relation330 (unitTerm y (1) (by decide +kernel)) z293 z323
  have z331 : eval y p560 = 0 := consequence2 y relation331 (unitTerm y (1) (by decide +kernel)) z317 z323
  have z332 : eval y p562 = 0 := consequence2 y relation332 (unitTerm y (1) (by decide +kernel)) z318 z323
  have z333 : eval y p564 = 0 := consequence2 y relation333 (unitTerm y (1) (by decide +kernel)) z319 z323
  have z334 : eval y p566 = 0 := consequence2 y relation334 (unitTerm y (1) (by decide +kernel)) z320 z323
  have z335 : eval y p568 = 0 := consequence2 y relation335 (unitTerm y (1) (by decide +kernel)) z298 z323
  have z336 : eval y p570 = 0 := consequence2 y relation336 (unitTerm y (1) (by decide +kernel)) z311 z323
  have z337 : eval y p572 = 0 := consequence2 y relation337 (unitTerm y (1) (by decide +kernel)) z321 z323
  have z338 : eval y p574 = 0 := consequence2 y relation338 (unitTerm y (1) (by decide +kernel)) z322 z323
  have z339 : eval y p576 = 0 := consequence2 y relation339 (unitTerm y (1) (by decide +kernel)) z302 z323
  have z340 : eval y p578 = 0 := auxiliary340 h
  have z341 : eval y p579 = 0 := consequence2 y relation341 (unitTerm y (1) (by decide +kernel)) z325 z340
  have z342 : eval y p581 = 0 := consequence2 y relation342 (unitTerm y (1) (by decide +kernel)) z326 z340
  have z343 : eval y p584 = 0 := consequence2 y relation343 (unitTerm y (1) (by decide +kernel)) z327 z340
  have z344 : eval y p586 = 0 := consequence2 y relation344 (unitTerm y (1) (by decide +kernel)) z328 z340
  have z345 : eval y p588 = 0 := consequence2 y relation345 (unitTerm y (1) (by decide +kernel)) z329 z340
  have z346 : eval y p590 = 0 := consequence2 y relation346 (unitTerm y (1) (by decide +kernel)) z330 z340
  have z347 : eval y p592 = 0 := consequence2 y relation347 (unitTerm y (1) (by decide +kernel)) z331 z340
  have z348 : eval y p594 = 0 := consequence2 y relation348 (unitTerm y (1) (by decide +kernel)) z332 z340
  have z349 : eval y p596 = 0 := consequence2 y relation349 (unitTerm y (1) (by decide +kernel)) z333 z340
  have z350 : eval y p598 = 0 := consequence2 y relation350 (unitTerm y (1) (by decide +kernel)) z334 z340
  have z351 : eval y p600 = 0 := consequence2 y relation351 (unitTerm y (1) (by decide +kernel)) z335 z340
  have z352 : eval y p602 = 0 := consequence2 y relation352 (unitTerm y (1) (by decide +kernel)) z336 z340
  have z353 : eval y p604 = 0 := consequence2 y relation353 (unitTerm y (1) (by decide +kernel)) z337 z340
  have z354 : eval y p606 = 0 := consequence2 y relation354 (unitTerm y (1) (by decide +kernel)) z338 z340
  have z355 : eval y p608 = 0 := consequence2 y relation355 (unitTerm y (1) (by decide +kernel)) z339 z340
  have z356 : eval y p611 = 0 := consequence2 y relation356 (unitTerm y (1) (by decide +kernel)) z343 z342
  have z357 : eval y p614 = 0 := consequence2 y relation357 (unitTerm y (1) (by decide +kernel)) z344 z342
  have z358 : eval y p617 = 0 := consequence2 y relation358 (unitTerm y (1) (by decide +kernel)) z345 z342
  have z359 : eval y p620 = 0 := consequence2 y relation359 (unitTerm y (1) (by decide +kernel)) z346 z342
  have z360 : eval y p622 = 0 := consequence2 y relation360 (unitTerm y (1) (by decide +kernel)) z347 z342
  have z361 : eval y p624 = 0 := consequence2 y relation361 (unitTerm y (1) (by decide +kernel)) z348 z342
  have z362 : eval y p626 = 0 := consequence2 y relation362 (unitTerm y (1) (by decide +kernel)) z349 z342
  have z363 : eval y p628 = 0 := consequence2 y relation363 (unitTerm y (1) (by decide +kernel)) z350 z342
  have z364 : eval y p630 = 0 := consequence2 y relation364 (unitTerm y (1) (by decide +kernel)) z351 z342
  have z365 : eval y p633 = 0 := consequence2 y relation365 (unitTerm y (1) (by decide +kernel)) z352 z342
  have z366 : eval y p636 = 0 := consequence2 y relation366 (unitTerm y (1) (by decide +kernel)) z353 z342
  have z367 : eval y p638 = 0 := consequence2 y relation367 (unitTerm y (1) (by decide +kernel)) z354 z342
  have z368 : eval y p641 = 0 := consequence2 y relation368 (unitTerm y (1) (by decide +kernel)) z355 z342
  have z369 : eval y p644 = 0 := consequence2 y relation369 (unitTerm y (1) (by decide +kernel)) z365 z364
  have z370 : eval y p645 = 0 := consequence2 y relation370 (unitTerm y (1) (by decide +kernel)) z366 z364
  have z371 : eval y p647 = 0 := consequence2 y relation371 (unitTerm y (1) (by decide +kernel)) z367 z364
  have z372 : eval y p649 = 0 := consequence2 y relation372 (unitPower y (7) (by decide +kernel) 1 23 (by decide +kernel) hdl) z368 z364
  have z373 : eval y p652 = 0 := consequence2 y relation373 (unitTerm y (1) (by decide +kernel)) z359 z372
  have z374 : eval y p654 = 0 := consequence2 y relation374 (unitTerm y (1) (by decide +kernel)) z360 z372
  have z375 : eval y p657 = 0 := consequence2 y relation375 (unitTerm y (1) (by decide +kernel)) z361 z372
  have z376 : eval y p659 = 0 := consequence2 y relation376 (unitTerm y (1) (by decide +kernel)) z362 z372
  have z377 : eval y p661 = 0 := consequence2 y relation377 (unitTerm y (1) (by decide +kernel)) z363 z372
  have z378 : eval y p663 = 0 := consequence2 y relation378 (unitTerm y (1) (by decide +kernel)) z370 z372
  have z379 : eval y p665 = 0 := consequence2 y relation379 (unitTerm y (1) (by decide +kernel)) z371 z372
  have z380 : eval y p667 = 0 := consequence2 y relation380 (unitTerm y (1) (by decide +kernel)) z374 z369
  have z381 : eval y p669 = 0 := consequence2 y relation381 (unitTerm y (1) (by decide +kernel)) z375 z369
  have z382 : eval y p671 = 0 := consequence2 y relation382 (unitTerm y (1) (by decide +kernel)) z376 z369
  have z383 : eval y p673 = 0 := consequence2 y relation383 (unitTerm y (1) (by decide +kernel)) z377 z369
  have z384 : eval y p675 = 0 := consequence2 y relation384 (unitTerm y (1) (by decide +kernel)) z378 z369
  have z385 : eval y p677 = 0 := consequence2 y relation385 (unitTerm y (1) (by decide +kernel)) z379 z369
  have z386 : eval y p679 = 0 := consequence2 y relation386 (unitTerm y (1) (by decide +kernel)) z381 z384
  have z387 : eval y p681 = 0 := consequence2 y relation387 (unitTerm y (1) (by decide +kernel)) z383 z384
  have z388 : eval y p683 = 0 := consequence2 y relation388 (unitTerm y (1) (by decide +kernel)) z385 z384
  have z389 : eval y p685 = 0 := consequence2 y relation389 (unitTerm y (49) (by decide +kernel)) z356 z341
  have z390 : eval y p688 = 0 := consequence2 y relation390 (unitTerm y (49) (by decide +kernel)) z357 z341
  have z391 : eval y p690 = 0 := consequence2 y relation391 (unitTerm y (343) (by decide +kernel)) z358 z341
  have z392 : eval y p693 = 0 := consequence2 y relation392 (unitTerm y (21) (by decide +kernel)) z373 z341
  have z393 : eval y p696 = 0 := consequence2 y relation393 (unitTerm y (49) (by decide +kernel)) z380 z341
  have z394 : eval y p698 = 0 := consequence2 y relation394 (unitTerm y (147) (by decide +kernel)) z386 z341
  have z395 : eval y p701 = 0 := consequence2 y relation395 (unitTerm y (49) (by decide +kernel)) z382 z341
  have z396 : eval y p703 = 0 := consequence2 y relation396 (unitTerm y (147) (by decide +kernel)) z387 z341
  have z397 : eval y p705 = 0 := consequence2 y relation397 (unitTerm y (343) (by decide +kernel)) z388 z341
  have z398 : eval y p707 = 0 := consequence2 y relation398 (unitTerm y (1) (by decide +kernel)) z390 z389
  have z399 : eval y p708 = 0 := consequence2 y relation399 (unitTerm y (5) (by decide +kernel)) z391 z389
  have z400 : eval y p710 = 0 := consequence2 y relation400 (unitTerm y (1) (by decide +kernel)) z393 z389
  have z401 : eval y p712 = 0 := consequence2 y relation401 (unitTerm y (1) (by decide +kernel)) z394 z389
  have z402 : eval y p714 = 0 := consequence2 y relation402 (unitTerm y (1) (by decide +kernel)) z395 z389
  have z403 : eval y p716 = 0 := consequence2 y relation403 (unitTerm y (1) (by decide +kernel)) z396 z389
  have z404 : eval y p718 = 0 := consequence2 y relation404 (unitTerm y (5) (by decide +kernel)) z397 z389
  have z405 : eval y p720 = 0 := consequence2 y relation405 (unitTerm y (2) (by decide +kernel)) z398 z324
  have z406 : eval y p722 = 0 := consequence2 y relation406 (unitTerm y (8) (by decide +kernel)) z399 z324
  have z407 : eval y p724 = 0 := consequence2 y relation407 (unitTerm y (8) (by decide +kernel)) z392 z324
  have z408 : eval y p726 = 0 := consequence2 y relation408 (unitTerm y (8) (by decide +kernel)) z400 z324
  have z409 : eval y p728 = 0 := consequence2 y relation409 (unitTerm y (8) (by decide +kernel)) z401 z324
  have z410 : eval y p730 = 0 := consequence2 y relation410 (unitTerm y (8) (by decide +kernel)) z402 z324
  have z411 : eval y p732 = 0 := consequence2 y relation411 (unitTerm y (8) (by decide +kernel)) z403 z324
  have z412 : eval y p734 = 0 := consequence2 y relation412 (unitTerm y (8) (by decide +kernel)) z404 z324
  have z413 : eval y p736 = 0 := consequence2 y relation413 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z405 z410
  have z414 : eval y p739 = 0 := consequence2 y relation414 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z406 z410
  have z415 : eval y p741 = 0 := consequence2 y relation415 (unitPower y (10) (by decide +kernel) 1 23 (by decide +kernel) hdl) z408 z410
  have z416 : eval y p743 = 0 := consequence2 y relation416 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z409 z410
  have z417 : eval y p746 = 0 := consequence2 y relation417 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z411 z410
  have z418 : eval y p748 = 0 := consequence2 y relation418 (unitPower y (1) (by decide +kernel) 1 23 (by decide +kernel) hdl) z412 z410
  by_cases hw : y 48 = 0
  ·
    have z419 : eval y p750 = 0 := by change eval y (Branch.coord 48) = 0; simpa using hw
    have z420 : eval y p751 = 0 := consequence2 y relation420 (unitTerm y (5) (by decide +kernel)) z413 z419
    have z421 : eval y p753 = 0 := consequence2 y relation421 (unitTerm y (5) (by decide +kernel)) z414 z419
    have z422 : eval y p755 = 0 := consequence2 y relation422 (unitTerm y (1) (by decide +kernel)) z407 z419
    have z423 : eval y p757 = 0 := consequence2 y relation423 (unitTerm y (1) (by decide +kernel)) z415 z419
    have z426 : eval y p759 = 0 := consequence2 y relation426 (unitTerm y (5) (by decide +kernel)) z418 z419
    have z427 : eval y p761 = 0 := consequence2 y relation427 (unitTerm y (16) (by decide +kernel)) z423 z420
    have z428 : eval y p765 = 0 := consequence2 y relation428 (unitTerm y (2) (by decide +kernel)) z421 z426
    have z429 : eval y p768 = 0 := resultY45 y z428 z423
    exact end0 y (resultr0 y z422 z427) (resultr1 y z422 z429)
  ·
    have z430 : eval y p769 = 0 := consequence1 y relation430 (unitTerm y (1) (by decide +kernel)) z415
    have z431 : eval y p771 = 0 := consequence2 y relation431 (unitTerm y (5) (by decide +kernel)) z430 z407
    have z432 : eval y p774 = 0 := consequence1 y relation432 (unitPower y (1) (by decide +kernel) 2 48 (by decide +kernel) hw) z431
    have z433 : eval y p776 = 0 := consequence1 y relation433 (unitTerm y (1) (by decide +kernel)) z413
    have z434 : eval y p778 = 0 := consequence2 y relation434 (unitTerm y (25) (by decide +kernel)) z433 z407
    have z435 : eval y p782 = 0 := consequence1 y relation435 (unitPower y (1) (by decide +kernel) 4 48 (by decide +kernel) hw) z434
    have z436 : eval y p784 = 0 := consequence2 y relation436 (unitTerm y (1) (by decide +kernel)) z435 z432
    have z437 : eval y p786 = 0 := consequence1 y relation437 (unitTerm y (1) (by decide +kernel)) z414
    have z438 : eval y p787 = 0 := consequence2 y relation438 (unitTerm y (25) (by decide +kernel)) z437 z407
    have z439 : eval y p790 = 0 := consequence1 y relation439 (unitPower y (1) (by decide +kernel) 3 48 (by decide +kernel) hw) z438
    have z440 : eval y p792 = 0 := consequence2 y relation440 (unitTerm y (1) (by decide +kernel)) z439 z432
    have z441 : eval y p794 = 0 := consequence1 y relation441 (unitTerm y (1) (by decide +kernel)) z418
    have z442 : eval y p795 = 0 := consequence2 y relation442 (unitTerm y (25) (by decide +kernel)) z441 z407
    have z443 : eval y p797 = 0 := consequence1 y relation443 (unitPower y (1) (by decide +kernel) 3 48 (by decide +kernel) hw) z442
    have z444 : eval y p798 = 0 := consequence2 y relation444 (unitTerm y (1) (by decide +kernel)) z443 z432
    have z445 : eval y p800 = 0 := consequence2 y relation445 (unitTerm y (300) (by decide +kernel)) z417 z416
    have z446 : eval y p802 = 0 := consequence2 y relation446 (unitTerm y (25) (by decide +kernel)) z445 z407
    have z447 : eval y p804 = 0 := consequence1 y relation447 (unitPower y (1) (by decide +kernel) 3 48 (by decide +kernel) hw) z446
    have z448 : eval y p805 = 0 := consequence2 y relation448 (unitTerm y (15) (by decide +kernel)) z436 z440
    have z450 : eval y p809 = 0 := consequence2 y relation450 (unitTerm y (1) (by decide +kernel)) z436 z447
    have z451 : eval y p812 = 0 := consequence2 y relation451 (unitTerm y (5) (by decide +kernel)) z440 z444
    have z452 : eval y p815 = 0 := auxiliary452 h
    have z453 : eval y p816 = 0 := consequence2 y relation453 (unitTerm y (1) (by decide +kernel)) z432 z452
    have z454 : eval y p818 = 0 := consequence2 y relation454 (unitTerm y (1) (by decide +kernel)) z448 z452
    have z456 : eval y p820 = 0 := consequence2 y relation456 (unitTerm y (1) (by decide +kernel)) z450 z452
    have z457 : eval y p822 = 0 := consequence2 y relation457 (unitTerm y (1) (by decide +kernel)) z451 z452
    have z458 : eval y p824 = 0 := auxiliary458 h
    have z459 : eval y p825 = 0 := consequence2 y relation459 (unitTerm y (1) (by decide +kernel)) z453 z458
    have z460 : eval y p827 = 0 := consequence2 y relation460 (unitTerm y (1) (by decide +kernel)) z454 z458
    have z462 : eval y p829 = 0 := consequence2 y relation462 (unitTerm y (1) (by decide +kernel)) z456 z458
    have z463 : eval y p831 = 0 := consequence2 y relation463 (unitTerm y (1) (by decide +kernel)) z457 z458
    have z464 : eval y p833 = 0 := resultRVY3P y z459 z462
    have z465 : eval y p834 = 0 := consequence1 y relation465 (unitPower y (1) (by decide +kernel) 4 48 (by decide +kernel) hw) z464
    have z466 : eval y p835 = 0 := resultRVY34 y z459 z460
    have z467 : eval y p836 = 0 := consequence1 y relation467 (unitPower y (1) (by decide +kernel) 3 48 (by decide +kernel) hw) z466
    have z468 : eval y p837 = 0 := resultRVY45 y z459 z463
    have z469 : eval y p838 = 0 := consequence1 y relation469 (unitPower y (1) (by decide +kernel) 4 48 (by decide +kernel) hw) z468
    by_cases hq : eval y p839 = 0
    ·
      have z470 : eval y p839 = 0 := hq
      have z471 : eval y p840 = 0 := consequence2 y relation471 (unitTerm y (2) (by decide +kernel)) z459 z470
      have z472 : eval y p843 = 0 := consequence2 y relation472 (unitTerm y (1) (by decide +kernel)) z462 z470
      have z473 : eval y p846 = 0 := consequence2 y relation473 (unitTerm y (1) (by decide +kernel)) z460 z470
      have z475 : eval y p849 = 0 := resultRVzY3P y z471 z472
      have z476 : eval y p850 = 0 := resultRVzY34 y z471 z473
      exact end1 y (resultRUzY3P y z470 z475) (resultRUzY34 y z470 z476)
    ·
      have z478 : eval y p851 = 0 := consequence1 y relation478 (unitPolynomialPower y (1) (by decide +kernel) (p := p839) (e := 2) (by decide +kernel) hq) z465
      have z479 : eval y p853 = 0 := consequence1 y relation479 (unitPolynomialPower y (1) (by decide +kernel) (p := p839) (e := 1) (by decide +kernel) hq) z467
      have z480 : eval y p854 = 0 := consequence1 y relation480 (unitPolynomialPower y (1) (by decide +kernel) (p := p839) (e := 1) (by decide +kernel) hq) z469
      exact end2 y hw (resultRUY3PY34 y z478 z479) (resultRUY3PY45 y z478 z480)

end
end QS.CurveNoPoleIIProof.Replay
