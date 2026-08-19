#!/usr/bin/env python3
"""Fail-closed checks for the normalized ICML reproduction repository."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CANONICAL_EMAIL = "37579156+MachineLearning-Nerd@users.noreply.github.com"
FINAL_REPO = "https://github.com/MachineLearning-Nerd/icml26-causal-representation-optimal-compression-audit"
EXPECTED_BRANCHES = {
    "main",
    "audit/baseline-reproduction",
    "audit/c6-geodesic-scope",
    "audit/claim-5-pehe-anchor",
    "audit/claims-1-6-proof-certificates",
    "audit/closed-form-profile",
    "audit/assumptions-3-4-3-7",
    "release/full-suite",
    "release/full-verification",
}
REQUIRED_FILES = {
    "README.md",
    "STATUS.md",
    "CLAIM_EVIDENCE.md",
    "BRANCH_AUDIT.md",
    "SOURCE_AUDIT.md",
    "ENVIRONMENT.md",
    "REPORT.md",
    "AUTHOR_THANK_YOU.md",
    "CITATION.cff",
    "claims.json",
    "reproduction_verdicts.json",
    "AUTONOMOUS_STATE.json",
    "EVIDENCE_MANIFEST.json",
    "verify_final.py",
}
EXPECTED_CLAIM_STATUSES = {
    "C1": "PARTIAL_SUPPORT",
    "C2": "CONDITIONAL_CONSTRUCTION_ONLY",
    "C3": "FINITE_PROXY_SUPPORT",
    "C4": "CONDITIONAL_CONSTRUCTION_ONLY",
    "C5": "BLOCKED",
    "C6": "PARTIAL_GEODESIC_ONLY",
}


def run(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def main() -> int:
    failures: list[str] = []
    missing = sorted(str(path) for path in REQUIRED_FILES if not (ROOT / path).is_file())
    if missing:
        fail(f"missing required files: {missing}", failures)

    try:
        claims = json.loads((ROOT / "claims.json").read_text())
        if claims.get("overall_status") != "PARTIAL_REPRODUCTION":
            fail("claims.json has the wrong overall status", failures)
        if len(claims.get("claims", [])) != 6:
            fail("claims.json must contain exactly six claims", failures)
        statuses = {row.get("id"): row.get("audit_status") for row in claims.get("claims", [])}
        if statuses != EXPECTED_CLAIM_STATUSES:
            fail(f"claims.json statuses differ: {statuses}", failures)
    except Exception as exc:
        fail(f"claims.json is not valid: {exc}", failures)

    try:
        verdicts = json.loads((ROOT / "reproduction_verdicts.json").read_text())
        if verdicts.get("overall_verdict") != "PARTIAL_REPRODUCTION" or verdicts.get("publication_allowed") is not False:
            fail("reproduction_verdicts.json has the wrong publication boundary", failures)
        statuses = {row.get("id"): row.get("status") for row in verdicts.get("claims", [])}
        if statuses != EXPECTED_CLAIM_STATUSES:
            fail(f"reproduction verdict statuses differ: {statuses}", failures)
    except Exception as exc:
        fail(f"reproduction_verdicts.json is not valid: {exc}", failures)

    try:
        state = json.loads((ROOT / "AUTONOMOUS_STATE.json").read_text())
        if state.get("phase") != "published_and_verified":
            fail("autonomous state is not published_and_verified", failures)
        if state.get("overall_verdict") != "PARTIAL_REPRODUCTION" or state.get("publication_allowed") is not False:
            fail("autonomous state has the wrong publication boundary", failures)
        if state.get("branch_count") != len(EXPECTED_BRANCHES):
            fail("autonomous state branch count differs", failures)
    except Exception as exc:
        fail(f"AUTONOMOUS_STATE.json is not valid: {exc}", failures)

    try:
        manifest = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())
        for path, expected in manifest.get("files", {}).items():
            target = ROOT / path
            if not target.is_file():
                fail(f"manifest file missing: {path}", failures)
                continue
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual != expected:
                fail(f"manifest hash mismatch: {path}", failures)
    except Exception as exc:
        fail(f"EVIDENCE_MANIFEST.json is not valid: {exc}", failures)

    if FINAL_REPO not in (ROOT / "README.md").read_text():
        fail("README does not point to the final repository URL", failures)
    report = (ROOT / "REPORT.md").read_text()
    if "PARTIAL_REPRODUCTION" not in report or "publication_allowed" not in report:
        fail("REPORT.md does not state the final publication boundary", failures)
    if "orx/" in (ROOT / "BRANCH_AUDIT.md").read_text() and "Historical branch" not in (ROOT / "BRANCH_AUDIT.md").read_text():
        fail("branch audit contains an unexplained orx reference", failures)

    try:
        refs = set(run("for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes").splitlines())
        branches = {ref.removeprefix("origin/") for ref in refs if ref not in {"origin", "origin/HEAD"}}
        branches.discard("HEAD")
        if branches != EXPECTED_BRANCHES:
            fail(f"branch set mismatch: expected {sorted(EXPECTED_BRANCHES)}, got {sorted(branches)}", failures)
        if any(ref.startswith("orx/") or "/orx/" in ref for ref in branches):
            fail(f"legacy orx branch ref remains: {sorted(branches)}", failures)
    except Exception as exc:
        fail(f"could not inspect Git branches: {exc}", failures)

    try:
        log = run("log", "--all", "--format=%an%x00%ae%x00%cn%x00%ce%x00%B%x1e")
        for record in log.split("\x1e"):
            fields = record.split("\x00", 4)
            if len(fields) < 5 or not fields[0].strip():
                continue
            author_name, author_email, committer_name, committer_email, message = fields
            author_name = author_name.strip()
            author_email = author_email.strip()
            committer_name = committer_name.strip()
            committer_email = committer_email.strip()
            if author_email != CANONICAL_EMAIL or committer_email != CANONICAL_EMAIL:
                fail(f"non-canonical commit identity: {author_name} <{author_email}> / {committer_name} <{committer_email}>", failures)
            if "Co-Authored-By:" in message:
                fail("co-author trailer found in commit history", failures)
    except Exception as exc:
        fail(f"could not inspect commit history: {exc}", failures)

    if failures:
        print("FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("PASS")
    print(f"overall={claims['overall_status']}")
    print(f"claims={len(claims['claims'])}")
    print(f"normalized_branches={len(EXPECTED_BRANCHES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
