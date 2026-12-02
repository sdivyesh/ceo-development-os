# Public release qualification — 2026-12-01

Engineering, security, and distribution record for the proposed CEO-DOS 2.0.0-rc.5 experimental preview. This is not approval to merge, publish, change repository visibility, install the package, or configure memory.

## Scope

Reviewed tree: commit `5abb8b2eda5013cd599c8b7354321595d75891dd` on `release/public-preview-rc5`. Base: `main` at `094bb6cc52eb6688cf44f694236eaedc8aaaccc8`. The pull-request diff is documentation and the proposed MIT license only. `plugin/`, `scripts/package_allowlist.json`, and `schemas/` are unchanged from `main`.

This repository contains three commits and two branches (`main`, `release/public-preview-rc5`). There are no tags. The original RC1–RC5 history remains outside this repository and was not re-audited here. Historical fingerprints in RELEASE_HISTORY.md are prior reports, not objects in this history, except where this run reproduced the RC5 archive hash.

## Environment

- Host: macOS 26.6.2, Darwin arm64, build 25G83.
- Python 3.13.7 (`bcee1c32211`), virtual environment `.venv` (ignored).
- Declared pins, verified installed: PyYAML 6.0.2, jsonschema 4.23.0.
- Transitive test packages present: attrs 26.1.0, jsonschema-specifications 2025.9.1, referencing 0.37.0, rpds-py 2026.9.1. Installed metadata reports MIT for each. None are in the plugin ZIP.

## Verified results

Static validation (`python scripts/validate.py`) printed: `Static structure and schema fixtures passed; runtime pending.`

Regression tests, same interpreter:

| Mode | Command | Result |
|---|---|---|
| Normal | `python -m unittest discover -s tests -v` | 22 tests, OK, 3.639s |
| Optimized | `python -O -m unittest discover -s tests -v` | 22 tests, OK, 3.541s |

Those timings are from the clean commit named above. After the documentation edits in this record, both commands were run again and passed 22/22. Durations moved by a few tenths of a second between runs.

These are static and synthetic tests. They do not show that a skill ran in ChatGPT, that voice routing works, or that research results were accurate.

Packaging used `python scripts/package.py --ref 5abb8b2eda5013cd599c8b7354321595d75891dd` twice, writing two ignored paths under `dist/`. The working tree was clean. The archives were byte-identical.

| Check | Result |
|---|---|
| SHA-256 | `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e` |
| Size | 35,480 bytes |
| Entries | 24 files under `ceo-development-os/`, all regular files, timestamp 1980-01-01 00:00 |
| Uncompressed payload | 66,328 bytes |
| Match to historical RC5 fingerprint | Yes, same SHA-256 and size as RELEASE_HISTORY.md |

The ZIP contains the allowlisted plugin files only. It does not contain `LICENSE`. A conforming public distribution attaches `LICENSE` beside the ZIP and says the archive must not be copied alone. Putting `LICENSE` inside the archive would change the hash and needs a separate decision.

Local ZIP files are gitignored and were not committed or uploaded. No GitHub release was created.

Commit `ced5416f1ace24575cab10d739d2789ae253d46f` contains the qualification record and no plugin changes. It was packaged twice on 2026-12-01. Both archives were byte-identical to each other and to the build of `5abb8b2eda5013cd599c8b7354321595d75891dd`. SHA-256 remained `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`.

This paragraph is a later documentation commit. Rebuild whatever commit will actually be published, including this one, and require the same SHA-256. The pull request records that later rebuild.

## Security and privacy audit

Method: pattern and manual review of all 73 blobs reachable from `--all`, plus commit metadata, branches, tags, and GitHub repository metadata. Patterns covered private keys, common token prefixes, email addresses, phone numbers, Drive URLs, and known owner-name fragments. The extracted ZIP payload was scanned for email addresses, private-key markers, Drive URLs, and owner-name fragments.

Verified in this repository:

- No credentials, private keys, populated registers, transcripts, or document IDs in tracked blobs or the ZIP.
- The only email address in file content is `synthetic@example.invalid` in packaging tests.
- Templates are blank. `templates/DOCUMENT_REGISTER.example.yaml` has null record locations.
- Payload scan of the ZIP found no email, private-key marker, Drive URL, or owner-name fragment.
- Relative Markdown links: 45 checked, none missing.
- GitHub repository visibility at audit time: private. No releases and no tags. Unauthenticated fetch of the releases URL returned 404, which matches a private repository with no release.
- The existing installed plugin was not modified.

Findings that need an owner decision before visibility changes:

- All three commits carry the repository owner's GitHub login and an organizational email address in author and committer metadata. That identity is not in the ZIP. It becomes visible if the repository is made public. History was not rewritten.
- `README.md` and `QUICKSTART.md` link to `https://github.com/sdivyesh/ceo-development-os`. The account login is part of that product URL.
- `docs/ARCHITECTURE.md` names the future store slug `projects/ceo-development-os`. It is not a document ID.

This scan is not a guarantee that no private fact exists.

## Intellectual property

Proposed terms are the standard MIT license in `LICENSE`, copyright line `Copyright (c) 2026 CEO Development OS contributors`. GitHub license metadata on the default branch is still empty because `LICENSE` is not on `main`.

Owner confirmation is still required for:

- Rights to distribute all software and documentation, and acceptance of that copyright line. "Contributors" is not a named person or entity.
- MIT as the distribution license. It is proposed, not recorded as an approved decision.
- International Coaching Federation references. The charter cites two ICF URLs and disclaims certification. The six canonical domains are this product's model, not a copy of the ICF competency list. No verbatim ICF competency or ethics text was identified in review. "ICF" remains their trademark. This client received HTTP 403 for both cited URLs, so link liveness was not confirmed.
- Shipping `LICENSE` beside the unchanged ZIP, rather than inside it.

Test dependencies are not distributed. No third-party source tree is vendored in the archive.

Payload wording left unchanged so the RC5 hash stays stable:

- `plugin/plugin.json` still says "Private ICF-informed" and describes controlled memory and adaptive learning. RC5 does not configure persistent memory. Release notes have to carry that limitation unless a later wording change is approved.
- The charter still says it is not a replacement for the owner's approved personal charter.

## Documentation consistency

Historical notes that said "no public release" described the pre-qualification boundary. They are not publication approval. Current product docs now distinguish a prepared experimental preview from merge, visibility, and publication, which remain unapproved. `docs/STANDALONE_QUALIFICATION.md` stays a historical migration record.

## 2026-12-02 source rerun

Before the governance commit, on the same host and pinned dependencies, `python scripts/validate.py` passed and both test commands passed 22/22. Normal runtime 2.994s. Optimized runtime 3.094s. The diff from `c87a68aa39e004a193adb2a386cd7f06bc987c21` contained no plugin, schema, or allowlist changes and no email addresses, tokens, or Drive URLs. The confirming rebuild belongs to the exact commit that is tagged.

## 2026-12-02 approvals

The maintainer confirmed personal ownership and redistribution rights, the copyright line `Copyright (c) 2026 Divyesh Shah`, public exposure of the existing git author metadata, and distribution of LICENSE beside the ZIP. MIT and sole-maintainer governance were already approved. Independent installation is deferred for this preview only and is not marked passed. A visibility change was not approved.

Both ICF citation URLs returned HTTP 403 to HEAD and GET requests from this client on 2026-12-02. Link liveness is unresolved. The plugin files containing those URLs were not modified.

Access review of the GitHub repository, without granting or revoking access:

- Collaborators: `sdivyesh` only, role admin. No teams, invitations, or deploy keys.
- Webhooks: none. Actions enabled with all actions allowed, no workflows, no environments, and no Actions secrets. Pages is not configured.
- Auto-merge is disabled. Merge, squash, and rebase merges are allowed. Branch deletion on merge is off.
- Branch protection and rulesets returned HTTP 403 because this private repository's plan does not expose them. They were not changed. Installed GitHub Apps could not be listed with the available token. Private vulnerability reporting returned HTTP 404.

## Tagged source and asset check

Tag `v2.0.0-rc.5` points at `7b451a23d1ebb2059ffac56e321d13b50bda6fe5`. That commit was qualified on macOS 26.6.2, Darwin arm64, Python 3.13.7, PyYAML 6.0.2, and jsonschema 4.23.0. Static validation passed. Normal tests were 22/22 in 3.092s. Optimized tests were 22/22 in 3.169s. Two builds were byte-identical: 35,480 bytes, 24 files, SHA-256 `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`.

The prerelease is https://github.com/sdivyesh/ceo-development-os/releases/tag/v2.0.0-rc.5. It is a prerelease, not a draft. Assets are `ceo-development-os-2.0.0-rc.5.zip`, `LICENSE`, and `SHA256SUMS.txt`. An authenticated download matched `SHA256SUMS.txt` and the LICENSE copyright line. The repository remained private. Unauthenticated requests returned 404. This paragraph is a later documentation commit. The tag was not moved.

## Not verified

- Independent eligible-account installation. Deferred for v2.0.0-rc.5; protocol retained in `INDEPENDENT_SMOKE_TEST.md`.
- Runtime cases H01–H14, automatic voice invocation, live research quality, and longitudinal effectiveness.
- Unauthenticated download after a visibility change. Visibility remains private.
- Contents of the historical source repository that supplied the original RC1–RC5 commits.
- Branch protection, rulesets, and installed GitHub Apps, for the access reasons above.
