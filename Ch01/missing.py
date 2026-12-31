# %%
import pandas as pd

# %%
df = pd.read_csv('cart.csv', parse_dates=['date'])
df

# Pandas treats the None datatype in Python as a null value, here displayed as
# NaN everywhere except the column that has been set as a datetime column

#%%
# dtypes gives a overview of the data types for each column
df.dtypes

# the below steps are all various methods of locating both missing and null values in the dataframe

# %%
# astype converts the data type of a column to the specified type
df['amount'].astype('Int32')

# %%
df.isnull()

# %%
# this final step identifies any row that is missing at least one data point
df.isnull().any(axis=1)
