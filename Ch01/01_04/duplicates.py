# %%
import pandas as pd

# %%
df = pd.read_csv('cart.csv', parse_dates=['date'])
# Reading the CSV file and parsing the 'date' column as datetime
df
# %%
df.duplicated()

# %%
# using a subset of columns to check for duplicates
# This helps to identify rows that have the same 'date' and 'name values, ignoring other columns
df.duplicated(['date', 'name'])