import unittest
from unittest.mock import patch
from handlerswin import UserHandlerWin

class TestUserHandler(unittest.TestCase):
    @patch('handlerswin.Wordwin')
    def test_user_word_automation(self, mock_wordwin):
        """Test user handler Word automation"""
        handler = UserHandlerWin()
        action = handler.work({"actions": []})
        action["run"]()
        self.assertTrue(mock_wordwin.called)

if __name__ == '__main__':
    unittest.main()