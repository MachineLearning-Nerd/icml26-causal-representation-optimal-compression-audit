# ICML 2026 — Causal Representation Learning with Optimal Compression

Independent, paper-first audit of **Causal Representation Learning with Optimal Compression under Complex Treatments** (arXiv:2603.11907, OpenReview `puNfWfBFNT`).

**Overall audit status: `PARTIAL_REPRODUCTION`**

This repository contains a multi-route reproduction campaign. It does not establish all six paper claims on the paper’s original neural experiments. The authoritative interpretation is in [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md); the older dashboard pages are retained as experiment history.

**Repository:** https://github.com/MachineLearning-Nerd/icml26-causal-representation-optimal-compression-audit

## Paper

- **Authors:** Wanting Liang, Haoang Chi, and Zhiheng Zhang
- **Paper:** [arXiv:2603.11907](https://arxiv.org/abs/2603.11907) ([HTML](https://arxiv.org/html/2603.11907))
- **OpenReview:** [puNfWfBFNT](https://openreview.net/forum?id=puNfWfBFNT)
- **Version audited:** arXiv v2, revised 2026-05-02
- **Citation:** [CITATION.cff](CITATION.cff) and [AUTHOR_THANK_YOU.md](AUTHOR_THANK_YOU.md)

The paper studies how to choose the balancing weight `alpha` in multi-treatment causal representation learning. It compares pairwise, one-vs-all (OVA), and Treatment Aggregation balancing, then extends the framework to Multi-Treatment CausalEGM and Wasserstein-geodesic treatment geometry.

## Audit result

The table separates a producer’s raw label from this repository’s conservative paper-reproduction interpretation.

| Claim | Raw evidence in this repository | Audit interpretation |
|---|---|---|
| C1 — Lemma 3.2 generalization decomposition | Trained TV route: `VERIFIED`; earlier trained-MMD route: `BLOCKED` | `PARTIAL_SUPPORT`: a bounded trained-representation construction and proof-step audits pass, but this is not a complete reproduction of the paper’s unspecified neural constants |
| C2 — Theorem 3.5 finite-sample deviation | `VERIFIED` in `evidence/claim-2-4/result.json` | `CONDITIONAL_CONSTRUCTION_ONLY`: exact bounded profile-score model satisfies the assumptions; the paper’s own neural instantiation remains blocked |
| C3 — Treatment Aggregation O(1) complexity | Historical full-suite report says `VERIFIED` on synthetic fixed-representation experiments | `FINITE_PROXY_SUPPORT`: operation-count and concentration evidence is not a full paper-scale reproduction, and generated artifacts are not tracked |
| C4 — Theorem 3.8 / Corollary 3.9 variance scaling | `VERIFIED` in the same bounded construction; current paper-specific page says `BLOCKED` | `CONDITIONAL_CONSTRUCTION_ONLY`: the conditional formula is reproduced, not the paper’s full estimator experiment |
| C5 — K=20 PEHE scalability | `BLOCKED` in `evidence/claim-5/claim5_k20_fixed.json` | `BLOCKED`: the K=4 scale anchors were not reconciled, so K=20 thresholds were not used to claim success |
| C6 — CausalEGM geometry and generation | Geodesic subclaim supported; image-generation comparison loses to a per-angle-mean baseline | `PARTIAL_GEODESIC_ONLY`: the conjunction is not established; no falsification is claimed |

**No claim is marked `FALSIFIED`.** `BLOCKED` means that the registered evidence path did not establish the claim under its stated scope; it is not a refutation.

## What is here

- `src/` — data generators, MMD/HSIC discrepancies, balancing strategies, CFR/CausalEGM models, the closed-form profile audit, and CPU thread control.
- `verifiers/` — claim-specific producers for the six claims, assumption controls, and shared Monte Carlo utilities.
- `evidence/` — tracked raw JSON/CSV outputs and independent checkers for the newer C1 and C2/C4 audits, plus the C5 adjudication.
- `pages/` and `publish/` — the detailed experiment log and historical publication pages, including negative controls and scope disclosures.
- `reports/full_repro/report.md` — the concise report corresponding to the current audit ledger.
- `REPORT.md` — the final scoped verdict and publication boundary.
- `claims.json` and `reproduction_verdicts.json` — machine-readable claim-to-evidence and final verdict records.
- `AUTONOMOUS_STATE.json` — durable checkpoint for the repository audit state and next action.
- `EVIDENCE_MANIFEST.json` — hashes for the files that define the current audit surface.
- `verify_final.py` — fail-closed repository-state verifier.

See [SOURCE_AUDIT.md](SOURCE_AUDIT.md) for the producer graph and [BRANCH_AUDIT.md](BRANCH_AUDIT.md) for the normalized branch map.

## Reproduce the tracked evidence

The project uses a CPU-only PyTorch source and a pinned `uv.lock`.

```bash
uv sync --frozen

# Cheap, tracked evidence checks
uv run python evidence/claim-1/check_claim1_trained_tv.py
uv run python evidence/claim-2-4/check_claim24_assumption_satisfying.py
uv run python verify_final.py
```

The full orchestration entrypoint is:

```bash
uv run python verify_all.py
```

That command is an expensive historical suite. It intentionally does not rerun the frozen C5 campaign and does not turn the conditional C2/C4 construction into a paper-level verification. Raw outputs written under `.openresearch/artifacts/` are ignored by Git; the tracked evidence and its limitations are the source of truth for this audit.

## Related repository

There is a distinct sibling audit, [icml26-causal-representation-optimal-compression](https://github.com/MachineLearning-Nerd/icml26-causal-representation-optimal-compression), which is a smaller NumPy proxy study. It is not this repository and its results must not be merged with this multi-route campaign.

## Attribution

The repository is maintained by **MachineLearning-Nerd**. The work is an independent reproduction/audit of the cited paper; it is not the authors’ official implementation. We thank the authors for making the paper and its mathematical framework available for careful checking. See [AUTHOR_THANK_YOU.md](AUTHOR_THANK_YOU.md).
