#!/usr/bin/env bash
# From the cluster checkout, via shell_job.sbatch. Take a private git archive
# of the indicated revision, including lean-pressure and both lean/check files.
# For the full release audit, pass "final" to require all 88 frozen proof types.
# For an individual lane, add "targets" and include its inputs in the archive.
set -euo pipefail
repo=$PWD
[[ ${1:-} =~ ^(M|X)[0-9]+$ && ${2:-} =~ ^[0-9a-f]{7,40}$ ]]
test -n "${SLURM_JOB_ID:-}"
input=$PWD/../in/ORCH-$1-$2
cache_job=33126660
cache_root=$PWD/../out/ORCH/checkX190
cache=$cache_root/run-$cache_job-0/project/lean-pressure
grep -Fqx "Integrated check X190 e24390a8445dc273042534fe5c982b09494e696e passed." "$cache_root/slurm-$cache_job.out"
grep -qx '  PASS' "$cache/../../check.log"
case ${3:-audit} in
  audit|final) job=ORCH/check$1 ;;
  targets) job=ORCH/targets$1
           case "$1:${2:0:7}" in
             X214:1b83231) job=X214/pulse ;;
             X224:4e7bd58) job=X224/model ;;
             X224:6ea831e) job=X224/first ;;
             X227:15b9395)
               cache_job=33144391
               cache_root=$repo/../out/ORCH/targetsX227
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "TransverseEndBounded.lean:68:38:" "$cache_root/slurm-$cache_job.out" ;;
             X241:bff4d6b)
               job=X241/local
               cache_job=33144357
               cache_root=$repo/../out/X241/even
               cache=$cache_root/run-$cache_job-1/project/lean-pressure
               grep -Fq "Target checks X241 951d220" "$cache_root/slurm-$cache_job.out" ;;
             X241:98c73e7) job=X241/third ;;
             X241:dd89b11)
               job=X241/third2
               # Reuse dependencies of the failed target. Lake checks the revised sources.
               cache_job=33138838
               cache_root=$repo/../out/X241/third
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "ClockEndBalanceStationaryLarge.lean:14:43:" "$cache_root/slurm-$cache_job.out" ;;
             X241:e373088) job=X241/waves ;;
             X241:951d220) job=X241/even ;;
             X241:0ab2a7f) job=X241/reverse ;;
             X224:2af57c8) job=X224/residual ;;
             X214:686cd7b) job=X214/applied
               cache_job=33144452
               cache_root=$repo/../out/X214/pulse
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X214 1b83231" "$cache_root/slurm-$cache_job.out" ;;
             X224:1743ccd) job=X224/scalar ;;
             X238:2fb66ca) job=X238/jets ;;
             X224:7dd09f0) job=X224/consumers
               cache_job=33272138
               cache_root=$repo/../out/X224/residual
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X224 2af57c8" "$cache_root/slurm-$cache_job.out" ;;
             X243:ead2967) job=X243/branch ;;
             X227:9122517) job=X227/path
               cache_job=33272449
               cache_root=$repo/../out/ORCH/targetsX227
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X227 15b9395" "$cache_root/slurm-$cache_job.out" ;;
             X228:4ab8ae0) job=X228/affine ;;
             X256:54e6a2b) job=X256/path
               cache_job=33272449
               cache_root=$repo/../out/ORCH/targetsX227
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X227 15b9395" "$cache_root/slurm-$cache_job.out" ;;
             X220:a5d969a) job=X220/spin7 ;;
             X257:045294c) job=X257/c42 ;;
             X238:eb1cfa2) job=X238/link
               cache_job=33273062
               cache_root=$repo/../out/X238/jets
               cache=$cache_root/run-$cache_job-1/project/lean-pressure
               grep -Fq "Target checks X238 2fb66ca" "$cache_root/slurm-$cache_job.out" ;;
             X257:ed68689) job=X257/q4 ;;
             X229:aa240cb) job=X229/cross ;;
             X219:6a56203) job=X219/signed ;;
             X257:9e8082f) job=X257/five ;;
             X220:2f3a7d5) job=X220/spin7b
               cache_job=33284822
               cache_root=$repo/../out/X220/spin7
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "PlaceSpinLiftDropVerify.lean:24:2:" "$cache_root/slurm-$cache_job.out" ;;
             X257:41c4515) job=X257/weights ;;
             X221:70e643a) job=X221/tilt ;;
             X246:48790e5) job=X246/windows ;;
             X245:e992fa0|X245:94d8a1a)
               case ${4:-} in four|five|q5) export harmonic_check=$4 ;; *) exit 2 ;; esac
               job=X245/$harmonic_check
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out" ;;
             X246:b83f103) job=X246/roots
               cache_job=33291942
               cache_root=$repo/../out/X246/windows
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X246 48790e5" "$cache_root/slurm-$cache_job.out" ;;
             X254:96d32c2)
               case ${4:-} in four|full|half) export quartic_trial=$4 ;; *) exit 2 ;; esac
               job=X254/$quartic_trial ;;
             X254:6e5a610)
               case ${4:-} in four|cubic) export quartic_trial=$4 ;; *) exit 2 ;; esac
               job=X254/$quartic_trial ;;
             X245:28346e7) job=X245/q5
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out" ;;
             X257:c684289) job=X257/fiveClean
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out" ;;
             X238:0604631) job=X238/joint
               cache_job=33289911
               cache_root=$repo/../out/X238/link
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X238 eb1cfa2" "$cache_root/slurm-$cache_job.out" ;;
             X262:7d02856) job=X262/inputs ;;
             X229:237de8c) job=X229/pull ;;
             X261:2e3e3c4) job=X261/direct ;;
             X229:b8fffbf) job=X229/half ;;
             X229:ea5c99e) job=X229/line ;;
             X261:47b25b0) job=X261/targets
               cache_job=33301253
               cache_root=$repo/../out/X261/direct
               grep -Fq "Target checks X261 2e3e3c4" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X261\/direct 2e3e3c4[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X264:8061b6d) job=X264/rows ;;
             X228:e041098) job=X228/tilt ;;
             X228:ecb1c70) job=X228/tilt2 ;;
             X257:e8579f3) job=X257/guards
               cache_job=33302522
               cache_root=$repo/../out/X245/five
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X245 94d8a1a" "$cache_root/slurm-$cache_job.out" ;;
             X266:d306801) job=X266/jets
               cache_job=33302522
               cache_root=$repo/../out/X245/five
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               grep -Fq "Target checks X245 94d8a1a" "$cache_root/slurm-$cache_job.out" ;;
             X220:9db3ddc) job=X220/joint
               cache_job=33312989
               cache_root=$repo/../out/X228/tilt2
               grep -Fq "Target checks X228 ecb1c70" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X228\/tilt2 ecb1c70[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X229:5c68d40) job=X229/joint
               cache_job=33315336
               cache_root=$repo/../out/X220/joint
               grep -Fq "Target checks X220 9db3ddc" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X220\/joint 9db3ddc[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X263:3aab0e3) job=X263/quartic ;;
             X273:1ab9c7a) job=X273/direct ;;
             X261:3187573) job=X261/targets
               cache_job=33321193
               cache_root=$repo/../out/X263/quartic
               grep -Fq "Target checks X263 3aab0e3" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X263\/quartic 3aab0e3[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X274:8fa270f) job=X274/direct ;;
             X272:4644005) job=X272/eighth ;;
             X254:af7e725) job=X254/prod ;;
             X271:d5f10ec) job=X271/direct ;;
             X273:ab47aa8) job=X273/retry
               cache_job=33331043
               cache_root=$repo/../out/X273/direct

               attempt=$(sed -n "s/^X273\/direct 1ab9c7a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X272:ffdba08) job=X272/right ;;
             X229:fbab67f) job=X229/det
               cache_job=33315515
               cache_root=$repo/../out/X229/joint

               attempt=$(sed -n "s/^X229\/joint 5c68d40[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X245:4035d0c) job=X245/trim
               cache_job=33313838
               cache_root=$repo/../out/X245/q5

               attempt=$(sed -n "s/^X245\/q5 94d8a1a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X275:3cda252) job=X275/mixed ;;
             X281:b498ae9) job=X281/direct ;;
             X270:dd02ce8) job=X270/bounded
               cache_job=33313838
               cache_root=$repo/../out/X245/q5

               attempt=$(sed -n "s/^X245\/q5 94d8a1a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X282:b5cfcce) job=X282/direct
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X254:6a1dd4d) job=X254/pair
               cache_job=33337154
               cache_root=$repo/../out/X254/prod
               grep -Fq "Target checks X254 af7e725" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X254\/prod af7e725[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X272:9f19ad1) job=X272/right2
               cache_job=33341383
               cache_root=$repo/../out/X272/right
               grep -Fq "DUE TO TIME LIMIT" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right ffdba08[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X271:1db30a1) job=X271/direct2
               cache_job=33341256
               cache_root=$repo/../out/X271/direct
               grep -Fq "Detected 1 oom_kill" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X271\/direct d5f10ec[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X282:d894257) job=X282/corrected
               cache_job=33350317
               cache_root=$repo/../out/X282/direct
               grep -Fq "test false = true" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X282\/direct b5cfcce[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X274:afd6075) job=X274/shared
               cache_job=33342434
               cache_root=$repo/../out/X274/direct
               grep -Fq "oom_kill event" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X274\/direct 8fa270f[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X273:47f5d04) job=X273/shared
               cache_job=33331043
               cache_root=$repo/../out/X273/direct

               attempt=$(sed -n "s/^X273\/direct 1ab9c7a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X286:7181fbe) job=X286/extra
               cache_job=33353090
               cache_root=$repo/../out/X272/right2
               grep -Fq "oom_kill event" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X272:2d499bb) job=X272/orders
               cache_job=33348417
               cache_root=$repo/../out/X272/eighth
               grep -Fq "Target checks X272 4644005" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/eighth 4644005[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X292:a05f818) job=X292/tilt
               cache_job=33341256
               cache_root=$repo/../out/X271/direct
               grep -Fq "Detected 1 oom_kill" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X271\/direct d5f10ec[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X290:21ace4b) job=X290/faces
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X291:ec40c7a) job=X291/linear
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X290:326bbdd) job=X290/lift
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X291:c5a4959) job=X291/combo
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X290:a2e27d4) job=X290/cleared
               cache_job=33370356
               cache_root=$repo/../out/X290/faces
               grep -Fq "Target checks X290 21ace4b" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X290\/faces 21ace4b[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X291:f97370e) job=X291/indicial
               cache_job=33370357
               cache_root=$repo/../out/X291/linear
               grep -Fq "Target checks X291 ec40c7a" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X291\/linear ec40c7a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X261:0e78989) job=X261/pole
               cache_job=33321193
               cache_root=$repo/../out/X263/quartic
               grep -Fq "Target checks X263 3aab0e3" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X263\/quartic 3aab0e3[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X257:36ff150) job=X257/fiveSteps
               cache_job=33285112
               cache_root=$repo/../out/X257/c42
               grep -Fq "Target checks X257 045294c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X257\/c42 045294c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X290:2af08d3) job=X290/unit
               cache_job=33392957
               cache_root=$repo/../out/X290/cleared
               grep -Fq "Target checks X290 a2e27d4" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X290\/cleared a2e27d4[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X286:6480b3f) job=X286/secondary
               cache_job=33359854
               cache_root=$repo/../out/X272/right2
               grep -Fq "Target checks X272 9f19ad1" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X291:e9f2289) job=X291/corrections
               cache_job=33392397
               cache_root=$repo/../out/X291/combo
               grep -Fq "Target checks X291 c5a4959" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X291\/combo c5a4959[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X273:a49849e) job=X273/stages
               cache_job=33358756
               cache_root=$repo/../out/X273/shared
               grep -Fq 'X273/shared 47f5d04' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/ClockProfileCached.olean" ;;
             X289:e026d4c) job=X289/jets
               cache_job=33392957
               cache_root=$repo/../out/X290/cleared
               grep -Fq "Target checks X290 a2e27d4" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X290\/cleared a2e27d4[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X289:8b4437e) job=X289/initial
               cache_job=33392957
               cache_root=$repo/../out/X290/cleared
               grep -Fq "Target checks X290 a2e27d4" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X290\/cleared a2e27d4[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X295:1a8f0bc) job=X295/rows
               cache_job=33359854
               cache_root=$repo/../out/X272/right2
               grep -Fq "Target checks X272 9f19ad1" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X291:4570e53) job=X291/integer
               cache_job=33396372
               cache_root=$repo/../out/X291/corrections
               attempt=$(sed -n "s/^X291\/corrections e9f2289[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockOrdinaryPoleState.olean" ;;
             X289:c87260f) job=X289/steep
               cache_job=33392957
               cache_root=$repo/../out/X290/cleared
               grep -Fq "Target checks X290 a2e27d4" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X290\/cleared a2e27d4[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X295:c17546c) job=X295/application
               cache_job=33359854
               cache_root=$repo/../out/X272/right2
               grep -Fq "Target checks X272 9f19ad1" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X289:bf36b04) job=X289/residue
               cache_job=33396655
               cache_root=$repo/../out/X289/jets
               grep -Fq 'X289/jets e026d4c' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockPhaseSlots.olean" ;;
             X273:8aa214f) job=X273/stages2
               cache_job=33358756
               cache_root=$repo/../out/X273/shared
               grep -Fq 'X273/shared 47f5d04' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/ClockProfileCached.olean" ;;
             X261:fbed7e3) job=X261/normal
               cache_job=33362312
               cache_root=$repo/../out/X261/targets
               grep -Fq 'X261/targets 3187573' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Data/TransverseInvRawTangent.olean" ;;
             X289:6f9e7e7) job=X289/small
               cache_job=33396655
               cache_root=$repo/../out/X289/jets
               grep -Fq 'X289/jets e026d4c' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockPhaseSlots.olean" ;;
             X289:f9ddde5) job=X289/allRows
               cache_job=33398366
               cache_root=$repo/../out/X289/residue
               grep -Fq 'X289/residue bf36b04' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockPhaseSlots.olean" ;;
             X293:40ec621) job=X293/frame ;;
             X294:1de1056) job=X294/order ;;
             X293:3924057) job=X293/frameLog
               cache_job=33359854
               cache_root=$repo/../out/X272/right2
               grep -Fq "Target checks X272 9f19ad1" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X289:cde1051) job=X289/direct
               cache_job=33399723
               cache_root=$repo/../out/X289/allRows
               grep -Fq 'X289/allRows f9ddde5' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockPhaseSlots.olean" ;;
             X291:0f788ea) job=X291/divergent
               cache_job=33397525
               cache_root=$repo/../out/X291/integer
               attempt=$(sed -n "s/^X291\/integer 4570e53[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockOrdinaryPoleIntegerCheck.olean" ;;
             X289:b332986) job=X289/conclusion
               cache_job=33399723
               cache_root=$repo/../out/X289/allRows
               grep -Fq 'X289/allRows f9ddde5' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockPhaseSlots.olean" ;;
             X273:abcd6dc) job=X273/symbolic
               cache_job=33358756
               cache_root=$repo/../out/X273/shared
               grep -Fq 'X273/shared 47f5d04' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/ClockProfileCached.olean" ;;
             X304:4688d68) job=X304/section
               cache_job=33359854
               cache_root=$repo/../out/X272/right2
               grep -Fq "Target checks X272 9f19ad1" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X272\/right2 9f19ad1[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X305:768625e) job=X305/series ;;
             X306:cd78af9) job=X306/endpoint ;;
             X296:72ba49a) job=X296/rows ;;
             X304:1188c4f) job=X304/prepared
               cache_job=33405668
               cache_root=$repo/../out/X304/section
               grep -Fq 'X304/section 4688d68' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgFastConicChart.olean" ;;
             X291:1f4912d) job=X291/fourRows
               cache_job=33403263
               cache_root=$repo/../out/X291/divergent
               grep -Fq 'X291/divergent 0f788ea' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockOrdinaryPoleDivergentPlan.olean" ;;
             X289:d5be35b) job=X289/subs
               cache_job=33403686
               cache_root=$repo/../out/X289/conclusion
               grep -Fq 'X289/conclusion b332986' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockZeroPlaceSigned.olean" ;;
             X300:58c7a77) job=X300/rows ;;
             X299:40597a5) job=X299/rows ;;
             X301:b72b442) job=X301/rows
               cache_job=33408596
               cache_root=$repo/../out/X304/prepared
               grep -Fq "Target checks X304 1188c4f" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X304\/prepared 1188c4f[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X297:df4893c) job=X297/rows
               cache_job=33407643
               cache_root=$repo/../out/X296/rows
               grep -Fq "Target checks X296 72ba49a" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X296\/rows 72ba49a[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X301:8219824) job=X301/rows2
               cache_job=33411049
               cache_root=$repo/../out/X301/rows
               grep -Fq 'X301/rows b72b442' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ConstantTiltExampleLaurent.olean" ;;
             X289:477267b) job=X289/disk
               cache_job=33409367
               cache_root=$repo/../out/X289/subs
               grep -Fq 'X289/subs d5be35b' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockZeroPlaceSlowInput.olean" ;;
             X271:0cce738) job=X271/index
               cache_job=33341256
               cache_root=$repo/../out/X271/direct
               grep -Fq 'X271/direct d5f10ec' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarCompute.olean" ;;
             X262:0607579) job=X262/impact
               cache_job=33402889
               cache_root=$repo/../out/X292/tilt
               grep -Fq "Target checks X292 a05f818" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X292\/tilt a05f818[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X271:a37c6df) job=X271/grouped
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X292:0607579) job=X292/grouped
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X272:c357c55) job=X272/grouped
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X291:1b6575d) job=X291/balanced
               cache_job=33403263
               cache_root=$repo/../out/X291/divergent
               grep -Fq 'X291/divergent 0f788ea' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Lib/ClockOrdinaryPoleDivergentPlan.olean" ;;
             X271:03c97a8) job=X271/split
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X257:36d025c) job=X257/fiveKeys
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X245:36d025c) job=X245/pretrim
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X309:2a6e901) job=X309/reads
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X273:d94bb28) job=X273/parameter
               cache_job=33358756
               cache_root=$repo/../out/X273/shared
               grep -Fq 'X273/shared 47f5d04' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/ClockProfileCached.olean" ;;
             X308:4fccae1) job=X308/balanced
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X272:4cf858b) job=X272/reads
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X299:a5e4a00) job=X299/witnesses
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X273:400897f) job=X273/integrated
               cache_job=33424951
               cache_root=$repo/../out/X273/parameter
               grep -Fq 'X273/parameter d94bb28' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-1/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/ClockProfileSteps.olean" ;;
             X270:0b6cd0c) job=X270/joint
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X291:c3f6d54) job=X291/ordinary
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X245:95f28bb) job=X245/harmonic
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X254:95f28bb) job=X254/endpoints
               cache_job=33417896
               cache_root=$repo/../out/X262/impact
               grep -Fq 'X262/impact 0607579' "$cache_root/slurm-$cache_job.out"
               cache=$cache_root/run-$cache_job-0/project/lean-pressure
               test -s "$cache/.lake/build/lib/lean/QS/Proofs/AlgStarField.olean"
               grep -Fq 'Lake freshness probe exit 3' "$cache_root/slurm-$cache_job.out" ;;
             X270:95f28bb) job=X270/clock
               cache_job=33458156
               cache_root=$repo/../out/X270/joint
               grep -Fq "Target checks X270 0b6cd0c" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X270\/joint 0b6cd0c[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X299:b59fccc) job=X299/application
               cache_job=33459110
               cache_root=$repo/../out/X254/endpoints
               grep -Fq "Target checks X254 95f28bb" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X254\/endpoints 95f28bb[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X310:5b52491) job=X310/section
               cache_job=33517375
               cache_root=$repo/../out/X270/clock
               grep -Fq "Target checks X270 95f28bb" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X270\/clock 95f28bb[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X310:20d4375) job=X310/clock
               cache_job=33517375
               cache_root=$repo/../out/X270/clock
               grep -Fq "Target checks X270 95f28bb" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X270\/clock 95f28bb[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X261:fc8f27f) job=X261/combined
               cache_job=33398643
               cache_root=$repo/../out/X261/normal
               grep -Fq "Target checks X261 fbed7e3" "$cache_root/slurm-$cache_job.out"
               attempt=$(sed -n "s/^X261\/normal fbed7e3[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
               [[ $attempt =~ ^[0-9]+$ ]]
               cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure ;;
             X261:1c07432) job=X261/stage2
               # Stage 2 only, from the build of the failed fc8f27f attempt. Lake checks freshness.
               cache_job=33577967
               cache_root=$repo/../out/X261/combined
               grep -Fqx "X261/combined fc8f27f1422e2edb5eb3c2c93e924436a83b3f40, attempt run-$cache_job-3" "$cache_root/slurm-$cache_job.out"
               grep -Fq "Built QS.Data.TransverseInvScaledRows" "$cache_root/run-$cache_job-3/X261-build.log"
               cache=$cache_root/run-$cache_job-3/project/lean-pressure ;;
             X251:cddfb51) job=X251/section ;;
           esac ;;
  *) exit 2 ;;
esac
if [[ ${4:-} == retry-quartic ]]; then
  [[ $1 == X219 && ${2:0:7} == 7013569 ]]
  cache_job=33138849
  cache_root=$repo/../out/$job
  cache=$cache_root/run-$cache_job-1/project/lean-pressure
  grep -Fq "$job $2, attempt run-$cache_job-1" "$cache_root/slurm-$cache_job.out"
fi
# Retry after the scratch file quota interrupted three builds. Reuse
# completed dependencies in a private copy and let Lake check freshness.
if [[ ${4:-} == retry-quota ]]; then
  case "$1:${2:0:7}" in
    X225:5483043) cache_job=33138882 ;;
    X227:be732a7) cache_job=33138840 ;;
    X241:951d220) cache_job=33138839 ;;
    *) exit 2 ;;
  esac
  cache_root=$repo/../out/$job
  if [[ $1 == X241 ]]; then
    cache_root=$repo/../out/X241/waves
    grep -Fq "Target checks X241 e373088" "$cache_root/slurm-$cache_job.out"
  else
    grep -Fq "$job $2, attempt run-$cache_job-0" "$cache_root/slurm-$cache_job.out"
  fi
  cache=$cache_root/run-$cache_job-0/project/lean-pressure
fi
out=$repo/../out/$job/run-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
mkdir "$out"
echo "$job $2, attempt $(basename "$out")"
cd "$out"
test "$(git get-tar-commit-id <"$input.tar")" = "$2"
# An optional second filesystem has its own file quota. Leave logs and
# the per-attempt path where the existing collection scripts expect them.
if [[ ${5:-} == pool ]]; then
  parent=$HOME/orcd/pool/orch/out/$job
  mkdir -p "$parent"
  work=$parent/$(basename "$out")
  mkdir "$work"
  mkdir "$work/project"
  ln -s "$work/project" project
  echo "Private project in pool/out/$job/$(basename "$out")"
else
  mkdir project
fi
join=0
if [[ $1:$2:${3:-} == X261:375a79e300c0ad833744e41048a784043860a3d0:final ]]; then
  # The login-node preflight uses this same source archive and cache selection.
  join=1
  cache_job=33517375
  (cd project && python3 -B "$repo/swarm/ORCH/cluster/pressure_join.py" "$repo" --install)
  cd project/lean-pressure
  ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
else
  if [[ $1:$2:${3:-} == X261:621db2ed122a3fef67b5cd575a0cc8147b8bd3c6:final ]]; then
    # X261's join repair: start from the build of the failed 375a79e audit. Lake checks freshness.
    cache_job=33701935
    cache_root=$repo/../out/ORCH/checkX261
    grep -Fqx "ORCH/checkX261 375a79e300c0ad833744e41048a784043860a3d0, attempt run-$cache_job-0" "$cache_root/slurm-$cache_job.out"
    cache=$cache_root/run-$cache_job-0/project/lean-pressure
  fi
  if [[ $1:${3:-} == M282:audit ]]; then
    # R25's batch (swarm with M282, M318 and X323): start from X315's weights project, the build of
    # run-33707756-0 with X315's retyped modules. Lake checks freshness.
    cache_job=33835183
    cache_root=$repo/../out/X315/weights
    grep -Fq "X315 weights pairs 8ba1846b9b0d9fc16695928aaf64f0a3793fc61f passed." "$cache_root/slurm-$cache_job.out"
    cache=$cache_root/run-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f/project/lean-pressure
  fi
  if [[ ${4:-} == r25 ]]; then
    # R25 after batch25 (21 Dec): start from the verified build of run 33884030-0, the check of 7f753b7 that
    # PASSED. Its project is in pool, its logs in scratch. Copy its build, never build in it; Lake checks freshness.
    cache_job=33884030
    cache_root=$repo/../out/ORCH/checkM282
    grep -Fqx "Integrated check M282 7f753b7148cf1cae346418573acc7bb639f5dcf1 passed." "$cache_root/slurm-$cache_job.out"
    grep -qx '  PASS' "$cache_root/run-$cache_job-0/check.log"
    cache=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-$cache_job-0/project/lean-pressure
  fi
  tar -xf "$input.tar" -C project
  cd project/lean-pressure
  for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$f"; done
  for f in QS/Lib/PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}.lean; do cmp "$cache/$f" "$f"; done
  mkdir .lake
  ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
  cp -a "$cache/.lake/build" .lake/
fi
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${SLURM_CPUS_PER_TASK:-4}"
lean --version
echo "Project cache $cache_job, $LEAN_NUM_THREADS threads, address limit (KiB) $(ulimit -v)"
if [[ ${3:-audit} == targets ]]; then
  exec bash "$repo/swarm/ORCH/cluster/pressure_targets.sh" "$1" "$2" "$out"
fi
if (( join )); then
  for module in QS.Data.QuarticRigidityFullFifth QS.Proofs.QuarticRigidityHalfLast; do
    echo "Building $module with one thread"
    LEAN_NUM_THREADS=1 /usr/bin/time -f 'wall %e s, user %U s, system %S s, largest process RSS %M KiB' \
      lake build "$module" >"$out/$module.log" 2>&1 || { tail -60 "$out/$module.log"; exit 1; }
    tail -2 "$out/$module.log"
  done
fi
rc=0
/usr/bin/time -f 'check wall %e s, user %U s, system %S s, largest process RSS %M KiB' ./check.sh >"$out/check.log" 2>&1 || rc=$?
cat "$out/check.log"
if (( rc != 0 )); then
  for f in .lake/check/{build,axioms}.log; do
    if [[ -f $f ]]; then grep -i -A3 'error:' "$f" |tail -30 || true; fi
  done
  exit "$rc"
fi
grep -qx '  PASS' "$out/check.log"
if [[ ${3:-audit} == final ]]; then
  python3 "$repo/swarm/ORCH/pressure_final.py" >"$out/FinalTypes.lean"
  lake env lean -DautoImplicit=false --stdin <"$out/FinalTypes.lean"
  echo "Verified all 44 statements and 44 witnesses at their frozen types without admissions."
fi
echo "Integrated check $1 $2 passed."
