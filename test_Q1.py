# Test for Question 1. Run in the terminal:   pytest test_Q1.py
# (Do not change this file.)
import numpy as np
from Q1 import roll_cents


def test_Q1():
    assert roll_cents is not None, "roll_cents is still None: write your code in Q1.py"
    assert np.ndim(roll_cents) == 0, "roll_cents should be ONE number"
    assert not np.isnan(roll_cents), \
        "roll_cents is nan: the square root of a positive number? Use -cov (cov is negative)"
    assert not np.isclose(roll_cents, 0.0154467, rtol=1e-3), \
        "Close! Your answer is in dollars: multiply by 100 to get cents"
    assert not np.isclose(roll_cents, 0.772335, rtol=1e-3), \
        "Close! Roll's spread is 2 * square root of (-cov): did you forget the 2?"
    assert not np.isclose(roll_cents, 0.0119300, rtol=1e-3), \
        "Close! Did you forget the square root (np.sqrt)?"
    assert np.isclose(roll_cents, 1.544671, rtol=1e-4), "wrong value for roll_cents"
