import unittest
from unittest.mock import patch
from handlerswin import AdminHandlerWin

class TestAdminHandler(unittest.TestCase):
    @patch('handlerswin.safe_run_win')
    def test_admin_commands(self, mock_run):
        """Test admin handler commands"""
        handler = AdminHandlerWin()
        action = handler.work({"actions": []})
        action["run"]()
        self.assertTrue(mock_run.called)

if __name__ == '__main__':
    unittest.main()