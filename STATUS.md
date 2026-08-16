# Reproduction status

## Current disposition

`PARTIAL_REPRODUCTION`

The repository contains useful, reproducible audits of selected proof steps and conditional constructions. It does not reproduce the full paper claim set on the original neural experiments, so a score such as “8/12” from the early dashboard is intentionally not carried forward as the final repository status.

## Claim-level disposition

| ID | Status | What the evidence establishes | What it does not establish |
|---|---|---|---|
| C1 | `PARTIAL_SUPPORT` | Step-1 symbolic/metric checks and a trained finite-population TV construction pass; the TV construction records 108/108 domain checks and 36/36 finite-class checks | Universal numerical values for the paper’s schematic constants, or a complete reproduction of its unspecified neural setup |
| C2 | `CONDITIONAL_CONSTRUCTION_ONLY` | A bounded profile-score model satisfies the stated assumptions and has zero finite-bound violations on its declared event | That the paper’s original estimator and neural experiment satisfy those assumptions |
| C3 | `FINITE_PROXY_SUPPORT` | The code expresses the O(K²), O(K), and O(1) operation counts and the historical run reports the expected ordering | Full paper-scale timing, estimator calibration, or an independently archived raw run |
| C4 | `CONDITIONAL_CONSTRUCTION_ONLY` | The declared synthetic score model reproduces the variance identity and Monte Carlo diagnostics under positive dependence | The paper’s full asymptotic result for its original estimator and model class |
| C5 | `BLOCKED` | The correction campaign records that none of eight PEHE conventions matched all four K=4 anchors | The K=20 thresholds cannot be compared fairly on the unresolved scale |
| C6 | `PARTIAL_GEODESIC_ONLY` | Random-init 784-dimensional cyclic geometry and a tree midpoint test support the geodesic subclaim | The full generation conjunction; the trained generator loses to a per-angle-mean baseline |

## Important controls and negative results

- C1’s earlier MMD trained-representation route is retained as `BLOCKED` rather than replaced by the passing TV construction.
- C2/C4 include boundary-optimum and zero-curvature controls that reject the audit when their assumptions fail.
- C5 stops before K=20 threshold comparison because the scale-adjudication gate failed.
- C6 reports `0.0825` counterfactual image MSE for the balanced generator versus `0.0521` for a per-angle-mean baseline; this is why the generation clause is not marked verified.
- No result in this repository is presented as a falsification of the paper.

## Reproduction scope

The tracked evidence is mostly CPU-only synthetic or controlled constructions. The full historical suite also used Hugging Face CPU jobs, but the paper does not provide every implementation detail needed to claim an exact author-code reproduction. See [ENVIRONMENT.md](ENVIRONMENT.md) and [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md).
