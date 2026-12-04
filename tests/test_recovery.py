"""Synthetic tests for the extracted diagnostic functions."""
import unittest
from src.recovery import classify_project, parse_containers


def state(rows, ok=True, project="demo"):
    return classify_project(project, parse_containers(rows), ok)[0]


class RecoveryTests(unittest.TestCase):
    def test_running(self):
        self.assertEqual(state("app\trunning\tUp (healthy)\tdemo\ndb\trunning\tUp\tdemo"), "healthy")

    def test_stopped(self):
        self.assertEqual(state("app\texited\tExited (0)\tdemo"), "stopped")

    def test_absent(self):
        self.assertEqual(state("app\trunning\tUp\tother"), "absent")

    def test_unavailable_inventory(self):
        self.assertEqual(state("", False), "blocked")

    def test_unhealthy(self):
        self.assertEqual(state("app\trunning\tUp (unhealthy)\tdemo"), "unhealthy")

    def test_starting(self):
        self.assertEqual(state("app\trunning\tUp (health: starting)\tdemo"), "unhealthy")

    def test_restarting(self):
        self.assertEqual(state("app\trestarting\tRestarting\tdemo"), "unhealthy")

    def test_dead(self):
        self.assertEqual(state("app\tdead\tDead\tdemo"), "unhealthy")

    def test_mixed(self):
        self.assertEqual(state("app\trunning\tUp\tdemo\ndb\texited\tExited\tdemo"), "unhealthy")

    def test_normalization(self):
        result = parse_containers("app\t RUNNING \tUp (Healthy)\tdemo")
        self.assertEqual(result, [{"name": "app", "state": "running", "status": "up (healthy)", "project": "demo"}])

    def test_incomplete(self):
        with self.assertRaisesRegex(ValueError, "four tab-separated fields"):
            parse_containers("app\trunning\tUp")

    def test_empty_field(self):
        with self.assertRaisesRegex(ValueError, "must be non-empty"):
            parse_containers("app\t\tUp\tdemo")

    def test_unknown_state(self):
        with self.assertRaisesRegex(ValueError, "unknown container state"):
            parse_containers("app\tunknown\tUp\tdemo")

    def test_duplicate_name(self):
        with self.assertRaisesRegex(ValueError, "duplicate container name"):
            parse_containers("app\trunning\tUp\tdemo\napp\texited\tExited\tdemo")

    def test_empty_project(self):
        self.assertEqual(parse_containers("standalone\trunning\tUp\t")[0]["project"], "")

    def test_empty_inventory(self):
        self.assertEqual(parse_containers(""), [])


if __name__ == "__main__":
    unittest.main()
