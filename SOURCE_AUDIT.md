# Source and producer audit

## Repository graph

```text
paper (arXiv v2)
  ├─ proof claims C1/C2/C4 ──> verifiers/* and evidence/claim-1, evidence/claim-2-4
  ├─ balancing/scalability C3/C5 ──> src/strategies.py, src/discrepancy.py, verifiers/claim3*, evidence/claim-5
  └─ CausalEGM geometry C6 ──> src/cf_generator.py, verifiers/claim6_geodesic_fixed.py
                                  └─ pages/, reports/, publish/ (interpretation and presentation)
```

## `src/`

| File | Role |
|---|---|
| `data.py` | Synthetic hard-setting and image/digit data generation |
| `discrepancy.py` | MMD, HSIC, kernels, and operation counts |
| `strategies.py` | Pairwise, OVA, and Treatment Aggregation imbalance operators |
| `model.py` | Differentiable CFR objectives and balancing losses |
| `boab.py` | Bound-Optimized Adaptive Balancing utilities |
| `causalegm.py`, `cf_generator.py` | Generative and geometric CausalEGM models |
| `cfr_fixed.py` | Corrected CFR training path used by newer audits |
| `profile_exact.py` | Closed-form profile criterion and effective-dimension audit |
| `pehe_conventions.py` | Explicit PEHE convention and scale comparisons |
| `threads.py` | CPU/container thread pinning for reproducible runs |

## `verifiers/`

- `claim1_lemma32.py`, `claim1_lemma32_proof.py`, and `claim1_steps234.py`: C1 proof and proof-step routes.
- `claim1_trained_repr.py`: earlier MMD trained-representation route; retained because it fails its control.
- `claim3_hsic_o1.py`: C3 timing, operation-count, and concentration route.
- `claim2_theorem35.py`, `claim4_theorem38.py`, `claim24_eq14_rademacher.py`, and `assumption_audit.py`: historical and current C2/C4 routes, including the boundary and zero-curvature controls.
- `claim5_k20_pehe.py` and `claim5_k20_fixed.py`: original and corrected C5 paths.
- `claim6_causalegm.py` and `claim6_geodesic_fixed.py`: original and corrected C6 paths.
- `common.py` and `mc_infra.py`: shared output, system, and Monte Carlo helpers.

## Evidence and reporting layers

- `evidence/` contains the tracked JSON/CSV artifacts used by the current ledger. Independent checkers are kept beside their producers.
- `pages/` contains the detailed experiment log, including historical pages and current scope disclosures.
- `publish/` contains the Hugging Face Space build/upload path and current publication pages.
- `reports/full_repro/report.md` is the concise repository report; it should agree with this ledger.
- `MANIFEST.sha256.json` is a historical Hugging Face Space export manifest produced by `publish/build_space.py`; it is not a manifest of the current Git checkout. `EVIDENCE_MANIFEST.json` is the authoritative repository audit manifest.
- `.openresearch/artifacts/` is intentionally ignored. Historical full-suite JSON/CSV outputs written there are not assumed to exist in a fresh clone.

## Entrypoint caveat

`verify_all.py` runs an expensive selected suite: the assumption audit, C1 proof paths, corrected C6 path, and C3 regression. It intentionally leaves the frozen C5 route out and does not make the conditional C2/C4 construction equivalent to a direct paper reproduction. Therefore, its exit code is not a substitute for the claim table in [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md).
