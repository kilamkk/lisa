import unittest
from unittest.mock import patch
from mainwin import agent_worker

class TestAgentIntegration(unittest.TestCase):
    @patch('behaviourwin.BehaviourWin.run_loop')
    def test_agent_worker(self, mock_run):
        """Test agent worker integration"""
        test_config = {
            "role": "user",
            "work_start_time": "09:00:00",
            "work_end_time": "18:00:00",
            "activity_rate": 0.8
        }
        agent_worker(test_config)
        self.assertTrue(mock_run.called)

if __name__ == '__main__':
    unittest.main()