import unittest
from unittest.mock import patch
from mainwin import main

class TestFullWorkflow(unittest.TestCase):
    @patch('mainwin.agent_worker')
    @patch('mainwin.load_config')
    @patch('mainwin.validate_config')
    def test_main_workflow(self, mock_validate, mock_load, mock_worker):
        """Test complete main workflow"""
        mock_load.return_value = {
            "role": "user",
            "work_start_time": "09:00:00",
            "work_end_time": "18:00:00",
            "activity_rate": 0.8
        }
        mock_validate.return_value = True
        
        main()
        
        self.assertTrue(mock_worker.called)

if __name__ == '__main__':
    unittest.main()