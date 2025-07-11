import unittest
from unittest.mock import patch
from handlerswin import browser_search_automation

class TestBrowserAutomation(unittest.TestCase):
    @patch('handlerswin.safe_run_win')
    def test_browser_fallback(self, mock_run):
        """Test browser automation fallback"""
        browser_search_automation("https://example.com", "test")
        self.assertTrue(mock_run.called)

if __name__ == '__main__':
    unittest.main()