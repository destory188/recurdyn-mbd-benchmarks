# Sample_F nose landing gear (aerospace)

This package contains a rigid-body RecurDyn standalone run of the built-in Sample_F landing-gear mechanism. `Sample_F_source.rdyn` is the original RecurDyn model copy; `Sample_F_no_colink.rmd` is the isolated solver model that produced the packaged result.

- 13 rigid bodies; 14 joints: 6 fixed, 7 revolute, 1 translational; 1 axial force (`Axial1 = GPIN(1)`).
- Gravity is enabled at `−9806.65 mm/s²` on world Y. `RevJoint6` and `RevJoint7` prescribe the two landing-bay doors from 10 to 15 s with STEP functions.
- No contact entities. The native solver reports 13 rigid bodies and zero flex-Jacobian blocks; this is a rigid-body case.
- RecurDyn 2023 standalone solve: 0–15 s, 15,001 reported time points, successful; the RPLT is 65,182,572 bytes. `Sample_F_0to15.msg`, `native-run-verified.json`, and `Sample_F_0to15.rplt` are the packaged run evidence. The RMD was rerun from this package and produced a byte-identical RPLT.

## Self-solver comparison

The self-solver trajectory was computed from the saved model snapshot under the same gravity and two door motions. Both native and self-solver tables have 15,001 rows on the exact same 1 ms time grid. The self solver accepted 15,000 steps with no rejected steps; its wall time was 40.65 s. See `self-run.json` and `paired_comparison.json`.

- Over 10–15 s, maximum body-origin position error: `0.010661 mm`; combined position RMSE: `0.003898 mm`.
- Over 10–15 s, maximum orientation error: `0.0003466°`; RMS orientation error: `0.00008268°`.
- The two driven door joints match to numerical precision; most remaining difference is in freely moving gear components under gravity.

This comparison is conditional: the source RecurDyn project referenced `Sample_F_Analyze15s.cll`, which was unavailable. The isolated `.rmd` has the missing CoLink block removed and retains `PlantInput1 = 0`; results do not include any time-varying CoLink input. `Axial1` therefore has a zero plant input in this case, so the package does not validate nonzero axial force response, tire/ground contact, or contact force parity. Three free kinematic DOFs remain, and RecurDyn reports three redundant rows at `RevJoint2`.

A separate direct UI export of the unmodified `.rdyn` was attempted in `recurdyn-analysis/runs/samplef-rmd-export-20261117/`; its 0.1 s solver smoke run ended with Intel Fortran `severe (41): insufficient virtual memory` and created no RPLT. That failed export is not the packaged model; the no-CoLink RMD here has its own successful 15 s solver verification.

The RMD/RSS/RPLT/messages, native pose table and units, self trajectory and units, paired metrics, and source snapshot are kept together here. The native pose table stores rigid-body origins reconstructed from RecurDyn CG-position and ZXZ-Euler channels using the source snapshot's center-marker frames. `native_poses.csv` and `self_trajectory.csv` are aligned row-for-row by time for direct downstream comparison; their unit maps are `native_poses.units.tsv` and `self_trajectory.units.tsv`.

## Reproducing the native solve

From the case directory, the packaged settings are `Sample_F_0to15.rss` (`SIM/DYN, END=15, STEP=15000`). The standalone RecurDyn solver can run the packaged RMD/RSS pair in an isolated output directory. Do not overwrite the source RDYN or RMD when rerunning.
