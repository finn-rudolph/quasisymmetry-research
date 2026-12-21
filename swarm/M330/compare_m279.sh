#!/usr/bin/env bash
# M330: compare the harvested data files with M279's (the copy in swarm/M330/m279/, branch M279 at cabacb1).
# Headers (imports, docstring, namespace, M330's linter option) are skipped and `shiftP` is read as `liftP`. Expected differences, printed
# below: `Lreg`/`Breg` moved from the evaluators into the conversions, the unused strip factors fR, fR1, fv, fu
# (full) and fA, fAm, fAp, fS (half, 26C) dropped, the evaluators' `contract` naming the moved target, and the
# closing namespace lines. Run from the checkout root.
cd "$(dirname "$0")/../.."
M=swarm/M330/m279/lean-pressure/QS/Data
N=lean-pressure/QS/Data
body() { sed -n "/^def $2/,\$p" "$1" | sed 's/shiftP/liftP/g'; }
cmp_() { echo "== $2 vs $4"; diff <(body "$M/$2.lean" "$1") <(body "$N/$4.lean" "$3") | cut -c1-110; }
cmp_ in0F ProjectedFullCert in0F FullSpeedTestCert
echo "== ProjectedHalfCert vs HalfSpeedTestCert + ThirdSpeedExclusionCert"
diff <(body $M/ProjectedHalfCert.lean inHQ) \
     <(cat <(body $N/HalfSpeedTestCert.lean inHQ | sed '/^end$/,$d') <(body $N/ThirdSpeedExclusionCert.lean inTQ)) | cut -c1-110
cmp_ rawF ProjectedFullConvert rawF FullSpeedTestConvert
cmp_ rawQ ProjectedHalfConvert rawQ HalfSpeedTestConvert
cmp_ rawQ2 ProjectedThirdConvert rawQ2 ThirdSpeedExclusionConvert
cmp_ Hreg ProjectedFullPole Hreg FullSpeedTestPole
cmp_ "D :" ProjectedFullEval "D :" ConicFifthSlotsFull
cmp_ "D :" ProjectedHalfEval "D :" ConicFifthSlotsHalf
echo "== the moved targets"
diff <(grep '^def Lreg' $M/ProjectedFullEval.lean) <(grep '^def Lreg' $N/FullSpeedTestConvert.lean) && echo "Lreg identical"
diff <(grep '^def Breg' $M/ProjectedHalfEval.lean) <(grep '^def Breg' $N/HalfSpeedTestConvert.lean) && echo "Breg identical"
