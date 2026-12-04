# Example: fail-closed service diagnosis

The sample in `src/recovery.py` contains two pure functions extracted from the private recovery implementation. `parse_containers` validates a normalized four-column Docker inventory; `classify_project` interprets a selected Compose project when the inventory is known to have succeeded. Neither function collects live evidence or performs any action.

| Result | Interpretation |
| --- | --- |
| `healthy` | The inspected project containers are running and no reported unhealthy/starting state is present. This is not application-level health proof. |
| `stopped` | Matching containers exist but are stopped or created. |
| `absent` | No matching containers exist in a successfully collected inventory. |
| `unhealthy` | Restarting, dead, starting, unhealthy, mixed or unexpected states. |
| `blocked` | Inventory unavailable; runtime state unknown. |

Malformed inventory rows, duplicate names and unknown container states are rejected by the parser. The classifier expects normalized input from the parser and a truthful inventory-success flag; it is not a general validation API. No output is authorization to mutate a host.

Run `python3 examples/recovery_demo.py` to see synthetic examples. The tests exercise malformed evidence and representative classification states. The full private implementation also handles remote identity and storage prerequisites, which are deliberately not published in this initial excerpt.
