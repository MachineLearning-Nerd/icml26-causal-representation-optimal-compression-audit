# Scoped reproduction report

## Final verdict

| Claim | Verdict | Meaning |
| --- | --- | --- |
| C1 | `PARTIAL_SUPPORT` | The trained TV construction and proof-step checks pass, but the paper's universal constants and complete neural experiment are not reproduced. |
| C2 | `CONDITIONAL_CONSTRUCTION_ONLY` | The bounded profile-score model satisfies the declared assumptions; the paper-specific neural estimator route remains blocked. |
| C3 | `FINITE_PROXY_SUPPORT` | Operation-count and synthetic fixed-representation evidence support the implementation-level scaling story, not a full paper-scale timing result. |
| C4 | `CONDITIONAL_CONSTRUCTION_ONLY` | The variance identity is reproduced under the explicit positive-dependence construction, not for the original estimator/model class. |
| C5 | `BLOCKED` | The K=4 scale-anchor adjudication failed, so K=20 thresholds are not used as a reproduction claim. |
| C6 | `PARTIAL_GEODESIC_ONLY` | The geodesic subclaim is supported, but the trained generator loses to the per-angle-mean baseline. |

Overall status is `PARTIAL_REPRODUCTION`; `publication_allowed` is `false` for a complete
paper-level reproduction or score. No claim is marked as a falsification.

## Evidence boundary

The claim-to-evidence production paths are recorded in [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md),
with source and experiment provenance in [SOURCE_AUDIT.md](SOURCE_AUDIT.md) and
[ENVIRONMENT.md](ENVIRONMENT.md). The machine-readable records are [claims.json](claims.json)
and [reproduction_verdicts.json](reproduction_verdicts.json); their tracked inputs are
hash-bound in [EVIDENCE_MANIFEST.json](EVIDENCE_MANIFEST.json).

The evidence is primarily CPU-only synthetic, controlled, or conditional construction work.
It should not be described as an author-code reproduction, a validation of all six paper claims,
or an author endorsement.

## Branch and publication policy

`main` is the publication surface. The eight retained `audit/*` and `release/*` branches are
purpose-named provenance branches documented in [BRANCH_AUDIT.md](BRANCH_AUDIT.md). The
fail-closed [verify_final.py](verify_final.py) checks the nine-branch set, canonical
MachineLearning-Nerd attribution, claim records, evidence hashes, and the publication boundary.

Thank you to Wanting Liang, Haoang Chi, and Zhiheng Zhang for making the paper and its
mathematical framework available for independent checking; the acknowledgement is recorded in
[AUTHOR_THANK_YOU.md](AUTHOR_THANK_YOU.md).
