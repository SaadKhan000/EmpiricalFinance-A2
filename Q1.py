# Empirical Finance - Assignment 2, Question 1 (1 point)
#
# Compute ROLL'S MEASURE of the spread for Apple (AAPL), in CENTS,
# from all trades on Wednesday, April 17, 2024. No quotes needed.
#
#   dp     = the change in price from one trade to the next
#   cov    = the covariance of dp with dp one trade earlier
#   Roll's spread = 2 * square root of (-cov), in $  -> multiply by 100 for cents
#
# - FIRST paste the TRADES data link from Canvas (see GET THE DATA below).
#   Then the data is loaded for you. One row = one trade (columns time, price, size),
#   already sorted by time.
# - Store your answer (one number, in cents) in the variable roll_cents
#   (replace None with your code).
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q1.py
# (Hint: look back at Part 6 of the Lecture 5 class code. We did MSFT; you do AAPL.)

import pandas as pd
import numpy as np
import os
import urllib.request

# ---------------------------------------------------------------------
# GET THE DATA: paste the TRADES data link from Canvas between the quotes
# (the link ends in dl=1). The file is downloaded only the first time.
# ---------------------------------------------------------------------
trades_link = ""

# (do not change the lines below)
def load_data(data_link, data_file, name):
    if not os.path.exists(data_file):                   # only the first time
        if not data_link:                               # no link pasted yet
            raise RuntimeError(f"STOP: paste the {name} data link from Canvas "
                               "(under GET THE DATA), save, and run again.")
        urllib.request.urlretrieve(data_link, data_file)
    try:
        return pd.read_parquet(data_file)
    except Exception:
        os.remove(data_file)                            # delete the bad download
        raise RuntimeError(f"STOP: the data did not download. Copy the {name} data link "
                           "from Canvas again (it must end in dl=1), paste it between the "
                           "quotes, save, and run again.")

trades = load_data(trades_link, "A2_AAPL_trades.parquet", "TRADES")

# ---------------------------------------------------------------------
# YOUR CODE BELOW
# ---------------------------------------------------------------------

roll_cents = None
