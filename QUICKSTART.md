# Quickstart

CEO-DOS is an experimental, independently installed AI developmental framework. You do not need to connect a calendar, email or personal document store to try a coaching conversation.

## Option A — install a reviewed plugin (where supported)

1. On the repository [Releases page](https://github.com/sdivyesh/ceo-development-os/releases), download `ceo-development-os-2.0.0-rc.5.zip`, `LICENSE`, and `SHA256SUMS.txt` from the `v2.0.0-rc.5` prerelease. Keep the license with the archive. If those assets are not visible, the repository may still be private, or use Option B. Developers can also build from the reviewed commit in the installation guide.
2. Verify the downloaded ZIP against the published SHA-256 checksum (for example, on macOS run `shasum -a 256 filename.zip`; on Windows PowerShell run `Get-FileHash filename.zip -Algorithm SHA256`).
3. If your ChatGPT account offers a supported private Plugin creation/import workflow accepting this package, create your own private instance. Do not reuse another person's plugin identity or storage. If the workflow is unavailable, use Option B.
4. Explicitly select your installed plugin and start in text with "Coach me for 15 minutes. Surprise me." Verify that it recognizes the four pillars and six canonical competency domains in the repository.
5. Try voice only if your host supports it; automatic spoken routing is not guaranteed. Do not use screen interactions while driving.

## Option B — manual Project fallback

If you can create a ChatGPT Project, create a private Project and use the coaching charter and session protocol in `plugin/skills/ceo-coach/references/` as its reference documents. Add the five skill instructions and relevant reference files as supported, and tell the Project to use them as its coaching methodology. Begin with the same example prompts. This is a manual adaptation, not equivalent to installing the plugin; routing and reference use must be checked and may vary.

## First conversation

Describe what you would like to explore, your preferred conversational style, and any boundaries. Start with a fictional or low-sensitivity scenario. Ask one question at a time, request alternatives, and challenge the AI if it agrees too readily. You own the agenda and conclusions.

Do not configure persistent memory, connect personal records, or grant broad connector access as part of this quickstart. Native ChatGPT context and retention depend on your account settings; they are not a verified developmental record.

Read [onboarding](docs/ONBOARDING.md), [security](SECURITY.md) and [release notes](docs/PUBLIC_PREVIEW.md). For developer builds, see [installation](docs/INSTALLATION_GUIDE.md).
