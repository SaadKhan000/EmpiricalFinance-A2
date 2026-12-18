# Test for Question 5. Run in the terminal:   pytest test_Q5.py
# (Do not change this file.)
import numpy as np
from Q5 import cost_cents


def test_Q5():
    assert cost_cents is not None, "cost_cents is still None: write your code in Q5.py"
    assert np.ndim(cost_cents) == 0, "cost_cents should be ONE number"
    assert not np.isclose(cost_cents, 0.1485, rtol=1e-3), \
        "Close! Your answer is in dollars: multiply by 100 to get cents"
    assert not np.isclose(cost_cents, -14.85, rtol=1e-3), \
        "Close! Wrong sign: broker's average price MINUS VWAP"
    assert not np.isclose(cost_cents, 12.80, rtol=1e-3), \
        "Close! That is the simple average of the five prices: weight each price by its size"
    assert np.isclose(cost_cents, 14.85, rtol=1e-4), "wrong value for cost_cents"
