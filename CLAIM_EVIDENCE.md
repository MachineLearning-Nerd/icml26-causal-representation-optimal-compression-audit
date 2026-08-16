# Claim-to-evidence ledger

This ledger is the authoritative interpretation of the repository. A raw `VERIFIED` label belongs to the exact producer and scope that emitted it; it is not automatically a verification of the paper’s broader claim.

## C1 — Lemma 3.2 generalization decomposition

**Paper claim.** The multi-treatment ITE error is controlled by factual risk, a strategy-dependent representation discrepancy, and a complexity term.

**Evidence path.**

1. `verifiers/claim1_lemma32_proof.py` checks the W₂ reverse-triangle step and the exact pair-incidence constant.
2. `verifiers/claim1_steps234.py` checks the remaining proof structure with controlled numerical tests and negative controls.
3. `evidence/claim-1/claim1_trained_tv.py` trains nine finite-population representations and derives the total-variation coefficient rather than fitting it.
4. `evidence/claim-1/check_claim1_trained_tv.py` independently recomputes the published identities and mutation checks.
5. `evidence/claim-1/claim1_trained_repr.py` is the earlier MMD-based trained-representation route; its failing held-out control remains visible in `claim1_trained_repr.json`.

**Tracked result.** The TV route records `VERIFIED`, 108/108 ordered domain bounds, 36/36 finite-class checks, 54 failures when the IPM term is removed, and minimum treatment probability `0.016983`. The earlier MMD route records `BLOCKED` with held-out R² `-7.892` with the IPM and `+0.535` without it.

**Audit status: `PARTIAL_SUPPORT`.** The passing TV route is a deliberately declared bounded construction with derived constants `c1=1`, `c2=1`, `c3=0`; it does not identify universal values for the paper’s schematic `C_F`, `C_B`, and `C_C`, nor reproduce the paper’s complete neural experiment.

## C2 — Theorem 3.5 finite-sample deviation

**Paper claim.** Under Assumption 3.4, the estimated balancing weight has a finite-sample deviation bound with strategy-dependent rates.

**Evidence path.**

1. `evidence/claim-2-4/claim24_assumption_satisfying.py` builds the exact bounded profile-score construction.
2. `evidence/claim-2-4/check_claim24_assumption_satisfying.py` independently checks finite-bound identities and deliberately mutated failures.
3. `evidence/claim-2-4/result.json` is the tracked raw output.
4. `pages/claim-2/page.md` explains why the construction is conditional and distinct from an audit of the paper’s neural experiments.

**Tracked result.** The raw producer says `VERIFIED`: 27 finite-sample cells, zero violations on the declared concentration event, and explicit boundary/zero-curvature controls that reject the audit when its hypotheses are absent.

**Audit status: `CONDITIONAL_CONSTRUCTION_ONLY`.** The result validates the declared mathematical construction, not the paper’s original estimator or its unspecified class geometry. The paper-specific current verdict remains blocked until those hypotheses are established for the target experiment.

## C3 — Treatment Aggregation O(1) complexity and K-independent deviation

**Paper claim.** Treatment Aggregation uses one HSIC computation, giving O(1) scaling in the number of treatments K, while pairwise and OVA scale as O(K²) and O(K).

**Evidence path.**

1. `verifiers/claim3_hsic_o1.py` measures timing, operation counts, and resampled concentration on the synthetic hard setting.
2. `src/strategies.py` and `src/discrepancy.py` implement the three operators and their operation-count formulas.
3. `pages/claim-3/page.md` and the legacy report record the historical run and its limitations.

**Tracked result.** The code path has operation counts `C(K,2)`, `K`, and `1`. The historical report records concentration exponents of approximately `1.74`, `0.53`, and `-0.89` for pairwise, OVA, and aggregation respectively.

**Audit status: `FINITE_PROXY_SUPPORT`.** The evidence supports the implementation-level scaling story on a controlled synthetic setting. The historical `.openresearch/artifacts/` outputs are ignored and are not part of the clone, so the repository does not claim an independently archived, paper-scale timing reproduction.

## C4 — Theorem 3.8 and Corollary 3.9 variance scaling

**Paper claim.** Under Assumption 3.7, the strategy-dependent variance scales as Θ(K⁴/n), Θ(K²/n), and Θ(1/n), with asymptotic normality.

**Evidence path.**

1. `evidence/claim-2-4/claim24_assumption_satisfying.py` defines the bounded correlated score model and exact variance identity.
2. `evidence/claim-2-4/check_claim24_assumption_satisfying.py` checks the formula and mutation controls.
3. `evidence/claim-2-4/result.json` records 60 asymptotic cells, predicted/empirical variance pairs, and normal-limit diagnostics.
4. `pages/claim-4/page.md` and `publish/pages/c2c4-current.md` describe the distinction between the construction and the paper-specific audit.

**Tracked result.** The raw producer says `VERIFIED` inside its declared construction. The current paper-specific page reports `BLOCKED` because the original profile route did not put the theorem’s hypotheses in force.

**Audit status: `CONDITIONAL_CONSTRUCTION_ONLY`.** The construction is useful evidence for the algebraic scaling, but it is not a direct reproduction of the paper’s estimator.

## C5 — K=20 PEHE scalability

**Paper claim.** At K=20 and strong balancing, pairwise PEHE degrades while Treatment Aggregation remains near the paper’s reported scale.

**Evidence path.**

1. `evidence/claim-5/claim5_k20_fixed.py` first adjudicates eight PEHE conventions against the paper’s four K=4 anchors.
2. `evidence/claim-5/claim5_k20_fixed.json` is the tracked output.
3. `pages/claim-5/page.md` preserves the older toy result but labels the corrected scale audit as authoritative for this question.

**Tracked result.** `verdict: BLOCKED`; the phase-1 anchor gate did not find a convention matching all four anchors, so the K=20 thresholds were not used to award a pass.

**Audit status: `BLOCKED`.** The earlier relative pattern is retained as historical context, not upgraded into a literal reproduction.

## C6 — Multi-Treatment CausalEGM geometry and generation

**Paper claim.** The generative extension supports high-dimensional counterfactual generation and preserves Wasserstein-geodesic treatment-manifold structure.

**Evidence path.**

1. `verifiers/claim6_geodesic_fixed.py` is the corrected producer: random initialization, 784-dimensional Rotated MNIST, overlap repair, cyclic and tree controls, and a direct generation benchmark.
2. `src/cf_generator.py` implements the model used by that verifier.
3. `pages/claim-6/page.md` and `publish/pages/c6-current.md` record the current scope and negative result.

**Tracked report.** The geodesic route reports latent/geodesic correlation `0.968` versus `0.123` for the λ_geo=0 control; the tree midpoint is `+0.015` versus `+0.145`. The direct counterfactual image benchmark reports balanced MSE `0.0825`, worse than the per-angle-mean baseline `0.0521` though better than the copy-input and λ=0 controls.

**Audit status: `PARTIAL_GEODESIC_ONLY`.** The geodesic subclaim is supported, but the conjunction is not established. No falsification is claimed. The historical raw outputs are not tracked under `.openresearch/artifacts/`.

## Overall conclusion

The campaign is valuable as a set of transparent proof-step, assumption, proxy, and negative-control audits. It is not a complete author-code reproduction. The correct collection-level label is `PARTIAL_REPRODUCTION`.
