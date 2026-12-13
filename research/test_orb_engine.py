"""Behavioural regression tests; run: python -m unittest discover -s research -p 'test_*.py'."""
import unittest
import numpy as np
import pandas as pd
try:
    import orb_engine as e
except ImportError:
    e = None


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(e, 'The shared path engine must exist')

    def trace(self, bars, **kw):
        return e.trace_trade(np.asarray(bars,float), or_high=100, or_low=90,
                             side=1, tick=0, point_value=1, rt_cost=0, **kw)

    def test_stop_on_entry_bar_is_executed(self):
        t=self.trace([[600,95,101,89,95],[605,95,120,95,115]],tp=None,order='HL')
        self.assertEqual(t['exit'],'stop')
        self.assertEqual(t['net'],-10)
        self.assertLess(max(t['pnl']),2)

    def test_fixed_target_never_uses_later_price(self):
        t=self.trace([[600,99,106,98,105],[605,105,140,100,130]],tp=0.5,order='HL')
        self.assertEqual(t['net'],5)
        self.assertEqual(max(t['pnl']),5)

    def test_intrabar_order_changes_first_hit(self):
        bars=[[600,100,106,89,100]]
        a=self.trace(bars,tp=.5,order='HL')
        b=self.trace(bars,tp=.5,order='LH')
        self.assertEqual(a['net'],5)
        self.assertEqual(b['net'],-10)

    def test_gap_stop_fills_at_open(self):
        t=self.trace([[600,99,102,98,101],[605,85,86,80,82]],tp=None,order='HL')
        self.assertEqual(t['net'],-15)

    def test_no_entry_after_deadline(self):
        self.assertIsNone(self.trace([[875,95,105,94,100]],last_entry=870))

    def test_entry_deadline_is_exclusive(self):
        self.assertIsNone(self.trace([[870,101,105,99,103]],last_entry=870))

    def test_us_session_does_not_follow_polish_dst(self):
        dates=['2025-03-07 09:30','2025-03-10 09:30','2025-03-31 09:30',
               '2025-10-27 09:30','2025-11-03 09:30']
        ny=pd.DatetimeIndex(dates).tz_localize('America/New_York')
        self.assertEqual(ny.tz_convert('Europe/Warsaw').strftime('%H:%M').tolist(),
                         ['15:30','14:30','15:30','14:30','15:30'])

    def test_flat_excludes_bar_starting_at_flat(self):
        t=self.trace([[600,99,102,98,101],[895,101,104,101,103],[900,103,150,100,140]],flat=900)
        self.assertEqual(t['net'],3)
        self.assertEqual(t['times'][-1],900)

    def test_short_long_trailing_symmetry(self):
        bars=np.array([[600,99,112,98,111],[605,111,116,99,100]],float)
        a=self.trace(bars,trail=1,order='HL')
        b=bars.copy(); b[:,1]=190-bars[:,1]; b[:,2]=190-bars[:,3]; b[:,3]=190-bars[:,2]; b[:,4]=190-bars[:,4]
        t=e.trace_trade(b,100,90,side=-1,tick=0,point_value=1,rt_cost=0,trail=1,order='LH')
        self.assertAlmostEqual(a['net'],t['net'])

    def test_costs_and_integer_sizing(self):
        self.assertEqual(e.contracts(99,100,50),0)
        self.assertEqual(e.contracts(250,101,50),2)
        t=e.trace_trade(np.array([[600,99,106,98,105]],float),100,90,side=1,tick=0,point_value=2,rt_cost=3,tp=.5)
        self.assertEqual(t['net'],7)
        self.assertEqual(t['risk'],23)

    def test_eod_floor_still_enforced_intraday(self):
        result=e.account_path([0,-110,20],quantity=1,balance=0,hwm=0,drawdown=100,target=200,intraday=False,lock=10)
        self.assertEqual(result['status'],'failed')

    def test_pass_cannot_follow_prior_failure(self):
        result=e.account_path([0,-110,300],quantity=1,balance=0,hwm=0,drawdown=100,target=200,intraday=True,lock=10)
        self.assertEqual(result['status'],'failed')

    def test_locked_floor_is_positive_buffer(self):
        result=e.account_path([0,-125],quantity=1,balance=130,hwm=210,drawdown=100,target=999,intraday=False,lock=10)
        self.assertEqual(result['status'],'failed')

    def test_first_day_half_R_cannot_pass_two_D(self):
        result=e.account_path([0,50],quantity=1,balance=0,hwm=0,drawdown=100,target=200,intraday=False,lock=10)
        self.assertEqual(result['status'],'alive')

    def test_block_sampling_keeps_contiguous_days(self):
        idx=e.block_indices(100,15,4,5,42)
        self.assertEqual(idx.shape,(4,15))
        self.assertTrue(np.all(np.diff(idx[:,:5],axis=1)==1))

    def test_five_identical_accounts_are_exact_copies(self):
        x=np.array([-100,200,0,500])
        np.testing.assert_array_equal(e.copy_portfolio(x,5),[-500,1000,0,2500])


if __name__=='__main__': unittest.main()
