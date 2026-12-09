import unittest

from lab.market import generate_returns
from lab.rules import rule_family
from lab.stats import naive_pvalue, reality_check_pvalue

LOOKBACKS = range(2, 22)


class RealityCheck(unittest.TestCase):
    def test_planted_edge_is_found(self):
        fam = rule_family(generate_returns(1, 1500, memory=0.35), LOOKBACKS)
        self.assertLess(reality_check_pvalue(fam, 300, seed=1), 0.05)

    def test_null_markets_rarely_pass_but_naive_testing_does(self):
        rc_hits = naive_hits = 0
        for s in range(40):
            fam = rule_family(generate_returns(100 + s, 400), LOOKBACKS)
            rc_hits += reality_check_pvalue(fam, 150, seed=s) < 0.05
            naive_hits += naive_pvalue(fam) < 0.05
        self.assertLessEqual(rc_hits, 6)
        self.assertGreater(naive_hits, rc_hits)
