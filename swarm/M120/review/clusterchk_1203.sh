#!/bin/bash
# M120 cluster-result referee, 3 Dec: CERT21F (31411073) + REFCHK21 (31478324), ILINE6 (31009628) + REFCHK2
# (31048580), UNIVPURE7 (30972319). Checks: the input blobs at each job's checkout (sha256 as logged); the logged
# command against its README section; one start per job; the checkers identical at every checkout; the numbers read.
cd /home/d92/Code/mhd || exit 2
O=rounds/R13/cluster_out; N=rounds/R15/cluster_out
echo "== (1) inputs: sha256 of the system blob at each job's checkout"
for c in b3679a3 31e4bd6 ea99be6 4b27873 a0cc0ed HEAD; do echo "raw_m7.json   at $c: $(git show $c:swarm/M120/lane/raw_m7.json | sha256sum | cut -c1-64)"; done
for c in b3d1e63 2b7ef7b HEAD; do echo "raw_i_m6.json at $c: $(git show $c:swarm/M120/lane/raw_i_m6.json | sha256sum | cut -c1-64)"; done
echo "system hashes printed by the jobs:"; grep -h "raw_m7.json$\|raw_i_m6.json$" $N/M135_CERT21F/*.txt $N/M120_REFCHK21/*.txt $O/M120_ILINE6/*.txt $O/M120_REFCHK2/*.txt
echo "== (2) code: logged command == README command; starts per job; checkout"
chk(){ cmd=$(grep -m1 "^host .* checkout " "$1" | sed 's/^host .* checkout [0-9a-f]*: //'); co=$(grep -m1 -o "checkout [0-9a-f]*" "$1");
       n=$(grep -c "^host " "$1"); if grep -qF -- "$cmd" "$2"; then r=IDENTICAL; else r="NOT IN README"; fi; echo "$(basename $1): $co, starts $n, command $r ($2)"; }
chk $N/M135_CERT21F/LUPROBE21B_31411073.txt swarm/M135/cluster/README.md
chk $N/M120_REFCHK21/REFCHK21_31478324.txt swarm/M120/cluster/README.md
chk $O/M120_ILINE6/ILINE6_31009628.txt swarm/M120/cluster/README.md
chk $O/M120_REFCHK2/REFCHK2_31048580.txt swarm/M120/cluster/README.md
chk $O/M120_UNIVPURE7/UNIVPURE7_30972319.txt swarm/M120/cluster/README.md
git merge-base --is-ancestor 1817fbb b3679a3 && echo "b3679a3 contains 1817fbb (CERT21F's README: 1817fbb or later)"
echo "checkers (sha256 prefix) at REFCHK1 09474da, REFCHK2 2b7ef7b, REFCHK21 31e4bd6, CERT21F b3679a3, HEAD:"
for f in swarm/M120/review/refcheck.py swarm/M120/lane/certcheck.py; do echo "  $f: $(for c in 09474da 2b7ef7b 31e4bd6 b3679a3 HEAD; do git show $c:$f | sha256sum | cut -c1-12; done | tr '\n' ' ')"; done
echo "== (3) reading"
grep -h "RESULT: CERTIFICATE VERIFIED\|^CERTIFICATE OK\|^REFCHECK OK\|exit [0-9]\|reconstruction found\|^\[.*denominator\|exact check on all\|generators after restriction\|generators used\|target chosen" $N/M135_CERT21F/*.txt $N/M120_REFCHK21/*.txt
echo "-- ILINE6 / REFCHK2"
grep -h "RESULT: K_D\|RESULT parity\|RESULT: CERTIFICATE VERIFIED\|^CERTIFICATE OK\|^REFCHECK OK\|exit [0-9]\|generators used" $O/M120_ILINE6/*.txt $O/M120_REFCHK2/*.txt
echo "-- UNIVPURE7 against LUCERT18"
grep -h "univ D = \|K_D: dimension\|^parity [01]:" $O/M120_UNIVPURE7/*.txt
grep -h "RESULT parity [01]: [0-9]* monomials" $O/M120_LUCERT18/*.txt
echo "== (4) calibration (CERT21F)"
python3 -c "
import math; den, num, r = 379038, 379362, 438966
print(f'DEN bits per unknown {den / r:.3f}; (num + den bits) / log2 p = {(num + den) / math.log2(2147483647):.0f} steps (found at 24500)')
print(f'lifting {(42882 - 128) / 23500:.2f} s per step (23500 steps on node4901); REFCHK21 peak 158 GB = {158 / 34.1:.1f} x the 34.1 GB file')"
