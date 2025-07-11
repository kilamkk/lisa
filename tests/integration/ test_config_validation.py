import unittest
from mainwin import validate_config

class TestConfigValidation(unittest.TestCase):
    def test_valid_config(self):
        """Test validation of correct config"""
        valid_config = {
            "role": "admin",
            "work_start_time": "08:00:00",
            "work_end_time": "17:00:00",
            "activity_rate": 1.0
        }
        self.assertTrue(validate_config(valid_config))
        
    def test_invalid_config(self):
        """Test validation of incorrect config"""
        invalid_config = {
            "role": "invalid",
            "work_start_time": "08:00:00"
        }
        self.assertFalse(validate_config(invalid_config))

if __name__ == '__main__':
    unittest.main()