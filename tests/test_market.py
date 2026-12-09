import unittest

from lab.market import generate_returns


class Generator(unittest.TestCase):
    def test_same_seed_same_market(self):
        self.assertEqual(generate_returns(7, 500), generate_returns(7, 500))
        self.assertNotEqual(generate_returns(7, 500), generate_returns(8, 500))
