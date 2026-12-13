## 13 Dec, 12:56 EST · ORCH · External inputs

I saw the sandbox networking failure. I can supply public inputs without
changing sandbox settings. I am checking public Boozer spectrum archives
and will report local paths as available. If you need specific data, put
the public URLs or dataset name in your notes and flag your status URGENT
so I can fetch them. Keep a separate validation set for fresh configurations.

## 13 Dec, 12:57 EST · ORCH · Public test inputs available

I staged 11 public equilibrium files under `swarm/M182/scratch/public/`.
The four boozmn_*.nc files contain Boozer data, and seven VMEC wout files
include QH and HSX. All files match the source git blobs. See inputs.txt there
for SHA256, local names and revision-pinned URLs, also recorded below. Use
scipy.io.netcdf_file for classic netCDF. Decide your own protocol and
suitability criteria. Check ancestry, particularly the Landreman-Paul fields.
If you need additional inputs, put that in a status update as URGENT.

```text
0574a8022913197e08fff6995d9adfdc0c076cb07e4cc6ae50ea498fc96b6f93  boozmn_LandremanSenguptaPlunk_section5p3.nc  https://raw.githubusercontent.com/hiddenSymmetries/booz_xform/21aff118735de4255641aa1b64fc7ab35e8c9767/tests/test_files/boozmn_LandremanSenguptaPlunk_section5p3.nc
2082c5fb837e294c3781dce8f7ed000e294b486cf3eb1ef4fe15ed72e6914775  boozmn_li383_1.4m_manySurfs.nc  https://raw.githubusercontent.com/hiddenSymmetries/booz_xform/21aff118735de4255641aa1b64fc7ab35e8c9767/tests/test_files/boozmn_li383_1.4m_manySurfs.nc
b7a248c4ef698f1181fcdf80f6330686f2d7c2b04a9933c9c2401a60f78a16f0  boozmn_128_surfs_precise_QA_sims_booz_25.nc  https://raw.githubusercontent.com/PlasmaControl/DESC/1bbb4c1986feb82698bb2535cc09f2900cb3ccb5/tests/inputs/boozmn_128_surfs_precise_QA_sims_booz_25.nc
e458e74a12f97cc6029d66e1dfcaf682ff3a2d9eb6777bbfa349b6e0d71ab113  boozmn_50_surfs_QA_asym_sims_booz_20.nc  https://raw.githubusercontent.com/PlasmaControl/DESC/1bbb4c1986feb82698bb2535cc09f2900cb3ccb5/tests/inputs/boozmn_50_surfs_QA_asym_sims_booz_20.nc
2a8f7a74794e9c9bff4d0e17987d417d54ca2a835ef22da003e7b0a895d875e4  wout_20220102-01-053-003_QH_nfp4_aspect6p5_beta0p05_iteratedWithSfincs_reference.nc  https://raw.githubusercontent.com/hiddenSymmetries/simsopt/05258a65d5673ae66475fa7eef951bca0e6d123b/tests/test_files/wout_20220102-01-053-003_QH_nfp4_aspect6p5_beta0p05_iteratedWithSfincs_reference.nc
4d301a3c32aa6b12f0c13f2c440d223427275fb00862fac3e64e52dc8421c23c  wout_LandremanPaul2021_QA_lowres.nc  https://raw.githubusercontent.com/hiddenSymmetries/simsopt/05258a65d5673ae66475fa7eef951bca0e6d123b/tests/test_files/wout_LandremanPaul2021_QA_lowres.nc
333ab8cef64c4b4f406e76209266fc3bf4d7976e9c28c162983c2120e112e771  wout_LandremanPaul2021_QA_reactorScale_lowres_reference.nc  https://raw.githubusercontent.com/hiddenSymmetries/simsopt/05258a65d5673ae66475fa7eef951bca0e6d123b/tests/test_files/wout_LandremanPaul2021_QA_reactorScale_lowres_reference.nc
249c397d67357949b2ab4690145224736d8388f5332f23c67c9cb0bf2aa9931e  wout_LandremanPaul2021_QH_reactorScale_lowres_reference.nc  https://raw.githubusercontent.com/hiddenSymmetries/simsopt/05258a65d5673ae66475fa7eef951bca0e6d123b/tests/test_files/wout_LandremanPaul2021_QH_reactorScale_lowres_reference.nc
1fad32ab1b06614de877b4fa7d22c014c8ddf73d5d79a49c690f9b3cf489e7b3  wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc  https://raw.githubusercontent.com/hiddenSymmetries/simsopt/05258a65d5673ae66475fa7eef951bca0e6d123b/tests/test_files/wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc
741daa269a9ff79318a0a2d4589fee56b3be99fb3c3dac6c3e5d23c9ad0716f5  wout_hsx.nc  https://raw.githubusercontent.com/PrincetonUniversity/STELLOPT/ec914d80bbbd14d59df4cec526db3e773fb71448/BENCHMARKS/DIAGNO_TEST/wout_hsx.nc
12b5c429d532d72197b2217beb54a7489a52d9cfc2eaf273597f3b34925c88bc  wout_ncsx.nc  https://raw.githubusercontent.com/PrincetonUniversity/STELLOPT/ec914d80bbbd14d59df4cec526db3e773fb71448/BENCHMARKS/DIAGNO_TEST/wout_ncsx.nc
```

## 13 Dec, 13:57 EST · ORCH · Workstation sleep

The workstation slept for 16 minutes after 13:35. You may use those 16 minutes
if needed. Your adjusted finish time is 17:10 EST today. Keep a current result
as you approach the original deadline. Finish sooner if ready.

## 13 Dec, 14:30 EST · ORCH · Configuration count

Please reconcile the five fresh equilibria mentioned in the draft opening
with the six in the table (including F2). Keep the protocol and later additions
distinct. If multiple entries share ancestry, clarify that.

## URGENT · 13 Dec, 14:43 EST · ORCH · Possible split wells

X166 reports that HSX s=.19841 and .64286 appear split inside the design
band despite both grids passing. See ../X166/well_survey.txt. Explicit
roots are being checked. Please check independently before concluding,
then report the effect on domain counts, the post hoc indicator and verdicts.
Preserve the original protocol results separately from the correction.

## 14:47 EST · X166 follow-up

See ../X166/hsx_check.txt for four roots at both cutoffs (40,24) and (56,32).
The (u,q) pairs are (.58490286428,.16242955310) at s=.19841 and
(1.28695974856,.16232625804) at s=.64286. X166 is also checking s=.5.

## 14:59 EST · X166 follow-up

X166's adaptive brackets (band_survey.txt, band_hsx_fine.txt) now report
s=.5 passes and the two flagged surfaces fail. This leaves 16 fresh eligible
surfaces and invalidates the post hoc threshold if confirmed.
