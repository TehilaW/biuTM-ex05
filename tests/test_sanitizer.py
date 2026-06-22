import ast
import os
import sys

# Prevent Python 3.14 import crash for google.protobuf
sys.modules['google._upb._message'] = None
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

# Python 3.14 compatibility patch for docstring-parser / instructor
if not hasattr(ast, "NameConstant"):
    ast.NameConstant = ast.Constant
if not hasattr(ast, "Num"):
    ast.Num = ast.Constant
if not hasattr(ast, "Str"):
    ast.Str = ast.Constant
if not hasattr(ast, "Bytes"):
    ast.Bytes = ast.Constant

import unittest




# Add src folder to PATH to import main
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from main import calculate_execution_cost

class TestSanitizerAndCosts(unittest.TestCase):
    def test_cost_calculation(self):
        # 100,000 prompt tokens, 50,000 completion tokens
        prompt_tokens = 100000
        completion_tokens = 50000
        
        # Expected calculation: (100000 * 0.075 / 1000000) + (50000 * 0.30 / 1000000)
        # = 0.0075 + 0.015 = 0.0225 USD
        expected_cost = 0.0225
        calculated_cost = calculate_execution_cost(prompt_tokens, completion_tokens)
        self.assertAlmostEqual(calculated_cost, expected_cost, places=6)

    def test_cost_calculation_zero(self):
        self.assertEqual(calculate_execution_cost(0, 0), 0.0)

if __name__ == '__main__':
    unittest.main()
