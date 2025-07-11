import unittest
from unittest.mock import patch, MagicMock
from wordwin.wordwin import Wordwin
import os

class TestWordWin(unittest.TestCase):
    @patch('wordwin.wordwin.Application')
    @patch('wordwin.wordwin.os.path.exists', return_value=True)
    def test_word_automation(self, mock_exists, mock_app):
        """Test Word automation initialization"""
        mock_app_instance = MagicMock()
        mock_app.return_value = mock_app_instance
        mock_window = MagicMock()
        mock_app_instance.window.return_value = mock_window
        
        # Test with iteration
        word = Wordwin(iteration=5)
        self.assertTrue(mock_app.called)
        self.assertTrue(mock_window.wait.called)

if __name__ == '__main__':
    unittest.main()