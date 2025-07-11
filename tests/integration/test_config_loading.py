import unittest
from unittest.mock import patch
from mainwin import load_config
import os
import json

class TestConfigLoading(unittest.TestCase):
    def setUp(self):
        self.test_config = {
            "role": "user",
            "work_start_time": "09:00:00",
            "work_end_time": "18:00:00",
            "activity_rate": 0.8
        }
        
    def test_load_valid_config(self):
        """Test loading a valid config file"""
        with patch('builtins.open', unittest.mock.mock_open(read_data=json.dumps(self.test_config)) as mock_file:
            config = load_config()
            self.assertEqual(config["role"], "user")
            self.assertEqual(config["work_start_time"], "09:00:00")
            
    def test_load_invalid_config(self):
        """Test loading invalid config file"""
        with patch('builtins.open', unittest.mock.mock_open(read_data='invalid json')):
            config = load_config()
            self.assertIsNone(config)

if __name__ == '__main__':
    unittest.main()