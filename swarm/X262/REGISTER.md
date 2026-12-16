# Pressure input register handoff

Job 33300010 passed on `7d02856`. The fourteen obsolete files were removed
in `31eb6b4`, and all 25 hashes below were verified after removal.

For ORCH at integration, replace the 14 RowLift rows
and three PressureInputRow3Data rows in place. Only their hashes change.
Replace all 16 PressureQuartic rows with the eight below. The DataE and
KeyDataM paths remain in use. The optional block experiment runs only in
a disposable copy and has no committed output.

Run the generators in table order in a disposable checkout, once per
distinct command. [The isolated replay](replay.sh) also checks the previous
literals and the guarded experiment. Each quartic table has a scale `_N`
and an ordered list `_T`. Lean checks the keys used by the pilot proof.
[The complete replay](../../lean-pressure/cert/M220/RouteM213.lean)
checks both corrections on all keys and reuses the checks of their applications.

## Replacement rows

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Data/RowLiftBase.lean` | `QS.RowLift`: `nvars`, `i_k`, `i_ki`, `i_nu`, `i_ni`, `rate_k`, `rate_ki`, `rate_x`, `rate_P0`, `rate_P1`, `rate_P2`, `rate_P3`, `rate_P4`, `rate_P5`, `rate_T0`, `rate_T1`, `rate_T2`, `rate_T3`, `rate_T4`, `rate_T5`, `rate_a`, `rate_b`, `rate_c`, `rate_d`, `rates`, `consts`, `guardK`, `guardN` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | 3c6312efe929efd7acb7e1956d6bd069ee220a0c4664df202132060c25dbe16f |
| `QS/Data/RowLiftJetC32.lean` | `QS.RowLift`: `jet_C32_0` … `jet_C32_1` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | a071df0366c89c2e8b07f9bc09b16e3e6d663bb42f21a475278682324bb32ee5 |
| `QS/Data/RowLiftJetC.lean` | `QS.RowLift`: `jet_C_0` … `jet_C_2` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | b33c9d1d3f7531f34ddc801fa0390dce93b3a620c224048622e8958c9bbf7958 |
| `QS/Data/RowLiftJetQ2.lean` | `QS.RowLift`: `jet_Q2_0` … `jet_Q2_4` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | caa29f09dcaeb78ccf3382f077a4378e0d91ba78b572ea076af3825efa0761fe |
| `QS/Data/RowLiftJetQ3.lean` | `QS.RowLift`: `jet_Q3_0` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | 3c0d1e59fae40db52191bf6ec957b08a248988ca9d0340082ac4f5d3c0a696c9 |
| `QS/Data/RowLiftJetM.lean` | `QS.RowLift`: `jet_M_0` … `jet_M_1` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | 1d592a1cf3fc1be50ecfab1022f02ef948ee9ba80e049308c30f63e39102f71c |
| `QS/Data/RowLiftJetC43.lean` | `QS.RowLift`: `jet_C43_0` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | 04cdbd63c555cff60dade02e1d030fc580764232bd35134df32b0db9e88729ae |
| `QS/Data/RowLiftJetN.lean` | `QS.RowLift`: `jet_N_0` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`) | draft M190 | 0973e5b995223c1ce2c63b7a339a5ea251e953f5640d98454ab24f9b8d535550 |
| `QS/Data/RowLiftMultC.lean` | `QS.RowLift`: `mult_C_0` … `mult_C_4` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked with the jets by `decide +kernel` in `QS/Lib/RowLiftRow*`; the coefficients of the statements `row_*`) | draft M200 | a0b90e5c113748745be61d99babd0fc7640fe653391ccee01d605b52c7a8bc60 |
| `QS/Data/RowLiftLauC.lean` | `QS.RowLift`: `lauS_C`, `lauT_C`, `spec_C` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` (`checkLaurent`) in `QS/Lib/RowLiftRow*`) | draft M200 | 98d9ced37848805d2e9f3558f1b89099d824e5d539dd7a29620b79c802595f45 |
| `QS/Data/RowLiftMultM.lean` | `QS.RowLift`: `mult_M_0` … `mult_M_6` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked with the jets by `decide +kernel` in `QS/Lib/RowLiftRow*`; the coefficients of the statements `row_*`) | draft M200 | 03ac758b25e78575a7984d58439df26d37380373232e7ac6e599110c2cde1ddf |
| `QS/Data/RowLiftLauM.lean` | `QS.RowLift`: `lauS_M`, `lauT_M`, `spec_M` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` (`checkLaurent`) in `QS/Lib/RowLiftRow*`) | draft M200 | f50653e8ba578d1b9b1364ced1d2a8577db0142e4585a2830a3091cdb5b623a5 |
| `QS/Data/RowLiftMultN.lean` | `QS.RowLift`: `mult_N_0` … `mult_N_28` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked with the jets by `decide +kernel` in `QS/Lib/RowLiftRow*`; the coefficients of the statements `row_*`) | draft M200 | b1d6398e1e287d7ef74ec95232dcee98572274ec60bde5971ff4feee22d24c77 |
| `QS/Data/RowLiftLauN.lean` | `QS.RowLift`: `lauS_N`, `lauT_N`, `spec_N` (and any `_c` chunks) | `swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit` (from `swarm/X162/cartesian.py`, `swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked by `decide +kernel` (`checkLaurent`) in `QS/Lib/RowLiftRow*`) | draft M200 | 6cd202e4f2a6a046a44cb0778969641b0b5b5b366c837864c58fa56b1832dc39 |
| `QS/Data/PressureInputRow3Data.lean` | `QS.PressureInput.Data`: the tables `x2N`, `x2L`, `x2T`, `tt`, `a3`, `b3`, `pu3`, `pv3` (each `_N`, `_T`, and `_c` chunks) | `swarm/sw run M205 lean-pressure/gen/pressure_input_tables.py --emit` (mirror of `QS/Lib/PressureInput{Table,Sources,Shape,Pilot}.lean` with `QS/Data/RowLiftBase.lean`) | none (generated literal stages; each recomputed and compared by `decide +kernel` (`eqvO`, `eqvT`) in `QS/Lib/PressureInputRow3*`) | draft M205 | f54599cec5bba480f812c7793ee93627ac7cbbc9739b2ce50e4a6155c1d69608 |
| `QS/Data/PressureInputRow3DataW.lean` | `QS.PressureInput.Data`: the table `wxN`, `wxL`, `wxT` (each `_N`, `_T`, and `_c` chunks) | `swarm/sw run M205 lean-pressure/gen/pressure_input_tables.py --emit` (mirror of `QS/Lib/PressureInput{Table,Sources,Shape,Pilot}.lean` with `QS/Data/RowLiftBase.lean`) | none (generated literal stages; each recomputed and compared by `decide +kernel` (`eqvO`, `eqvT`) in `QS/Lib/PressureInputRow3*`) | draft M205 | bb0c3dfdec9a079aae5639d7e9061b892da00788c79696fd6adad93dd04078a1 |
| `QS/Data/PressureInputRow3DataX.lean` | `QS.PressureInput.Data`: the tables `pux`, `pvx` (each `_N`, `_T`, and `_c` chunks) | `swarm/sw run M205 lean-pressure/gen/pressure_input_tables.py --emit` (mirror of `QS/Lib/PressureInput{Table,Sources,Shape,Pilot}.lean` with `QS/Data/RowLiftBase.lean`) | none (generated literal stages; each recomputed and compared by `decide +kernel` (`eqvO`, `eqvT`) in `QS/Lib/PressureInputRow3*`) | draft M205 | 639673f4840b9f2904c4343ff60b2d77ba1806207ea645141fe88e42afd712a4 |
| `QS/Data/PressureQuarticDataA.lean` | `QS.PressureQuartic.Data` longitudinal correction `a4` of `beforeFree` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_tables.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKeyA` modulo `u⁴` and in full by `cert/M213/StageA.lean`) | draft X262 | d199fabe0a486406f5ee7793934d810a99fec215f7fa9e18a7c823f5d71f87fc |
| `QS/Data/PressureQuarticDataB.lean` | `QS.PressureQuartic.Data` Jacobian correction `b4` after applying `a4` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_tables.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKeyB` modulo `u³` and in full by `cert/M213/StageB.lean`) | draft X262 | 35a56c51d2c7945e8a11f0882e50b965034e7ae56737829d75c36838d5f0747f |
| `QS/Data/PressureQuarticDataWv.lean` | `QS.PressureQuartic.Data` components `wvN`, `wvL` of `W d F` modulo `u²` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_tables.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKey{WN,WL}` and `cert/M213/StagePv{WN,WL}.lean`) | draft X262 | 95fcb764d3fe41784c59bcf590ded4dbb3d27e8176e37ccb06dc727cdf543e2b |
| `QS/Data/PressureQuarticDataS.lean` | `QS.PressureQuartic.Data` dot product and density terms `pu{N,L,T,D}`, `pv{N,L,T,D}` for the two C₄₃ entries | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_tables.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticStageP{u,v}{N,L,T,D}` and `PressureQuarticFinal`) | draft X262 | ab056c78586b98282ead84e28c87a9496f9b7adab6707c00b242c269cd481d1b |
| `QS/Data/PressureQuarticDataE.lean` | `QS.PressureQuartic.Data` entries `pu04 = [v⁴] Pu d F`, `pv13 = [u v³] Pv d F` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_tables.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticFinal` by `puSum_check`, `pvSum_check` and `c43_final`) | draft X262 | 1be2e6857228119dbe9eb2105bb9e0e567acf51eeb681d0b15a93a784eb982e9 |
| `QS/Data/PressureQuarticKeyDataX.lean` | `QS.PressureQuartic.KeyData` components `xlYN`, `xlYL`, `xlYT` of `Xl d Y` modulo `u⁴` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_keys.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKey{XN,XL,XT}`) | draft X262 | 41cf8a0664edbee1287ea900ae7ca0155afefdfd3ebf33214874535ec65061f6 |
| `QS/Data/PressureQuarticKeyDataP.lean` | `QS.PressureQuartic.KeyData` terms `pa00` … `pa23` of `[u^i v^(4-i)] W(Y) · Xl(Y)` for `i ≤ 3` | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_keys.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKey{PN,PL,PT}`) | draft X262 | 2584a70fe4eaec093a865c88833750ad14b71b116925f9e76adad6c75e8ab088 |
| `QS/Data/PressureQuarticKeyDataM.lean` | `QS.PressureQuartic.KeyData` minors `mn0`, `mn1`, `mn2` of `(∂u Z, ∂v Z)` modulo `u³` through degree 3 | `swarm/sw run X262 lean-pressure/gen/pressure_quartic_keys.py --emit` | none (generated, checked by `decide +kernel` in `PressureQuarticKeyM`) | draft X262 | e968ba1816a6c8c13c42c1601d91ade7f7c606654bffcc3e2d1a2b7b17cf58ea |

## Removed paths

- `QS/Data/PressureQuarticDataA1.lean`
- `QS/Data/PressureQuarticDataA2.lean`
- `QS/Data/PressureQuarticDataB1.lean`
- `QS/Data/PressureQuarticDataB2.lean`
- `QS/Data/PressureQuarticDataSu.lean`
- `QS/Data/PressureQuarticDataSv.lean`
- `QS/Data/PressureQuarticDataWvN.lean`
- `QS/Data/PressureQuarticDataWvL.lean`
- `QS/Data/PressureQuarticKeyDataXN.lean`
- `QS/Data/PressureQuarticKeyDataXL.lean`
- `QS/Data/PressureQuarticKeyDataXT.lean`
- `QS/Data/PressureQuarticKeyDataPN.lean`
- `QS/Data/PressureQuarticKeyDataPL.lean`
- `QS/Data/PressureQuarticKeyDataPT.lean`
