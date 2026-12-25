# test_granitesync.py
"""
Tests for GraniteSync module.
"""

import unittest
from granitesync import GraniteSync

class TestGraniteSync(unittest.TestCase):
    """Test cases for GraniteSync class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GraniteSync()
        self.assertIsInstance(instance, GraniteSync)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GraniteSync()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
