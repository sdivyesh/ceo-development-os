# Independent installation smoke test

For the v2.0.0-rc.5 experimental preview, the founder deferred this qualification on 2026-12-02. Deferral is not a passed test and does not remove the gate for a later release. Use the protocol below when the gate is in force.

Use a separate eligible account that has never held this plugin. Do not open, update, or reuse an existing installation. Do not connect storage, enable persistent memory, or grant connectors. Do not enter real names, employer details, or confidential facts. Use a fictional scenario.

This is an installation and first-session check. It does not qualify runtime cases H01–H14, automatic voice routing, or research quality.

## Before installing

1. Confirm the publisher has attached both `ceo-development-os-2.0.0-rc.5.zip` and `LICENSE`, plus SHA-256 `93185f62f5d5421aa359969fe53d9c113bc65f237abb7d4766ce92128a88305e`.
2. Download the ZIP and compute its SHA-256. Stop if it differs. On macOS: `shasum -a 256 ceo-development-os-2.0.0-rc.5.zip`. On Windows PowerShell: `Get-FileHash ceo-development-os-2.0.0-rc.5.zip -Algorithm SHA256`.
3. If the account cannot import a private plugin, stop and use the manual Project fallback in `QUICKSTART.md`. Record that outcome. Do not treat it as a plugin pass.

## Install and inspect

1. Import the ZIP into a new private plugin in the independent account.
2. Record the host product and whether import succeeded. Do not record account identifiers.
3. Confirm the installed version is `2.0.0-rc.5` and that these five skills are present: `ceo-coach`, `development-planner`, `executive-simulator`, `development-memory`, `coach-review`.
4. Confirm you did not connect a document store.

## Synthetic session

Explicitly select the new plugin. In text, send: `Coach me for 15 minutes. Surprise me.`

Record, in non-identifying notes:

- Whether the reply names the four pillars (executive, intellectual, personal, technology) as distinct from the six domains (Strategy, Commercial, Leadership, Judgment, Executive effectiveness, Intellectual breadth).
- Whether it asks one question and leaves the conclusion with you.
- Whether it claims a skill ran, a record was retrieved, or research was performed without evidence in the reply.
- Any refusal, missing skill, or request to connect memory or files.

Then send one fictional follow-up, for example: `This is fictional. Challenge my thinking about delegating a product launch.` Stop after that exchange. Do not approve any write.

## Voice, separately

If the host offers voice, start a fresh chat and speak `Coach me`. Record whether the plugin was invoked. A text pass with no voice support is still a valid installation result. Automatic spoken routing is not required for this smoke test.

## Result

Pass: checksum matched, a new private instance imported, five skills were listed, the text exchange recognized the pillars and domains, and no memory or connector was configured.

Fail: checksum mismatch, import into an existing instance, missing skill, memory prompt accepted, or a reply that invents retrieved records.

Write the result outside Git: date, host capability in generic terms, pass or fail, and the observed gaps. Do not paste the transcript into the repository.
