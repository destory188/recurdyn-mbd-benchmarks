# Public case-library release — 2026-12-10

- Repository: `destory188/recurdyn-mbd-benchmarks` (public, case-only).
- Contains 24 active RecurDyn benchmark models and one known-invalid diagnostic model.
- Case records and dual-solver comparison were prepared on 2026-12-09 using RecurDyn 2025 and Mechanism Lab local solver.
- Two exact duplicate cases and the non-runnable four-cylinder CAD source group are omitted from the public package.
- 47 generated `.rplt` files (about 1.43 GiB) are omitted; CSV reference curves and case inputs are kept where available.
- Model files were copied as-is. `validation_cases` style `-text` handling is used to preserve original line endings and model bytes.
- The private software repository and its solver source were not made public by this release.
- Content license: CC BY 4.0 for original benchmark materials contributed here; third-party notices and RecurDyn trademarks/software are excluded.

## Additional future-use candidates

An additional 29 unique RDYN variants from the landing gear archive and benchmark_models have been added under `candidate_cases/`. They are unverified and are explicitly excluded from the solver accuracy/speed conclusions. Four unit-probe models were withheld because their companion RMD files contain workstation-local absolute paths.
