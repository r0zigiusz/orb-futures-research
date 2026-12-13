import unittest
from eval_dp import dp_pass_prob
from multi_account import sim


class LegacyTests(unittest.TestCase):
    def test_mfe_only_api_cannot_issue_a_pass_probability(self):
        with self.assertRaisesRegex(RuntimeError,'ordered paths'):
            dp_pass_prob([.5],[2.],1,1,1.5)

    def test_independent_account_pool_api_is_retired(self):
        with self.assertRaisesRegex(RuntimeError,'ordered paths'):
            sim([], [450]*5,4500,150,250,150,.535)
