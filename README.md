# DevDigi Homelab

[![Pipeline status](https://gitlab.com/mfranchescagonzalezcejas/devdigi-homelab/badges/main/pipeline.svg)](https://gitlab.com/mfranchescagonzalezcejas/devdigi-homelab/-/pipelines)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Reproducible self-hosted infrastructure on repurposed hardware.**

DevDigi Homelab is a personal infrastructure engineering project built around Debian, Docker Compose, a custom management CLI and GitOps-oriented configuration management. It separates storage and household-critical workloads from secondary compute and control services.

This repository is the **public portfolio edition**. It contains selected, sanitized engineering examples and documentation, not the private production configuration. The portable installer is planned, not available yet.

## Engineering highlights

- Declarative, versioned per-node configuration and controlled deployment.
- Custom Bash/Python operator CLI for validation, deployment planning, configuration drift and read-only recovery diagnosis.
- GitLab as the primary source repository, with Jenkins-based validation in the private environment.
- Docker Compose and systemd service lifecycle management, explicit storage contracts and fail-closed diagnostics.
- Monitoring, backups and recovery procedures, with separate acceptance gates for operations that change state.

## Architecture

```mermaid
flowchart TD
  DEV[Developer workstation] --> G[GitLab: desired state and review]
  G --> CI[Jenkins: validation]
  CI --> CLI[Approved reconciliation via Homelab CLI]
  CLI --> S[Storage and stable services]
  CLI --> C[Secondary compute and control]
  S <-->|Shared storage contract| C
  S --> M[Monitoring and diagnostics]
  C --> M
```

The diagram abstracts the private installation. Node identifiers, network addresses, disk identities, access details and private application data are intentionally omitted.

| Domain | Technologies in the private installation |
| --- | --- |
| OS and lifecycle | Debian, Docker Compose, systemd |
| Personal cloud | Nextcloud, MariaDB, Redis |
| Media | Jellyfin, Navidrome, media library management |
| Automation | n8n |
| Networking | Caddy, Pi-hole, private remote administration |
| Engineering | Python, Bash, GitLab, Jenkins |
| Observability | Uptime Kuma, Homepage, Beszel |
| Data protection | Restic and service-specific backup procedures |

## Try an offline engineering example

The included Python module extracts the inventory parser and Compose-project classifier from the existing recovery diagnostic. It does not connect to a server, invoke Docker or make changes. Its fixtures are synthetic.

Requirements: Python 3.10+; no third-party packages required.

```sh
python3 -m unittest discover -s tests -v
python3 examples/recovery_demo.py
```

A successful diagnostic is not permission to restart a service. See [the recovery example](docs/recovery.md) for the state semantics and limitations.

## Documentation

- [Architecture and engineering decisions](docs/architecture.md)
- [Read-only recovery example](docs/recovery.md)
- [Roadmap and project status](docs/roadmap.md)
- [Security and publication boundaries](SECURITY.md)

## Project status

The private homelab is an operational personal project, with further reliability and recovery work ongoing. This public edition demonstrates selected validated implementation techniques; it is not a turnkey distribution, a production configuration, or a claim that every service or failure scenario is supported.

The long-term goal is a modular installer for a clean supported Debian host, with opt-in profiles, safe planning, explicit approval, and reproducible service management.

## Repository governance

- [GitLab](https://gitlab.com/mfranchescagonzalezcejas/devdigi-homelab): canonical public repository, issue tracking, merge requests and CI.
- [GitHub](https://github.com/mfranchescagonzalezcejas/devdigi-homelab): one-way public mirror.

Development and contributions are coordinated through GitLab. The private operational repository is separate from both.

## License

DevDigi Homelab's original code and documentation are released under the [MIT License](LICENSE).

Third-party applications and dependencies retain their respective licenses. This repository does not relicense those projects.
