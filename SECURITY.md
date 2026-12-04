# Security boundaries

This public portfolio contains synthetic examples and selected reusable code. It intentionally excludes credentials, tokens, private keys, real environment files, private infrastructure identifiers, production logs, database contents, backups, internal access instructions and operational configuration.

The private operational repository and its mirror must never be mirrored into the public project. The public repository should start with a clean history, use an explicit file allowlist, and pass manual privacy review and automated secret scanning before publication or synchronization. Public CI must not use production credentials or reach the private environment.

No example is a production deployment instruction. No server, filesystem, Docker daemon or network is accessed by the included tests or demo.

The portfolio is licensed under MIT. A vulnerability-reporting contact must be selected before the installable distribution is released. Do not put sensitive evidence into public issues.
