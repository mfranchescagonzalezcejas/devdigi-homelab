"""Run synthetic recovery diagnostics without contacting a server."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.recovery import classify_project, parse_containers

inventory = parse_containers(
    "app\trunning\tUp (healthy)\tdemo\n"
    "db\trunning\tUp\tdemo\n"
    "worker\texited\tExited (0)\tworker-demo\n"
)
for name, ok in [("demo", True), ("worker-demo", True), ("missing", True), ("demo", False)]:
    status, reason = classify_project(name, inventory, ok)
    print(f"{name}: {status} — {reason}")
