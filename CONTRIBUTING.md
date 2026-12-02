# Contributing

CEO-DOS is an open-source project with a founder-led, sole-maintainer model. Divyesh Shah maintains the canonical repository. You may open issues and propose pull requests. You do not receive write or administrative access. Only the maintainer authorizes canonical changes, merges, roadmap decisions, and official releases.

The [MIT License](LICENSE) applies to independent copies. You may use, modify, and redistribute those copies, including commercially, if you keep the copyright and permission notice with them. Authority over this repository is separate from those MIT rights.

Feedback, synthetic coaching scenarios, documentation corrections, and narrowly scoped engineering improvements are welcome.

Start with a reproducible example: version/commit, account or host capability in non-identifying terms, prompt using fictional details, expected behavior, observed behavior, and limitations. Do not post coaching transcripts, real names, company information, private IDs, or credentials. Use [private security reporting guidance](SECURITY.md) for vulnerabilities.

Read [AGENTS.md](AGENTS.md), [current state](docs/CURRENT_STATE.md), and [roadmap](docs/DEVELOPMENT_ROADMAP.md). Open an issue or discuss scope before material changes. Preserve the four pillars, six canonical domains, five skills, and consent boundaries unless a change is explicitly accepted. Do not add automatic memory, broad access, or autonomy by default.

For source changes, install the pinned development dependencies and run:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
```

For packaging follow the [installation guide](docs/INSTALLATION_GUIDE.md). Distinguish static tests, synthetic cases, runtime behavior and actual developmental evidence. Never claim a skill executed, a record was retrieved, or a test passed without evidence.

Submit a focused pull request with rationale, test evidence, and known limitations. Contributions are accepted under the repository's MIT terms. Submit only material you have rights to contribute. The maintainer decides whether a proposal becomes part of the canonical repository.
