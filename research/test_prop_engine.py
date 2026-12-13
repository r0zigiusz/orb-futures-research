import unittest
import numpy as np
try:
    import prop_engine as p
except ImportError:
    p=None


def bank(paths,risk=100):
    n=max(map(len,paths)); a=np.zeros((len(paths),n)); j=np.zeros_like(a,dtype=np.bool_)
    for i,x in enumerate(paths): a[i,:len(x)]=x
    return dict(pnl=a,jumps=j,lengths=np.array(list(map(len,paths))),risk=np.full(len(paths),float(risk)))


class AccountTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(p,'The account engine must exist')

    def run_case(self,paths,indices,**kw):
        cfg=dict(drawdown=100.,target=200.,lock=10.,fee=10.,activation=5.,eval_days=5,
                 eval_fraction=1.,reserve=0.,funded_risk=100.,funded_cushion_fraction=1.,
                 cap=100,split=.9,payout_buffer=110.,payout_min=10.,payout_cap=100.,
                 payout_days=2,winning_day=1.,consistency=1.,fee_budget=1000.,
                 intraday=False,start_funded=False)
        cfg.update(kw)
        b=bank(paths)
        return p.simulate(b,b,np.array([indices],dtype=np.int64),cfg)

    def test_fixed_half_R_never_passes_first_day(self):
        r=self.run_case([[0,50]],[0])
        self.assertEqual(r['passes'][0],0)

    def test_funded_starts_day_after_passing(self):
        r=self.run_case([[0,250]],[0])
        self.assertEqual(r['passes'][0],1)
        self.assertEqual(r['gross'][0],0)
        self.assertEqual(r['fees'][0],15)
        self.assertEqual(r['balances'][0],0)

    def test_eval_timeout_no_extra_day(self):
        r=self.run_case([[0,20]],[0]*5)
        self.assertEqual(r['passes'][0],0)
        self.assertEqual(r['timeouts'][0],1)
        self.assertEqual(r['fees'][0],10)  # next attempt charged only when it starts

    def test_fee_budget_stops_new_attempts(self):
        r=self.run_case([[0,-120]],[0]*20,fee_budget=20)
        self.assertEqual(r['fees'][0],20)
        self.assertEqual(r['attempts'][0],2)

    def test_intraday_breach_blocks_later_payout(self):
        r=self.run_case([[0,-110,300]],[0],start_funded=True)
        self.assertEqual(r['deaths'][0],1)
        self.assertEqual(r['gross'][0],0)

    def test_payout_subtracts_gross_from_balance(self):
        r=self.run_case([[0,100]],[0,0],start_funded=True)
        self.assertEqual(r['gross'][0],81.) # withdraw 90; receive 90% split
        self.assertEqual(r['balances'][0],110.)

    def test_no_signal_does_not_qualify_payout_day(self):
        r=self.run_case([[0]],[0]*10,start_funded=True)
        self.assertEqual(r['gross'][0],0)

    def test_too_small_cushion_skips_instead_of_forcing_micro(self):
        r=self.run_case([[0,100]],[0]*25,start_funded=True,funded_risk=50)
        self.assertEqual(r['funded_trades'][0],0)
        self.assertEqual(r['skipped_sizing'][0],25)
        self.assertEqual(r['funded_idle20'][0],1)

    def test_intraday_trailing_detects_giveback(self):
        r=self.run_case([[0,80,-30]],[0],intraday=True,start_funded=True)
        self.assertEqual(r['deaths'][0],1)

if __name__=='__main__': unittest.main()
