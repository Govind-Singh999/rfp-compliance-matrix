import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(len(run({'text':'1. Vendor must deliver.\nMay attend.'})),1)
    def test_case_2(self):
        self.assertTrue(run({'text':'Vendor shall not disclose.'})[0]['negation'])
