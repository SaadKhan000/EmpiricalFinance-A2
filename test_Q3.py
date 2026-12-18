# Test for Question 3. Run in the terminal:   pytest test_Q3.py
# (Do not change this file.)
import numpy as np
from Q3 import n_trades, mid_1min_mean


def test_Q3():
    assert n_trades is not None, "n_trades is still None: write your code in Q3.py"
    assert mid_1min_mean is not None, "mid_1min_mean is still None: write your code in Q3.py"
    assert np.ndim(n_trades) == 0, "n_trades should be ONE number: try len(...)"
    assert np.ndim(mid_1min_mean) == 0, \
        "mid_1min_mean should be ONE number: did you forget .mean()?"
    assert n_trades != 581064, \
        "n_trades is the number of ALL trades: did you drop the last minute of the day (step 3)?"
    assert n_trades != 577238, \
        "Close! That is 5 seconds (as in class): here ts_post = time + 1 MINUTE"
    assert n_trades == 570394, "wrong value for n_trades"
    assert not np.isclose(mid_1min_mean, 169.3081006813, rtol=0, atol=1e-6), \
        "Close! The quote on the screen at ts_post: use direction=\"backward\", not \"forward\""
    assert not np.isclose(mid_1min_mean, 169.294438, rtol=0, atol=1e-5), \
        "mid_1min_mean is the average trade PRICE: we want the average of the matched mid"
    assert np.isclose(mid_1min_mean, 169.30808954863, rtol=0, atol=1e-6), \
        "wrong value for mid_1min_mean: did you merge on ts_post (left_on=\"ts_post\")?"
