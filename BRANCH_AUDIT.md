# Branch audit and normalization map

The old GitHub repository exposed nine branches, eight of which used the `orx/` prefix. Those names described the automation origin rather than the experiment. The final repository uses clean `audit/` and `release/` names while preserving each branch tip’s historical content.

## Historical to final mapping

| Historical branch | Tip before normalization | Final branch | Purpose |
|---|---:|---|---|
| `main` | `773b763273a235880011098c4e5bcf382e3e5c0a` | `main` | Current publication surface and audit ledger |
| `orx/baseline-reproduction` | `abc3a8a44cbb92084981cd36fd4de11bce35eea3` | `audit/baseline-reproduction` | Initial full six-claim reproduction |
| `orx/c6-verdict-scoped-to-registered-geodesic-claim` | `ece18de9ccba7df4eebcbb54d5f8cd87dd6ba1a0` | `audit/c6-geodesic-scope` | C6 scope correction and C2/C4 merge |
| `orx/claim-5-corrected-working-model-anchor-selected` | `03557bad2f06092a145c61e7501f8c6feb3c652a` | `audit/claim-5-pehe-anchor` | PEHE convention and anchor adjudication |
| `orx/claims-1-and-6-corrected-proof-certificate-de-ci` | `a1886650cdf5c3921f7564a59d77629a3f645e36` | `audit/claims-1-6-proof-certificates` | C1 proof certificate and corrected C6 route |
| `orx/closed-form-profile` | `32135f8a53d921c4108ffd87e36da7a9c7ef5e76` | `audit/closed-form-profile` | Exact profile criterion investigation |
| `orx/closed-form-profile-assumption-3-4-3-7-audit` | `e525b96cc69490d0c7fb15d0f4e660c2072e43a7` | `audit/assumptions-3-4-3-7` | Assumption 3.4/3.7 audit and controls |
| `orx/full-suite-with-container-aware-thread-pinning` | `ca1b9006de2ec4fbc0b4f5096bab75126e3367af` | `release/full-suite` | CPU-pinned full suite |
| `orx/full-verification-run` | `7cc2ac559e50ca857c38ff46a292167ee8691902` | `release/full-verification` | Historical full verification run |

The SHA values above are the pre-normalization anchors. The final branch tips will differ after the attribution rewrite and the publication commit; the final GitHub branch API is the authoritative post-publish record.

## Policy

- `main` is the only publication surface.
- `audit/*` names a claim-specific or assumption-specific investigation.
- `release/*` names a runnable suite snapshot.
- No final branch uses `orx/`.
- Historical branch names are documented here for provenance, not retained as public refs.

## Attribution rewrite

All reachable commits are normalized to:

```text
MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>
```

No `Co-Authored-By` trailers are added. The pre-rewrite history is recoverable from the local bundle recorded during the normalization work; it is not silently discarded.
