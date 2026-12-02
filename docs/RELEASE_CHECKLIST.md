# Public release handoff checklist

Check a box only from recorded evidence. Historical qualification is not a substitute. No personal records, credentials, or real transcripts in this checklist.

- [ ] Owner confirms MIT copyright attribution, ownership, and redistribution rights, including ICF nominative use and the choice to ship `LICENSE` beside the unchanged ZIP.
- [x] 2026-12-01 tracked-tree, Git history, refs, and metadata scan, with manual review. Findings and limits are in PUBLIC_RELEASE_QUALIFICATION.md. The scan is not a guarantee.
- [x] Release docs and candidate diff reviewed. Plugin payload, allowlist, and schemas are unchanged from `main`.
- [x] Static validation and normal/optimized tests passed on Python 3.13.7 with pinned PyYAML 6.0.2 and jsonschema 4.23.0. 22/22 and 22/22. Commit `5abb8b2eda5013cd599c8b7354321595d75891dd`.
- [x] Two deterministic ZIPs from that commit, and a confirming pair from `ced5416f1ace24575cab10d739d2789ae253d46f`. 24 files, 35,480 bytes, SHA-256 `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`. `LICENSE` is not inside the ZIP. Rebuild again if HEAD moves.
- [ ] Independent eligible account: install and verify five skills, four pillars, six canonical domains, and a synthetic coaching exchange using INDEPENDENT_SMOKE_TEST.md. Do not configure memory.
- [ ] Owner approves merge and release.
- [ ] Create the prerelease with the ZIP, `LICENSE`, SHA-256, and the prerelease notes in PUBLIC_PREVIEW.md. Rebuild the published commit first.
- [ ] Owner changes repository visibility.
- [ ] Verify unauthenticated repository and release download.
