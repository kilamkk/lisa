import unittest
from unittest.mock import patch
from handlerswin import DevHandlerWin

class TestDevHandler(unittest.TestCase):
    @patch('handlerswin.safe_run_win')
    def test_dev_commands(self, mock_run):
        """Test dev handler commands"""
        handler = DevHandlerWin()
        action = handler.work({"actions": []})
        action["run"]()
        self.assertTrue(mock_run.called)

if __name__ == '__main__':
    unittest.main()