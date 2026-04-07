import unittest
import json
import os
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):
    def setUp(self):
        self.engine = StatEngine()
        # Path to your generated JSON
        self.json_path = 'data/sample_salaries.json'

    def test_odd_vs_even_central_tendency(self):
        """Prove correct mean/median on odd vs even lists."""
        odd_list = [10, 20, 30]  # Median should be 20
        even_list = [10, 20, 30, 40]  # Median should be (20+30)/2 = 25
        
        self.assertEqual(self.engine.get_median(odd_list), 20)
        self.assertEqual(self.engine.get_median(even_list), 25)
        self.assertEqual(self.engine.get_mean(odd_list), 20)

    def test_empty_and_invalid_data(self):
        """Verify graceful failure/error handling on empty or mixed lists."""
        with self.assertRaises(ValueError):
            self.engine.get_mean([])
        
        with self.assertRaises(TypeError):
            self.engine.get_mean([1, 2, "extreme_salary"])

    def test_standard_deviation_mapping(self):
        """Correct std_dev mapping to a known mathematical outcome."""
        # Known set: [2, 4, 4, 4, 5, 5, 7, 9] 
        # Population Mean = 5, Population Variance = 4.0, Pop Std Dev = 2.0
        known_data = [2, 4, 4, 4, 5, 5, 7, 9]
        res = self.engine.get_standard_deviation(known_data, is_sample=False)
        self.assertAlmostEqual(res, 2.0)

    def test_json_integration(self):
        """Ensure the engine can process the 50-salary mock dataset."""
        if os.path.exists(self.json_path):
            with open(self.json_path, 'r') as f:
                salaries = json.load(f)
            self.assertEqual(len(salaries), 50)
            self.assertTrue(self.engine.get_mean(salaries) > 0)

if __name__ == '__main__':
    unittest.main()
