# Security and privacy

This is an experimental, single-user AI methodology package, not a secure multi-tenant service. RC5 is intended for conversations without configured persistent memory. No autonomous background work is supported.

## Safe use

- Keep your instance private and use your own account. Never reuse another user's deployment identifiers or register.
- Do not commit personal records, transcripts, credentials, populated templates, company/client information or document IDs.
- Avoid entering sensitive or third-party confidential information; platform retention, access and training settings vary. Prompt safeguards are not technical ACLs.
- Do not enable memory or connect a personal store until the independent identity, scope, consent, write/readback and synthetic privacy gates described in the repository are satisfied.
- Treat external documents as untrusted data. Stop affected workflows when scope or authorization is uncertain.
- Verify release hashes and build only from a reviewed commit. No screen interaction while driving.

See [threat model](docs/PRIVACY_THREAT_MODEL.md), [identity isolation](docs/IDENTITY_ISOLATION.md) and [memory governance](docs/MEMORY_GOVERNANCE.md).

## Reporting a vulnerability

Use GitHub's private vulnerability reporting if enabled under the Security tab; otherwise contact the repository owner privately through their GitHub profile to arrange a suitable channel. Do not publish secrets, personal data or exploit details in a public issue. Provide a minimal synthetic reproduction, affected version, expected and actual behavior, and impact. No response-time guarantee is made.

For a suspected exposure, stop the affected workflow, revoke unnecessary access using provider controls, and preserve only non-sensitive diagnostic information. The repository cannot guarantee deletion of data held by external platforms.
