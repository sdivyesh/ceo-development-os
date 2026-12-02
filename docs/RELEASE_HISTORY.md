# Release history
System-only provenance; historical qualification claims below are recorded reports, not fresh independent test execution. Source commits identify release payloads; documentation-only commits do not change the installed version.
| Release | Date | Source commit | Deployment / scope |
|---|---|---|---|
| RC1 | Nov 24 | bd6e6304c31db1fce85ad6acac2a362780592d83 | Staged five-skill foundation, not installed |
| RC2 | Nov 24 | b8ba85474dfd71aaf2bb9474e992fea2673341f0 | Installed, retained; memory safety and qualification |
| RC3 | Nov 24 | 497e429fb51874d1e6336edb008aa07cf8801fcc | Installed, retained; canonical fidelity |
| RC4 | Nov 25 | 0943b15c8208868e1e56d9207960668003bd0f04 | Installed, retained; intellectual development |
| RC5 | Nov 25 | d81f86a89a4f64a692903cb432c8875b338937c1 | Current private release; technology intelligence |
## RC5 qualification record
Prior staging qualification report: 21/21 regression tests normal and optimized Python, static/schema fixtures, 24 allowlisted payload blobs, two identical builds, 35,480 bytes; SHA256 93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e. Isolated local commit aab9ded16aa1fbb8bf236f0f13e56de6431aa5cb of verified inputs, not full remote checkout; Python 3.13.5, PyYAML 6.0.3 and jsonschema 4.26.0 differ from declared dependency pins for latter two. No independent rerun for documentation update.
RC2 archive SHA256 2e230a039b51c2c5a3c1abd9e66d57eb16f9c11281919229103aa51d65a18caa; RC3 5febcc82166f899a679b376d04b3b405ffa8c2450df99f42d999cfcfab59ecf1; RC4 476c02e362bb11c97877b318d48b8ee6cf23bc5442f10b6af61ef822e76d4ac7 (historical reported fingerprints).
## Documentation milestone
Nov 25: roadmap, current state, architecture, decision log, release history, README and AGENTS synchronized. No payload/version change or deployment; no new release archive. Verify actual installed state and branch when resuming.

## Standalone repository migration
2026-11-25: clean snapshot of RC5 source; no change to payload, no reinstall. Historical source hashes identify prior release commits, not necessarily objects in this repository. Original history remains outside this repository. Private deployment IDs and instance metadata are not distributed. Migration qualification is tracked separately. Runtime acceptance remains pending.

## Public preview qualification
2026-12-01: documentation and proposed MIT license on `release/public-preview-rc5`. No payload or version change and no published release. Fresh static and synthetic evidence, two deterministic builds, and the security review are in PUBLIC_RELEASE_QUALIFICATION.md. The reproduced archive SHA-256 is `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`. Independent installation and publication remain open at that date.

## Experimental prerelease approval
2026-12-02: maintainer approved MIT attribution `Copyright (c) 2026 Divyesh Shah`, sole-maintainer governance, retention of existing git history, LICENSE beside the ZIP, and a private GitHub prerelease `v2.0.0-rc.5`. Independent installation is deferred for this preview only. The plugin payload is unchanged. Tag `v2.0.0-rc.5` points at `7b451a23d1ebb2059ffac56e321d13b50bda6fe5`. The ZIP SHA-256 is `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`. A later documentation commit records that publication and is not the tagged source. Visibility is not changed by this record.
