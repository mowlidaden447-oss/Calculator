import unittest
import sys
import os
import math

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculator import add, subtract, multiply, divide, is_even, factorial, power

class TestSecuritySimple(unittest.TestCase):
    """
    Simplified security tests for calculator functions.
    Focus on practical security concerns.
    """
    
    def test_division_by_zero_protection(self):
        """Test that division by zero is properly handled."""
        # Test that division by zero raises ValueError, not crashes
        with self.assertRaises(ValueError):
            divide(1, 0)
        
        with self.assertRaises(ValueError):
            divide(0, 0)
        
        with self.assertRaises(ValueError):
            divide(-1, 0)
    
    def test_factorial_negative_protection(self):
        """Test that factorial handles negative numbers safely."""
        # Test that negative numbers raise ValueError
        with self.assertRaises(ValueError):
            factorial(-1)
        
        with self.assertRaises(ValueError):
            factorial(-10)
    
    def test_power_negative_exponent_protection(self):
        """Test that power function handles negative exponents safely."""
        # Test that negative exponents raise ValueError
        with self.assertRaises(ValueError):
            power(2, -1)
        
        with self.assertRaises(ValueError):
            power(5, -10)
    
    def test_large_number_handling(self):
        """Test that functions handle large numbers without crashing."""
        # Test with very large numbers
        large_num = 10**50
        
        # These should not crash
        result = add(large_num, 1)
        self.assertIsInstance(result, (int, float))
        
        result = multiply(large_num, 2)
        self.assertIsInstance(result, (int, float))
    
    def test_factorial_large_number(self):
        """Test factorial with reasonably large number."""
        # Test with a large but manageable number
        result = factorial(20)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
    
    def test_power_large_exponent(self):
        """Test power with large exponent."""
        # Test with large exponent
        result = power(2, 50)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
    
    def test_none_input_protection(self):
        """Test that functions handle None inputs safely."""
        # Test that None inputs raise TypeError
        with self.assertRaises(TypeError):
            add(None, 5)
        
        with self.assertRaises(TypeError):
            add(5, None)
        
        with self.assertRaises(TypeError):
            multiply(None, 2)
    
    def test_string_input_protection(self):
        """Test that functions handle string inputs safely."""
        # Test that non-numeric strings raise TypeError
        with self.assertRaises(TypeError):
            add("hello", 5)
        
        with self.assertRaises(TypeError):
            multiply("world", 2)
        
        # Test with complex objects that can't be converted
        with self.assertRaises(TypeError):
            add([1, 2, 3], 5)
        
        with self.assertRaises(TypeError):
            multiply({"key": "value"}, 2)
    
    def test_floating_point_safety(self):
        """Test floating point operations are safe."""
        # Test with very small numbers
        small_num = 1e-10
        result = add(small_num, small_num)
        self.assertIsInstance(result, float)
        
        # Test with infinity
        inf_result = add(float('inf'), 1)
        self.assertTrue(math.isinf(inf_result))
    
    def test_error_messages_are_safe(self):
        """Test that error messages don't leak sensitive information."""
        try:
            divide(1, 0)
        except ValueError as e:
            error_msg = str(e)
            # Should be informative but not reveal internal details
            self.assertIn("Cannot divide by zero", error_msg)
            self.assertNotIn("stack", error_msg.lower())
            self.assertNotIn("trace", error_msg.lower())

if __name__ == '__main__':
    unittest.main()
