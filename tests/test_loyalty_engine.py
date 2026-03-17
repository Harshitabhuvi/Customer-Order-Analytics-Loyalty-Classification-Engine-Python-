import unittest
from src.loyalty_engine import classify_loyalty, determine_activity_status

class TestLoyaltyEngine(unittest.TestCase):

    def test_platinum_customer_classification(self):
        self.assertEqual(classify_loyalty(12000), "PLATINUM")

    def test_gold_customer_classification(self):
        self.assertEqual(classify_loyalty(6000), "GOLD")

    def test_silver_customer_classification(self):
        self.assertEqual(classify_loyalty(1500), "SILVER")

    def test_bronze_customer_classification(self):
        self.assertEqual(classify_loyalty(500), "BRONZE")

    def test_active_customer_with_orders(self):
        self.assertEqual(determine_activity_status("ACTIVE", 3), "ACTIVE_CUSTOMER")

    def test_active_customer_without_orders(self):
        self.assertEqual(determine_activity_status("ACTIVE", 0), "INACTIVE_CUSTOMER")

    def test_inactive_customer_status(self):
        self.assertEqual(determine_activity_status("INACTIVE", 5), "INACTIVE_CUSTOMER")