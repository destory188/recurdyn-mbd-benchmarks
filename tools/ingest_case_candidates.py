#!/usr/bin/env python3
"""Curate additional RecurDyn case candidates without copying generated output."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, subprocess
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "candidate_cases"
ALLOW = {".rdyn", ".rmd", ".rss", ".req", ".con", ".ran", ".rpmx", ".icf", ".csv", ".tsv", ".png", ".md", ".txt", ".adm", ".acf", ".res", ".xmt_bin"}
DENY = {".rplt", ".msg", ".log", ".out", ".output", ".rbak", ".pyc", ".step", ".stp", ".stl", ".sldprt", ".sldasm", ".slddrw"}
LOCAL_PATH = re.compile(rb"(?i)[a-z]:\\[a-z0-9._ -]{1,64}\\[a-z0-9._ -]{1,64}\\")
MAX_FILE = 100 * 1024 * 1024

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def parse_sources(values: list[str]) -> list[tuple[str, Path]]:
    result = []
    for value in values:
        if "=" not in value:
            raise ValueError(f"source must be ALIAS=PATH: {value}")
        alias, raw = value.split("=", 1)
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", alias):
            raise ValueError(f"invalid source alias: {alias}")
        root = Path(raw).expanduser().resolve()
        if not root.is_dir():
            raise FileNotFoundError(root)
        result.append((alias, root))
    return result

def existing_hashes() -> set[str]:
    return {sha256(p) for p in REPO.rglob("*.rdyn") if ".git" not in p.parts}

def load_previous() -> list[dict]:
    path = OUT / "candidate_manifest.json"
    if not path.is_file():
        return []
    return json.loads(path.read_text(encoding="utf-8")).get("candidates", [])

def safe_file(path: Path) -> tuple[bool, str]:
    if path.suffix.lower() in DENY or path.suffix.lower() not in ALLOW:
        return False, "generated output or non-case asset"
    if path.stat().st_size > MAX_FILE:
        return False, "over 100 MiB file limit"
    with path.open("rb") as f:
        sample = f.read(min(path.stat().st_size, 32 * 1024 * 1024))
    if LOCAL_PATH.search(sample):
        return False, "contains a workstation-local absolute path"
    return True, ""

def scan(sources: list[tuple[str, Path]], known: set[str]) -> tuple[list[dict], list[dict]]:
    candidates, skipped = [], []
    seen = set(known)
    for alias, root in sources:
        for model in sorted(root.rglob("*.rdyn"), key=lambda p: p.as_posix().casefold()):
            if ".git" in model.parts or "__pycache__" in model.parts:
                continue
            digest = sha256(model)
            rel = model.relative_to(root).as_posix()
            if digest in seen:
                continue
            seen.add(digest)
            siblings = [p for p in model.parent.iterdir() if p.is_file()]
            blocked = [p.name for p in siblings if p.suffix.lower() == ".rmd" and LOCAL_PATH.search(p.read_bytes()[:32 * 1024 * 1024])]
            if blocked:
                skipped.append({"source": alias, "source_relative_path": rel, "sha256": digest, "reason": "companion RMD contains a workstation-local absolute path", "files": blocked})
                continue
            included = []
            for item in siblings:
                if item.suffix.lower() == ".rdyn" and item != model:
                    continue
                ok, reason = safe_file(item)
                if ok:
                    included.append(item)
                elif item.suffix.lower() in {".rdyn", ".rmd"}:
                    skipped.append({"source": alias, "source_relative_path": rel, "file": item.name, "reason": reason})
            if model not in included:
                skipped.append({"source": alias, "source_relative_path": rel, "sha256": digest, "reason": "model itself was excluded by the safety filter"})
                continue
            slug = re.sub(r"[^A-Za-z0-9._-]+", "_", model.stem).strip("._-")[:64] or "case"
            case_id = f"{alias}__{slug}__{digest[:8]}"
            candidates.append({
                "case_id": case_id,
                "source": alias,
                "source_relative_path": rel,
                "sha256": digest,
                "status": "candidate_unverified",
                "accuracy": "not measured",
                "speed": "not measured",
                "files": sorted(p.name for p in included),
                "folder": f"candidate_cases/{case_id}",
                "scanned_on": date.today().isoformat(),
            })
    return candidates, skipped

def write_index(rows: list[dict], skipped: list[dict]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "candidate_manifest.json").write_text(json.dumps({"generated_on": date.today().isoformat(), "candidate_count": len(rows), "candidates": rows, "skipped": skipped}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Additional RecurDyn case candidates", "", "These cases were found in local archives and are not independently solver-verified. No speed or accuracy claim is made. Generated `.rplt` files and machine-specific paths are excluded.", "", "| ID | Model | Source archive path (relative) | Status |", "|---|---|---|---|"]
    for row in rows:
        lines.append(f"| [{row['case_id']}](./{row['folder']}/CASE.md) | `{Path(row['source_relative_path']).name}` | `{row['source']}/{row['source_relative_path']}` | not verified |")
    lines.extend(["", f"Skipped candidates/files: {len(skipped)}. Reasons are in `candidate_manifest.json`; local absolute paths are never written to the public index.", ""])
    (REPO / "CANDIDATE_CASES.md").write_text("\n".join(lines), encoding="utf-8")

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", action="append", default=[], metavar="ALIAS=PATH", help="local source root; repeat for multiple archives")
    ap.add_argument("--apply", action="store_true", help="copy safe, unique candidates and write the compact index")
    ap.add_argument("--publish", action="store_true", help="after --apply, explicitly commit and push to public main")
    args = ap.parse_args()
    if args.publish and not args.apply:
        ap.error("--publish requires --apply")
    sources = parse_sources(args.source)
    previous = load_previous()
    known = existing_hashes()
    rows, skipped = scan(sources, known)
    merged = {row["sha256"]: row for row in previous}
    for row in rows:
        merged[row["sha256"]] = row
    final_rows = sorted(merged.values(), key=lambda r: r["case_id"])
    print(json.dumps({"new_candidates": len(rows), "total_indexed": len(final_rows), "skipped": len(skipped), "apply": args.apply}, ensure_ascii=False))
    if not args.apply:
        return 0
    for row in rows:
        alias, root = next((a, p) for a, p in sources if a == row["source"])
        source_folder = root / Path(row["source_relative_path"]).parent
        target = REPO / row["folder"]
        if target.exists():
            raise FileExistsError(target)
        target.mkdir(parents=True)
        for name in row["files"]:
            shutil.copy2(source_folder / name, target / name)
        record = [f"# {Path(row['source_relative_path']).name}", "", "- Status: candidate only; not independently solver-verified.", "- Accuracy: not measured.", "- Runtime: not measured.", f"- Source archive: `{row['source']}/{row['source_relative_path']}` (relative path only).", f"- Model SHA-256: `{row['sha256']}`.", "- Generated RecurDyn result files (`.rplt`, logs) are excluded from this package.", "- Files copied: " + ", ".join(f"`{n}`" for n in row["files"]), ""]
        (target / "CASE.md").write_text("\n".join(record), encoding="utf-8")
    write_index(final_rows, skipped)
    print(f"Wrote {len(rows)} candidates under {OUT} and updated CANDIDATE_CASES.md")
    if args.publish:
        branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=REPO, text=True).strip()
        if branch != "main":
            raise RuntimeError(f"Refusing public publish from branch {branch!r}; switch to main first")
        staged = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=REPO, text=True).strip()
        if staged:
            raise RuntimeError("Refusing to publish while unrelated files are already staged")
        print("This will publish candidate files to the public GitHub repository.")
        if input("Type PUBLISH to continue: ").strip() != "PUBLISH":
            print("Publish cancelled; local copy and index remain available.")
            return 0
        paths = ["README.md", "CASE_INDEX.md", "CANDIDATE_CASES.md", "RELEASE_NOTES_2026-12-10.md", "candidate_cases", "tools/ingest_case_candidates.py", "tools/README.md"]
        subprocess.run(["git", "add", "--", *paths], cwd=REPO, check=True)
        changed = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=REPO, text=True).strip()
        if not changed:
            print("No public case-library changes to publish.")
            return 0
        subprocess.run(["git", "commit", "-m", f"Add RecurDyn case candidates ({date.today().isoformat()})"], cwd=REPO, check=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=REPO, check=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
