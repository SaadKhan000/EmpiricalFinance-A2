# Empirical Finance - Assignment 2, Question 2 (1 point)
#
# Match each Apple (AAPL) trade on April 17, 2024 to the quote in force JUST BEFORE it,
# with pd.merge_asof.
#
# - FIRST paste the TRADES and QUOTES data links from Canvas (see GET THE DATA below).
#   Then two tables are loaded for you, both already sorted by time:
#     trades: one row = one trade             (columns time, price, size)
#     quotes: one row = one change in the best bid or ask (columns time, bid, ask)
# - Steps (each is one line, as in class):
#     1. In quotes, rename the column time to time_q, and add mid = (bid + ask) / 2.
#     2. merge_asof trades with quotes: the LAST quote BEFORE each trade
#        (direction="backward"), and a quote with the SAME time as the trade is NOT used
#        (allow_exact_matches=False).
#     3. Drop the trades where the quote is not usable: keep only ask > bid.
# - Store two answers (replace None with your code):
#     n_trades = the number of trades left after step 3 (one whole number)
#     mid_mean = the average of the matched mid over these trades, in $ (one number)
#   (These two numbers check that every trade got the right quote.)
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q2.py
# (Hint: look back at Part 4 of the Lecture 4 class code. We did MSFT; you do AAPL.)

import pandas as pd
import os
import urllib.request

# ---------------------------------------------------------------------
# GET THE DATA: paste the TRADES and QUOTES data links from Canvas between the quotes
# (each link ends in dl=1). Each file is downloaded only the first time.
# ---------------------------------------------------------------------
trades_link = ""
quotes_link = ""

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
quotes = load_data(quotes_link, "A2_AAPL_quotes.parquet", "QUOTES")

# ---------------------------------------------------------------------
# YOUR CODE BELOW
# ---------------------------------------------------------------------

n_trades = None
mid_mean = None
