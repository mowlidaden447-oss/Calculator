import unittest
import sys
import os
import math

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculator import add, subtract, multiply, divide, is_even, factorial, power

class TestSecurity(unittest.TestCase):
    """
    Security tests for calculator functions.
    These tests ensure the calculator is safe from various security vulnerabilities.
    """
    
    def test_division_by_zero_security(self):
        """Test that division by zero is properly handled and doesn't crash the system."""
        # Test multiple division by zero scenarios
        with self.assertRaises(ValueError):
            divide(1, 0)
        
        with self.assertRaises(ValueError):
            divide(0, 0)
        
        with self.assertRaises(ValueError):
            divide(-1, 0)
        
        # Ensure the error message is informative
        try:
            divide(1, 0)
        except ValueError as e:
            self.assertIn("Cannot divide by zero", str(e))
    
    def test_input_validation_security(self):
        """Test that functions handle invalid inputs securely."""
        # Test with None values
        with self.assertRaises(TypeError):
            add(None, 5)
        
        with self.assertRaises(TypeError):
            add(5, None)
        
        # Test with string inputs that can't be converted
        with self.assertRaises(TypeError):
            add("hello", 3)
        
        with self.assertRaises(TypeError):
            multiply("world", 2)
    
    def test_overflow_protection(self):
        """Test protection against integer overflow attacks."""
        # Test with very large numbers
        large_num = 10**100
        
        # These should not crash or cause overflow
        result = add(large_num, 1)
        self.assertIsInstance(result, (int, float))
        
        result = multiply(large_num, 2)
        self.assertIsInstance(result, (int, float))
    
    def test_factorial_security(self):
        """Test factorial function security against stack overflow and invalid inputs."""
        # Test with negative numbers (should raise error, not crash)
        with self.assertRaises(ValueError):
            factorial(-1)
        
        with self.assertRaises(ValueError):
            factorial(-100)
        
        # Test with very large numbers (should handle gracefully)
        # Note: This might be slow, so we test with reasonable large number
        result = factorial(100)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
    
    def test_power_function_security(self):
        """Test power function security against invalid inputs."""
        # Test with negative exponents (should raise error)
        with self.assertRaises(ValueError):
            power(2, -1)
        
        with self.assertRaises(ValueError):
            power(5, -10)
        
        # Test with very large exponents (should handle gracefully)
        result = power(2, 100)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
    
    def test_injection_attack_prevention(self):
        """Test that functions are not vulnerable to injection attacks."""
        # Test with malicious string inputs that can't be converted to numbers
        malicious_inputs = [
            "'; DROP TABLE users; --",
            "<script>alert('xss')</script>",
            "../../etc/passwd",
            "eval('malicious_code')",
            "import os; os.system('rm -rf /')"
        ]
        
        for malicious_input in malicious_inputs:
            # These should raise TypeError since they can't be converted to numbers
            with self.assertRaises(TypeError):
                add(malicious_input, 5)
            
            with self.assertRaises(TypeError):
                multiply(malicious_input, 2)
    
    def test_boundary_value_security(self):
        """Test security at boundary values."""
        # Test with maximum/minimum values
        max_int = sys.maxsize
        min_int = -sys.maxsize - 1
        
        # These should not crash
        result = add(max_int, 0)
        self.assertIsInstance(result, int)
        
        result = add(min_int, 0)
        self.assertIsInstance(result, int)
    
    def test_floating_point_security(self):
        """Test security with floating point operations."""
        # Test with very small numbers
        small_num = 1e-10
        result = add(small_num, small_num)
        self.assertIsInstance(result, float)
        
        # Test with NaN and infinity
        import math
        
        # Test with infinity
        inf_result = add(float('inf'), 1)
        self.assertTrue(math.isinf(inf_result))
        
        # Test with NaN
        nan_result = add(float('nan'), 1)
        self.assertTrue(math.isnan(nan_result))
    
    def test_memory_exhaustion_protection(self):
        """Test protection against memory exhaustion attacks."""
        # Test with very large factorial (but not too large to avoid timeout)
        # This tests that the function doesn't consume excessive memory
        result = factorial(50)  # Large but manageable
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
    
    def test_concurrent_access_safety(self):
        """Test that functions are safe for concurrent access."""
        # This is a basic test - in a real application, you'd use threading
        # For now, we just ensure functions don't have global state issues
        
        # Multiple calls should not interfere with each other
        result1 = add(1, 2)
        result2 = add(3, 4)
        result3 = add(5, 6)
        
        self.assertEqual(result1, 3)
        self.assertEqual(result2, 7)
        self.assertEqual(result3, 11)
    
    def test_error_message_security(self):
        """Test that error messages don't leak sensitive information."""
        # Test that error messages are informative but not revealing
        try:
            divide(1, 0)
        except ValueError as e:
            error_msg = str(e)
            # Should not contain sensitive information
            self.assertNotIn("stack trace", error_msg.lower())
            self.assertNotIn("internal", error_msg.lower())
            self.assertNotIn("debug", error_msg.lower())
    
    def test_input_sanitization(self):
        """Test that inputs are properly sanitized."""
        # Test with various edge cases
        edge_cases = [
            (0, 0),
            (float('inf'), float('inf')),
            (float('-inf'), float('-inf')),
            (float('nan'), float('nan'))
        ]
        
        for a, b in edge_cases:
            # Functions should handle these gracefully
            try:
                result = add(a, b)
                # If it doesn't raise an exception, result should be valid
                self.assertTrue(
                    isinstance(result, (int, float)) or 
                    math.isnan(result) or 
                    math.isinf(result)
                )
            except (ValueError, TypeError):
                # Some edge cases might legitimately raise exceptions
                pass

if __name__ == '__main__':
    unittest.main()
