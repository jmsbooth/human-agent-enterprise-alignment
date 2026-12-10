# Release policy

This repository uses [Semantic Versioning 2.0.0](https://semver.org/) for its published research editions and accompanying tooling. The Git tag is prefixed with `v` (for example, `v1.0.0`); the SemVer value in `VERSION` is `1.0.0` without the prefix. GitHub Releases, changelog, citation metadata, and README track that value. **No repository version or release metadata is inserted into `paper/main.tex` or the PDF manuscript.**

## Compatibility contract

SemVer was designed for software with a defined public API. Here the documented public contract comprises: the published scholarly terminology and its core dimension definitions; the conceptual categories readers cite or compare; the reproducible manuscript build; and the public interfaces and data formats of any companion research tooling. Applying SemVer to revisions of a paper is an explicit adaptation, not a claim that an academic manuscript is a software API.

- **MAJOR (X.0.0):** a deliberately incompatible reinterpretation, removal, or replacement of the foundational conceptual framework or a breaking change to the public research/tooling contract. Explain migration and previous-edition comparability in the release notes.
- **MINOR (X.Y.0):** a substantive, backward-compatible expansion of the paper or research contract: new analytical dimensions or compatible refinements, additional scenario classes, a new technical framework or major literature-based synthesis, or new public research-tooling capability. Reset PATCH to 0.
- **PATCH (X.Y.Z):** corrections and maintenance that do not materially change the conceptual contribution or introduce new public capabilities: citation/metadata fixes, clarified claims, typography, PDF layout, reproducibility and build repairs, broken links, tests, and equivalent editorial improvements. PATCH can grow to any nonnegative integer: `1.0.37`, `1.0.100`, etc. Do not use patch releases to hide substantive claims.

Every published change requires a new version and changelog entry. Versions and tagged contents are immutable. The same tag must never be moved or its attached PDF silently replaced.

## Publication process

1. Update the manuscript and companion artifacts, if necessary, and regenerate the checked-in `paper/cross-layer-alignment.pdf` with `make publish-pdf`.
2. Run `make check`, inspect the PDF, and record provenance. Scholarly review and author acceptance remain separate requirements from passing software tests.
3. Choose the version based on the **highest-impact change**, update `VERSION`, `CITATION.cff` and the README's current-edition reference, and move the changes from `[Unreleased]` to a dated changelog section `## [X.Y.Z]`.
4. Merge the approved changes to `main`. A change to `VERSION` triggers the release workflow to validate metadata, create an immutable `vX.Y.Z` tag, publish release notes, and attach the exact committed PDF and LaTeX source.
5. Verify the GitHub Release, tag target, PDF attachment, and README links. If automated publishing is unavailable, follow the equivalent manual process with an authorized GitHub client and document the resulting tag and asset hashes.

A release commit must contain the updated source and exact reader PDF. Do not publish a tag from a feature branch or create an archival release for an unapproved manuscript revision. The original date displayed in the manuscript is an editorial publication date, not the repository version.

## Pre-release and research work

Use `X.Y.Z-rc.N` or `X.Y.Z-beta.N` for explicitly approved pre-release distributions where needed; they have lower precedence than the corresponding stable release. Development branches and open PRs do not require stable GitHub Releases. If a new paper is created in a separate repository, its editions have their own independent version stream.

## Initial edition and planned next edition

- **1.0.0:** the current 21-page manuscript already published on `main`; repository versioning begins here.
- **1.1.0 (candidate, not yet released):** the open 29-page architectural expansion in PR #3. It is not a 1.0.1 patch because it materially deepens the paper's contribution. Finalization remains subject to author review.

## Citation and provenance

The citable source is the tagged edition and its attached PDF. The manuscript remains free of SemVer strings; citation details and version appear in the repository metadata and release notes. A DOI, if assigned later, should identify the corresponding immutable archived edition rather than an ever-changing branch.
