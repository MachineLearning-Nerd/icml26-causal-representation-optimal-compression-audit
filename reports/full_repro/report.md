# Causal representation learning audit report

**Paper:** *Causal Representation Learning with Optimal Compression under Complex Treatments*
**Authors:** Wanting Liang, Haoang Chi, Zhiheng Zhang
**arXiv:** [2603.11907](https://arxiv.org/abs/2603.11907), v2
**Overall status:** `PARTIAL_REPRODUCTION`

## Executive result

This repository contains a careful collection of proof-step checks, conditional profile-score constructions, implementation-level scaling evidence, and negative controls. It does not reproduce all six paper claims on the paper’s original neural experiments.

| Claim | Current audit status | Short reason |
|---|---|---|
| C1 | `PARTIAL_SUPPORT` | A trained TV construction passes; an earlier trained-MMD route fails its held-out control |
| C2 | `CONDITIONAL_CONSTRUCTION_ONLY` | The bounded profile-score construction satisfies its own assumptions, not the target neural instantiation |
| C3 | `FINITE_PROXY_SUPPORT` | O(K²), O(K), and O(1) operation counts and synthetic concentration ordering are supported |
| C4 | `CONDITIONAL_CONSTRUCTION_ONLY` | Variance identity passes under an explicit positive-dependence construction |
| C5 | `BLOCKED` | K=4 PEHE scale anchors were not reconciled, so K=20 thresholds were not claimed |
| C6 | `PARTIAL_GEODESIC_ONLY` | Geodesic structure is supported; direct image generation loses to a per-angle-mean baseline |

## Evidence highlights

- C1 TV route: nine trained representations, 108/108 domain bounds, 36/36 finite-class checks, and 54 failures when the IPM term is removed.
- C2: 27 finite-sample cells with zero event violations in the declared construction, with explicit boundary and zero-curvature rejection controls.
- C3: operation counts are `C(K,2)`, `K`, and `1`; the historical concentration exponents are approximately `1.74`, `0.53`, and `-0.89`.
- C5: the corrected phase-1 producer returns `BLOCKED` because no tested PEHE convention matches all four K=4 paper anchors.
- C6: cyclic latent/geodesic correlation is `0.968` versus `0.123` for the λ_geo=0 control; balanced counterfactual image MSE is `0.0825` versus `0.0521` for a per-angle-mean baseline.

## Reproduction boundary

The raw JSON/CSV evidence currently tracked in the repository is independently checkable. Historical full-suite outputs under `.openresearch/artifacts/` are ignored and are not assumed to be present after cloning. The full command `uv run python verify_all.py` is an expensive selected suite, not a single all-claims gate.

For the claim-by-claim production paths, limitations, and exact file references, see [CLAIM_EVIDENCE.md](../../CLAIM_EVIDENCE.md).
