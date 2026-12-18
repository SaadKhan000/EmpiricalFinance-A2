# Test for Question 4. Run in the terminal:   pytest test_Q4.py
# (Do not change this file.)
import numpy as np
from Q4 import vwap


def test_Q4():
    assert vwap is not None, "vwap is still None: write your code in Q4.py"
    assert np.ndim(vwap) == 0, "vwap should be ONE number: did you forget .sum()?"
    assert not np.isclose(vwap, 169.294438, rtol=0, atol=1e-4), \
        "Close! That is the simple average price: VWAP weights each price by its size"
    assert np.isclose(vwap, 169.144234, rtol=0, atol=1e-5), "wrong value for vwap"
