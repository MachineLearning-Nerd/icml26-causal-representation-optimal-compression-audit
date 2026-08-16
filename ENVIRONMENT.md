# Environment and provenance

## Dependency contract

- Python: `>=3.11,<3.13`
- Environment lock: `uv.lock`
- CPU-only PyTorch source is declared in `pyproject.toml`.
- Main dependencies include NumPy, SciPy, scikit-learn, PyTorch, Matplotlib, statsmodels, and SymPy.

## Recorded runs

| Evidence route | Recorded environment | Seed / scale | Reproduction note |
|---|---|---|---|
| C1 trained TV | macOS arm64, Python 3.12.11, NumPy 1.26.4, Torch 2.13.0, CPU | seed `20260802`; 9 models; 101-state population; 12,000-point evaluation sample | Tracked JSON/CSV and independent checker are available |
| C1 earlier MMD route | macOS arm64, Python 3.12.11, NumPy 1.26.4, Torch 2.13.0 | 45 models; 540 triples | Tracked as a negative result; verdict is `BLOCKED` |
| C2/C4 bounded construction | Declared by the evidence producer; deterministic NumPy construction | seed `20260802`; 20,000 replicates; 27 finite and 60 asymptotic cells | Tracked JSON/CSV and independent checker are available |
| Historical full suite | Hugging Face CPU job, Python 3.12, 8 vCPU, no GPU | approximately 3h19m | Historical report; raw `.openresearch/artifacts/` output is ignored |
| C6 corrected route | Hugging Face CPU job, Torch 2.13 CPU, 8 vCPU, no GPU | 784-dimensional Rotated MNIST; multiple seeds | Current page records the geodesic support and generation limitation |

The paper does not specify all implementation details needed to call the neural experiments an exact author-code replication. This repository therefore records the compute provenance and the deviations instead of filling gaps with assumptions.

## Reproduction commands

```bash
uv sync --frozen
uv run python evidence/claim-1/check_claim1_trained_tv.py
uv run python evidence/claim-2-4/check_claim24_assumption_satisfying.py
uv run python verify_final.py
```

Run `uv run python verify_all.py` only when the full historical suite is acceptable; it can take hours and is not required for the tracked evidence checks.
