# Future case intake

`ingest_case_candidates.py` scans user-selected local RecurDyn archives, removes exact RDYN duplicates by SHA-256, copies safe model/settings/reference inputs, and generates a compact manifest and Markdown index. Every newly added case is marked `candidate_unverified`; the script does not claim accuracy or speed.

Generated `.rplt` results, logs, backups, CAD source files, files over 100 MiB, and files with workstation-local paths are skipped. Source paths in public records are relative to the user-provided alias; machine absolute paths are never written.

## Preview

```powershell
python tools/ingest_case_candidates.py `
  --source landing09="D:\cases\landing09_adams_rd" `
  --source other="D:\cases\other_recurdyn_archive"
```

The default is a dry run. It prints only the number of unique candidates and skipped items.

## Copy and publish

```powershell
python tools/ingest_case_candidates.py `
  --source landing09="D:\cases\landing09_adams_rd" `
  --source other="D:\cases\other_recurdyn_archive" `
  --apply --publish
```

`--apply` copies candidate folders and writes `candidate_cases/candidate_manifest.json` plus `CANDIDATE_CASES.md`. `--publish` commits only the case index, candidate package, and intake tool to `main`; it refuses a non-`main` branch or pre-staged unrelated changes, then requires the exact text `PUBLISH` before pushing to the public GitHub repository.

If a source file contains a machine-specific path, inspect and sanitize that model manually before adding it. Never edit RecurDyn model payloads automatically as part of public intake.
