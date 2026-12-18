# Empirical Finance - Assignment 2, Question 3 (1 point)
#
# For each Apple (AAPL) trade on April 17, 2024, find the midpoint ONE MINUTE AFTER the
# trade, with pd.merge_asof. (In class we used 5 seconds; here it is 1 minute.)
#
# - FIRST paste the TRADES and QUOTES data links from Canvas (see GET THE DATA below).
#   Then two tables are loaded for you, both already sorted by time:
#     trades: one row = one trade             (columns time, price, size)
#     quotes: one row = one change in the best bid or ask (columns time, bid, ask)
# - This question does NOT need Question 2: start from the trades table as loaded.
# - Steps (each is one line, as in class):
#     1. In quotes, rename the column time to time_q, and add mid = (bid + ask) / 2.
#     2. In trades, add ts_post = time + 1 minute   (pd.Timedelta(minutes=1)).
#     3. Drop the trades in the last minute of the day: keep only ts_post before 16:00,
#        i.e. ts_post < pd.Timestamp("2024-04-17 16:00:00").
#     4. merge_asof trades with quotes on ts_post: the quote on the screen at ts_post,
#        i.e. look BACKWARD from ts_post (direction="backward").
# - Store two answers (replace None with your code):
#     n_trades      = the number of trades left after step 3 (one whole number)
#     mid_1min_mean = the average of the matched mid over these trades, in $ (one number)
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q3.py
# (Hint: look back at Part 5 of the Lecture 4 class code. We did MSFT and 5 seconds;
#  you do AAPL and 1 minute.)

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
mid_1min_mean = None
