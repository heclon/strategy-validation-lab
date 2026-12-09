import unittest

from lab.market import generate_returns
from lab.rules import momentum_rule_returns


class NoLookAhead(unittest.TestCase):
    def test_changing_the_future_never_changes_the_past(self):
        base = generate_returns(3, 300, memory=0.3)
        changed = base[:200] + [x + 50 for x in base[200:]]
        self.assertEqual(momentum_rule_returns(base, 10)[:200], momentum_rule_returns(changed, 10)[:200])
