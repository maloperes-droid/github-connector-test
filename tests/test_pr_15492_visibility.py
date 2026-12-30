import unittest


def edit_visibility(is_fork: bool, requested_visibility: str) -> str:
    """Simulation minimale de la garde introduite par cli/cli#15492."""
    if is_fork:
        raise ValueError("cannot change the visibility of a forked repository")
    return requested_visibility


class TestPullRequest15492(unittest.TestCase):
    def test_fork_visibility_change_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot change the visibility of a forked repository"):
            edit_visibility(True, "private")

    def test_non_fork_visibility_change_is_allowed(self):
        self.assertEqual(edit_visibility(False, "private"), "private")


if __name__ == "__main__":
    unittest.main()
