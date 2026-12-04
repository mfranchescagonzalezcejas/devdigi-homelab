# Architecture and engineering decisions

## Separation of responsibilities

The existing personal installation uses two nodes. The stable node holds persistent data, shared storage, network entry points and selected household services. A secondary node runs compute and control workloads. Availability of secondary workloads is not assumed to be continuous. A compute outage should not be confused with loss of stored data.

The public design will use configurable node identities, paths, networks and storage contracts rather than assuming this particular topology. A single-node installation is the proposed first installer target.

## GitOps-oriented management

Git is the authority for versioned desired configuration; runtime data, secrets and backups are separate. The private operator workflow includes validation, drift detection, deployment preview, selected-node apply, synchronization preview and apply, administrative locking and recovery diagnosis. Approval gates and transactional rollback mechanisms are part of the design. Continuous automatic reconciliation has not been established as a public capability; this is a GitOps-oriented workflow rather than a claim of full autonomous GitOps.

## Recovery before mutation

Runtime health cannot be inferred merely from the state of a systemd wrapper. Inspect the declared service's actual container state and required dependencies. If a probe fails, report unknown or blocked rather than assuming a service is absent. A storage contract requires an unambiguous exact mount, correct filesystem identity and required options. Multiple exact mount records are ambiguous even when the underlying storage seems to match. Do not repair mounts from a read-only diagnostic.

The private code includes Phase 1 read-only recovery diagnosis. The public example exposes only two pure functions from that implementation. The executable recovery phase, portable configuration schema and install/update lifecycle remain future work.

## Application hosting

Hosting personal applications is a planned independent workstream. Deployment, persistence, monitoring, authentication, backup/restore and rollback must be demonstrated for the selected node before a production migration. Production application configuration and user data are outside this repository.
