# Git history and release classification audit

Audit date: 2026-12-09. Repository: `jmsbooth/human-agent-enterprise-alignment`.

This audit distinguishes Git commits, reviewed pull requests, research drafts, and immutable public releases. The existing history had **no GitHub Releases or numbered tags** before the adoption of SemVer. Git branches are not themselves releases.

## Public `main` history: baseline for v1.0.0

| Date (UTC) | Commit | Change | Release disposition |
| --- | --- | --- | --- |
| 2026-08-31 | [`c948b1e`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/c948b1eb7df1) | Repository initialized. | Development provenance |
| 2026-09-01 | [`3cb30e4`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/3cb30e4b857d) | Initial paper and research tooling. | Development provenance |
| 2026-09-01 | [`d1ce34c`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/d1ce34c54dfb) | Alignment framing and mismatch table layout. | Development provenance |
| 2026-10-21 | [`c3ff87f`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/c3ff87f1fbbf) | PR #1: bibliography, research-integrity checks and portable build. | P0 corrections included in initial stable edition |
| 2026-10-21 | [`4546752`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/45467527058d) | PR #2: publish the 21-page PDF with direct README links. | Publication-ready source snapshot for 1.0.0 |

The initial `v1.0.0` tag is created from the first approved `main` commit containing `VERSION=1.0.0`, `CHANGELOG.md`, `RELEASE_POLICY.md`, and `CITATION.cff`, with no changes to the manuscript or PDF from the `4546752` snapshot.

## Original feature and release branches

- `codex/personal-paper` ends at `3cb30e4`; its work is in `main`.
- `paper/p0-publication-qa` contains eight development and QA commits from `06ef663` through `1b87fbf`. Their reviewed changes were squash-merged as PR #1 (`c3ff87f`). Do not tag the feature branch separately.
- `publication/commit-readable-pdf` contains one content commit (`1557559`), squash-merged as PR #2 (`4546752`). Do not tag the feature branch separately.

## Unmerged PR #3: intended MINOR 1.1.0

The following 15 commits are present on `paper0/finalization-architecture-depth`, **not** in the initial public edition. They are listed for audit, not characterized as published versions:

| Commit | Proposed change |
| --- | --- |
| [`47cadc7`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/47cadc74dac27eb66270f335406eacf4ed3970de) | Reframe Paper 0 around runtime enterprise-contextual execution and related work. |
| [`f19159f`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/f19159f437fa67568879d1c39763a48feb1ac554) | Machine-speed changes, multi-level delegation, and scalability boundaries. |
| [`3e7211c`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/3e7211c2a4f29d9eef35386f1a970003ce24c684) | Deepen source authority and change handling in all five concerns. |
| [`8c6db99`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/8c6db997d0b4996f1460e99db48b06a92417000c) | Two compound organizational and dynamic-agent scenarios. |
| [`7f9f715`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/7f9f7152555bdf4dc2b7ab9ab3fc887fba7fdc7c) | New propositions and enterprise value/cost tradeoffs. |
| [`5df2e82`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/5df2e823bcd32b64555cb45d9dac48cc9ed75833) | Evidence contracts, decision freshness, evaluation boundaries. |
| [`2df5e59`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/2df5e59ad6679893c00209a69bb5ba0e20ebd035) | October 2026 Zero Trust, provenance, multi-agent and observability literature. |
| [`6b3071c`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/6b3071cea958c56bccd7bf9c132d7e4aa2bccd2d) | Separate Paper 1 research and experimental execution specification. |
| [`aaa8745`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/aaa87454a60abad71341ac4fc51ec64793d07fdb) | README context and follow-on research links. |
| [`3128973`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/31289732e88410289241e87e071a0088cd54cf24) | Finalization checkpoints and author review controls. |
| [`be53541`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/be5354146d9ddb459e29383d9f21e46d698a7002) | Remove duplicate framework diagram. |
| [`39592a0`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/39592a008aa9ec58b035954dcad9f779d0d51936) | Verified build evidence. |
| [`a6ffc97`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/a6ffc970595b0a79507550372cbf7248eb34a6ca) | Revised 29-page PDF, source-aligned build metadata. |
| [`911e91c`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/911e91cc3083c15d2e535fd21a74bb36502faaa7) | Additional PDF layout and public link verification. |
| [`813372d`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/813372d729fa642b28d21c40d3328bfc36d5094c) | Branch-aware PDF download link. |

**Classification:** The revised architectural argument, new examples, propositions, and supplementary Paper 1 plan are substantive, compatible additions. Under this repository's defined SemVer contract they belong in **1.1.0**, not a patch release. Do not merge PR #3 without updating `VERSION`, changelog, README current-version link, citation metadata and PDF provenance.

## SemVer interpretation

- Existing five public commits become the historical basis of `1.0.0`. No retroactive tags are created.
- Small corrections after `1.0.0` increment PATCH: `1.0.1`, `1.0.2`, and so on; PATCH has no numerical ceiling.
- New compatible sections and material research contributions increment MINOR: `1.1.0`, `1.2.0`, etc.
- An incompatible replacement of the stable conceptual or tooling contract increments MAJOR: `2.0.0`.
- The actual PDF contains no project release version, while Git tags, release assets, this file, the changelog and citation metadata identify each edition.

This is a history classification. The research work may still require independent scholarly review before external journal submission.
