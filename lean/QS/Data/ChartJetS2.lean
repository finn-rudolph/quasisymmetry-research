module

public import QS.Defs.CertCheck

/-! Packed normalized jet arithmetic from lean/gen/chart_jets.py. -/

@[expose] public section

namespace QS.Cert.ChartJet

noncomputable section

def s2_0 : CPoly :=
  [(Int.ofNat (nat_lit 4), nat_lit 197891),
    (Int.negSucc (nat_lit 7), nat_lit 263171),
    (Int.ofNat (nat_lit 4), nat_lit 328451),
    (Int.ofNat (nat_lit 6), nat_lit 16974851),
    (Int.ofNat (nat_lit 6), nat_lit 17040131),
    (Int.ofNat (nat_lit 16), nat_lit 17040644),
    (Int.ofNat (nat_lit 16), nat_lit 17105924),
    (Int.negSucc (nat_lit 7), nat_lit 33751811),
    (Int.ofNat (nat_lit 2), nat_lit 4295164931),
    (Int.negSucc (nat_lit 31), nat_lit 4295230724),
    (Int.negSucc (nat_lit 31), nat_lit 4295296004),
    (Int.negSucc (nat_lit 7), nat_lit 4312007684),
    (Int.ofNat (nat_lit 2), nat_lit 1099511890691),
    (Int.negSucc (nat_lit 31), nat_lit 1099511891204),
    (Int.negSucc (nat_lit 31), nat_lit 1099511956484),
    (Int.negSucc (nat_lit 7), nat_lit 1099528668164),
    (Int.negSucc (nat_lit 31), nat_lit 1103806858244),
    (Int.negSucc (nat_lit 31), nat_lit 281474976973828),
    (Int.ofNat (nat_lit 23), nat_lit 72057594038125572),
    (Int.negSucc (nat_lit 16), nat_lit 72057594038190852),
    (Int.ofNat (nat_lit 16), nat_lit 72057594038191365),
    (Int.negSucc (nat_lit 7), nat_lit 72057594054902532),
    (Int.negSucc (nat_lit 7), nat_lit 72057598333158405),
    (Int.negSucc (nat_lit 9), nat_lit 18446744073709748995),
    (Int.ofNat (nat_lit 8), nat_lit 18446744073709814788),
    (Int.ofNat (nat_lit 2), nat_lit 4722366482869645411075),
    (Int.ofNat (nat_lit 2), nat_lit 79228162514264337593577702147),
    (Int.negSucc (nat_lit 3), nat_lit 79228162514336395187582075908),
    (Int.ofNat (nat_lit 4), nat_lit 79228162514336395187582141188),
    (Int.ofNat (nat_lit 2), nat_lit 79228162514336395187598852868),
    (Int.negSucc (nat_lit 3), nat_lit 20282409603651742481541306188804),
    (Int.ofNat (nat_lit 4), nat_lit 20282409603651742481541306254084),
    (Int.negSucc (nat_lit 3), nat_lit 20282409603651814539135327339525),
    (Int.ofNat (nat_lit 4), nat_lit 20282409603670117168020977812227),
    (Int.ofNat (nat_lit 2), nat_lit 20282409603670189225614998962948)]

def s2 : CPoly := List.flatten [s2_0]

def s2Den : ℕ := 32

end
end QS.Cert.ChartJet
