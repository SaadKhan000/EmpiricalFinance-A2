# Empirical Finance - Assignment 2, Question 5 (1 point)
#
# A fund asked its broker to BUY 10,000 Apple (AAPL) shares on April 17, 2024.
# The broker filled the order in five trades (the table fills below).
# How much more per share did the fund pay than the day's VWAP, in CENTS?
#
#   broker's average price = sum of (price * size) / sum of size   (over the five fills)
#   cost against VWAP      = (broker's average price - VWAP) * 100, in cents per share
#
# - No data to download: the fills and the day's VWAP are given below.
# - The broker's average price is weighted by size: a fill of 3,000 shares counts
#   three times as much as a fill of 1,000 shares.
# - Store your answer (one number, in cents per share) in the variable cost_cents
#   (replace None with your code). A positive number = the fund paid MORE than VWAP.
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q5.py
# (Hint: look back at the Lecture 5 slide "Using VWAP to judge a broker", and at
#  Part 5 of the Lecture 5 class code for the size-weighted average.)

import pandas as pd

# the broker's five fills (do not change)
fills = pd.DataFrame({
    "price": [169.20, 169.25, 169.31, 169.18, 169.40],   # $ per share
    "size":  [2000,   1500,   3000,   1000,   2500],     # shares
})

# the day's VWAP, in $ (do not change)
vwap_day = 169.14

# ---------------------------------------------------------------------
# YOUR CODE BELOW
# ---------------------------------------------------------------------

cost_cents = None
