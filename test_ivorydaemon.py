# test_ivorydaemon.py
"""
Tests for IvoryDaemon module.
"""

import unittest
from ivorydaemon import IvoryDaemon

class TestIvoryDaemon(unittest.TestCase):
    """Test cases for IvoryDaemon class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = IvoryDaemon()
        self.assertIsInstance(instance, IvoryDaemon)
        
    def test_run_method(self):
        """Test the run method."""
        instance = IvoryDaemon()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
