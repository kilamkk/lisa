import unittest
from unittest.mock import patch
from behaviourwin import BehaviourWin
import datetime

class TestBehaviourWin(unittest.TestCase):
    def setUp(self):
        self.config = {
            "role": "user",
            "work_start_time": "09:00:00",
            "work_end_time": "18:00:00",
            "activity_rate": 0.8
        }
        
    def test_is_active_during_work_hours(self):
        """Test isActive during work hours"""
        behaviour = BehaviourWin(self.config)
        test_time = datetime.time(12, 0, 0)
        with patch('datetime.datetime') as mock_datetime:
            mock_datetime.now.return_value.time.return_value = test_time
            self.assertTrue(behaviour.isActive())
            
    def test_is_active_outside_work_hours(self):
        """Test isActive outside work hours"""
        behaviour = BehaviourWin(self.config)
        test_time = datetime.time(20, 0, 0)
        with patch('datetime.datetime') as mock_datetime:
            mock_datetime.now.return_value.time.return_value = test_time
            self.assertFalse(behaviour.isActive())

if __name__ == '__main__':
    unittest.main()