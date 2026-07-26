# Import torch first to avoid DLL conflicts on Windows
try:
    import torch
except ImportError:
    pass

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src'
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from faq_matcher import FAQMatcher


class FAQMatcherTests(unittest.TestCase):
    def test_matches_known_business_hours_question(self):
        matcher = FAQMatcher(faqs_path=str(ROOT / 'data' / 'faqs.json'), threshold=0.1)
        result = matcher.find_best_match('What time are you open?')

        self.assertTrue(result['success'])
        self.assertEqual(result['faq_id'], 1)


if __name__ == '__main__':
    unittest.main()
