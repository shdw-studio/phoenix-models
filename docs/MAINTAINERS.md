# Review and publishing

Use human review before merging. The pull request job uses the base revision of the checker with read-only permissions. Inspect unexpected files, attribution, scale, sources, estimates and both views. Compare the silhouette against neighboring models at small sizes. The checker covers the project profile and does not replace glTF validation, visual review or rights review.

The initial ZIP on the v1.0.0 release is verified against assets.sha256 before the first import. The catalogue job writes the files to a separate assets branch. The main branch stores the contribution folders, checker and documentation. Accepted additions are validated again and indexed as community.json on assets. The gallery reads that index alongside catalog.json. The release ZIP and original index stay unchanged. For a withdrawal, remove the relevant generated files from assets as well as the contribution and check affected releases. A Git revert alone cannot recall third-party copies.

To retry publishing, use Actions, Phoenix catalogue, Run workflow on main. Confirm both indexes and open one raw GLB after every change. Keep the website and main repository separate. GitHub checks are advisory unless branch rules require them. Never rely on contributor-controlled workflow edits as evidence of a passing review.

For another full release, combine reviewed additions and the original data in a new snapshot. Regenerate the CSV and checksums, include all source notices, verify every GLB and publish under a new tag. Update the gallery release link only after checking the new asset. Retain earlier IDs and list replacements explicitly.
