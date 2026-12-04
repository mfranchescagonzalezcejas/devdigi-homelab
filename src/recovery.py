"""Pure recovery diagnostic examples; no host access or mutation."""

from __future__ import annotations


def parse_containers(output: str) -> list[dict[str, str]]:
    containers = []
    seen_names = set()
    valid_states = {
        "created", "restarting", "running", "removing",
        "paused", "exited", "dead",
    }

    for line_number, line in enumerate(output.splitlines(), 1):
        fields = line.split("\t", 3)
        if len(fields) != 4:
            raise ValueError(
                f"Malformed Docker inventory row {line_number}: "
                "expected four tab-separated fields."
            )

        name, state, status, project = (
            field.strip() for field in fields
        )
        state = state.lower()
        status = status.lower()

        if not name or not state or not status:
            raise ValueError(
                f"Malformed Docker inventory row {line_number}: "
                "container name, state and status must be non-empty."
            )
        if state not in valid_states:
            raise ValueError(
                f"Malformed Docker inventory row {line_number}: "
                f"unknown container state {state!r}."
            )
        if name in seen_names:
            raise ValueError(
                f"Malformed Docker inventory: duplicate container name {name!r}."
            )

        seen_names.add(name)
        containers.append({
            "name": name,
            "state": state,
            "status": status,
            "project": project,
        })

    return containers


def classify_project(project: str, containers: list[dict[str, str]], docker_ok: bool) -> tuple[str, str]:
    if not docker_ok:
        return "blocked", "Docker inventory unavailable; service state is unknown."

    matches = [item for item in containers if item["project"] == project]
    if not matches:
        return "absent", "No containers found for this Compose project."

    states = [item["state"] for item in matches]
    statuses = [item["status"] for item in matches]

    if any(state in ("restarting", "dead") for state in states):
        return "unhealthy", "At least one container is restarting or dead."
    if any("unhealthy" in status for status in statuses):
        return "unhealthy", "At least one container reports an unhealthy healthcheck."
    if all(state == "running" for state in states):
        if any("(health: starting)" in status for status in statuses):
            return "unhealthy", "At least one container is still starting its healthcheck."
        return "healthy", "All project containers are running."
    if all(state in ("exited", "created") for state in states):
        return "stopped", "Project containers exist but are not running."
    return "unhealthy", "Project containers have mixed or unexpected states."
