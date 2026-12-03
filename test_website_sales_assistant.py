import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import website_sales_assistant as m
class SalesTests(unittest.TestCase):
    def setUp(self):
        self.criteria = {"services": ["website"], "min_budget": 2000, "max_weeks": 12}

    def test_a_complete_fit_is_qualified(self):
        result = m.qualify("service: website\nbudget: 5000\ntimeline: 6", self.criteria)
        self.assertEqual(result["status"], "qualified")
        self.assertEqual(result["brief"]["budget"], 5000)

    def test_missing_fields_ask_a_question(self):
        result = m.qualify("service: website", self.criteria)
        self.assertEqual(result["status"], "needs_info")
        self.assertEqual(result["missing"], ["budget", "timeline"])

    def test_budget_and_timeline_rules(self):
        self.assertEqual(m.qualify("service: website\nbudget: 100\ntimeline: 6", self.criteria)["reason"], "budget")
        self.assertEqual(m.qualify("service: website\nbudget: 5000\ntimeline: 30", self.criteria)["status"], "nurture")
        self.assertEqual(m.qualify("service: logo\nbudget: 5000\ntimeline: 6", self.criteria)["reason"], "service")
