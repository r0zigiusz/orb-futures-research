import unittest
import numpy as np
try:
 from first_cycle import simulate_cycle
except ImportError:
 simulate_cycle=None
from test_prop_engine import bank
class FirstCycleTests(unittest.TestCase):
 def run_model(self,ep,fp,dates,**kw):
  self.assertIsNotNone(simulate_cycle)
  cfg=dict(drawdown=100.,target=200.,fee=10.,activation=5.,eval_fraction=1.,reserve=0.,risk=100.,beta=1.,cap_eval=10,cap_funded=10,win_min=1.,payout_cap=5000.,payout_min=1.,wire_fee=0.,split=.9,daily_gain_cap=100.,dll=1e99,start_funded=False)
  cfg.update(kw);return simulate_cycle(bank(ep),bank(fp),np.array([dates]),**cfg)
 def test_single_large_day_does_not_pass_consistency(self):
  r=self.run_model([[0,300]],[[0,300]],[0]);self.assertEqual(r[0,0],0)
 def test_two_days_pass_and_activation(self):
  r=self.run_model([[0,300]],[[0,300]],[0,0]);self.assertEqual(r[0,0],1);self.assertEqual(r[0,2],15);self.assertEqual(r[0,1],0)
 def test_payout_without_old_buffer(self):
  r=self.run_model([[0,200]],[[0,200]],[0]*5,start_funded=True,wire_fee=30)
  self.assertEqual(r[0,1],420);self.assertEqual(r[0,6],5)
 def test_stop_after_first_payout(self):
  r=self.run_model([[0,200]],[[0,200]],[0]*20,start_funded=True)
  self.assertEqual(r[0,1],450);self.assertEqual(r[0,6],5)
 def test_timeout_after_five_sessions(self):
  r=self.run_model([[0]],[[0,1000]],[0]*10);self.assertEqual(r[0,0],0);self.assertEqual(r[0,2],10);self.assertEqual(r[0,7],1)
 def test_daily_limit_soft_stop_not_account_failure(self):
  r=self.run_model([[0,-200]],[[0]],[0],drawdown=1000,dll=100)
  self.assertEqual(r[0,4],0);self.assertEqual(r[0,5],-100)
 def test_no_forced_micro(self):
  r=self.run_model([[0,1000]],[[0,1000]],[0]*5,start_funded=True,risk=50)
  self.assertEqual(r[0,1],0);self.assertEqual(r[0,8],0)
if __name__=='__main__':unittest.main()
