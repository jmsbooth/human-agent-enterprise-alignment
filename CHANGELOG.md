# Changelog

All publicly released editions follow [Semantic Versioning 2.0.0](https://semver.org/), adapted to the repository's documented research and tooling compatibility contract in [RELEASE_POLICY.md](RELEASE_POLICY.md). Version information is maintained in Git, GitHub Releases, and project metadata, not inserted into the manuscript PDF.

## [Unreleased]

### Proposed, not published
- [PR #3](https://github.com/jmsbooth/human-agent-enterprise-alignment/pull/3) revises Paper 0 from 21 to 29 pages, develops enterprise-contextual agent execution, context freshness, hierarchical delegation, Zero Trust implications, and adds a separate Paper 1 research specification. This substantive, backward-compatible expansion is a **candidate for 1.1.0**, subject to author acceptance and updated literature review. It is **not included in 1.0.0**.

## [1.0.0] - 2026-12-09

Initial stable, citable **repository edition** of *Cross-Layer Alignment in the Human-Agent Enterprise*. This release identifies the already publicly available 21-page conceptual manuscript and its supporting research artifacts. It is not a claim of peer review, empirical validation, or that the manuscript was first written on this date.

### Publication artifacts
- Reader-ready PDF, `paper/cross-layer-alignment.pdf` (21 pages), available directly from the README and attached to the GitHub Release.
- LaTeX source, `paper/main.tex`, and 48 cited bibliography entries.
- The four conceptual alignment dimensions and cross-cutting governance plane, with a mismatch catalog, evidence distinctions, propositions, and research agenda.

### Reproducibility and quality
- Portable `pdflatex` and Ghostscript build targets, plus `make check`.
- Six exploratory mismatch-catalog regression tests and dependency-free bibliography integrity checking.
- Publication and build verification documented under `research/`.
- Tagged source, release notes, immutable PDF asset, `VERSION`, `CITATION.cff`, and this changelog.

### Audited development history
- [`c948b1e`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/c948b1eb7df1) (2026-08-31): initial repository.
- [`3cb30e4`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/3cb30e4b857d) (2026-09-01): manuscript and exploratory research tooling.
- [`d1ce34c`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/d1ce34c54dfb) (2026-09-01): alignment framing and table-layout corrections.
- [`c3ff87f`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/c3ff87f1fbbf) (2026-10-21, PR #1): citation normalization, portable build, and documented QA.
- [`4546752`](https://github.com/jmsbooth/human-agent-enterprise-alignment/commit/45467527058d) (2026-10-21, PR #2): checked-in, readable PDF and direct README links.

No prior GitHub Releases were present. Development commits are recorded for provenance, not retroactively represented as earlier numbered releases.
