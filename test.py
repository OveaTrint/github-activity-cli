import io
import unittest
from argparse import Namespace
from unittest.mock import patch
from urllib import

from main import  show_events


class TestMain(unittest.TestCase):
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_no_recent_activity(self, mock_stdout):
        args = Namespace(username="devrel")
        show_events(args)

        self.assertEqual(
            mock_stdout.getvalue(),
            f"User '{args.username}' has no recent activity\n",
        )


if __name__ == "__main__":
    unittest.main()
