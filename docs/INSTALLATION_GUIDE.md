# Installation and qualification (RC5)

For business users, start with the [quickstart](../QUICKSTART.md). Use only an approved release ZIP plus license and checksum, where available. Account and host capabilities vary. If private plugin creation is unavailable, the quickstart provides a manual Project adaptation.

## Developer build

Prerequisites: Git, Python 3, requirements-dev.txt dependencies; a clean checkout of a reviewed commit. From repository root:

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
git rev-parse HEAD
```

Record the full reviewed SHA and actual environment. Then run `python scripts/package.py --ref FULL_REVIEWED_SHA` (replace placeholder with the exact 40-character SHA). Review the 24-file allowlist, verify ZIP contents and SHA256, and build twice to check determinism. The unchanged RC5 ZIP contains only the plugin payload. The approved distribution attaches the repository LICENSE beside the ZIP and requires that copyright and permission notice to accompany copies or substantial portions. Do not add private data to source. The 2026-12-01 qualification build is recorded in [public release qualification](PUBLIC_RELEASE_QUALIFICATION.md). Rebuild the exact commit you intend to publish. Expected archive SHA-256: `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`. Stop if a build of unchanged plugin bytes does not match.

## Install your own instance

Use a supported private Plugin Creator/import workflow, if available, with the reviewed ZIP. Create your own instance; existing owners update their own verified plugin only with separate approval. Never reuse another user's Plugin ID, account or storage mapping. Verify five skills, four pillars, six canonical domains, explicit selection and natural invocation separately. Start with "Coach me"; follow [onboarding](ONBOARDING.md). No assumption of automatic routing or connector support. An independent installation test is a release gate.

## Memory and future gates

Memory is optional and unconfigured by default. Separately approve isolated synthetic storage; verify owner/scope, exact private register, scoped read-only retrieval, approved synthetic append, duplicate/conflict/timeout/suppression/injection, two-identity isolation and voice safety. Connector scope is not folder ACL. Real migration requires separate approval, source preservation, permissions and verification, then canonical designation. No screen interaction while driving. No automated cutover. Retain Project fallback, stop Plugin use if desired, uninstall only on request; corrective entries or user-managed restore. Runtime qualification remains pending; no guarantees from source tests.
