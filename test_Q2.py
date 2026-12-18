# Test for Question 2. Run in the terminal:   pytest test_Q2.py
# (Do not change this file.)
import numpy as np
from Q2 import n_trades, mid_mean


def test_Q2():
    assert n_trades is not None, "n_trades is still None: write your code in Q2.py"
    assert mid_mean is not None, "mid_mean is still None: write your code in Q2.py"
    assert np.ndim(n_trades) == 0, "n_trades should be ONE number: try len(...)"
    assert np.ndim(mid_mean) == 0, "mid_mean should be ONE number: did you forget .mean()?"
    assert n_trades != 581064, \
        "n_trades is the number of ALL trades: did you drop the trades with ask <= bid (step 3)?"
    assert n_trades != 563850, \
        "Close! Did you use allow_exact_matches=False (step 2)?"
    assert n_trades != 563444, \
        "Close! The quote BEFORE the trade: use direction=\"backward\", not \"forward\""
    assert n_trades == 563849, "wrong value for n_trades"
    assert not np.isclose(mid_mean, 169.294408, rtol=0, atol=1e-5), \
        "mid_mean is the average trade PRICE: we want the average of the matched mid"
    assert np.isclose(mid_mean, 169.29297165553, rtol=0, atol=1e-6), "wrong value for mid_mean"
