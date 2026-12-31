# %%
import pandas as pd

df = pd.read_csv('ships.csv')
df

# %%
# return all rows with any missing values, this isn't going to return the row without a name
# because that value would be an empty string, not a NaN, so it won't be detected by isnull()
df[df.isnull().any(axis=1)]
# %%
df.iloc[-1]['name']
# %%
# strip whitespace so that empty strings can be detected as missing values
df['name'] = df['name'].str.strip()
df.iloc[-1]['name']

# pandas doesn't consider an empty string as a missing value (NaN), because there are many
# cases where a blank string is meaningful, e.g. if somebody doesn't answer a question, it should not be treated as NaN
# %%
df[df.isnull().any(axis=1)]

# %%
import numpy as np
mask = df['name'].str.strip() == ''
df.loc[mask, 'name'] = np.nan
# %%

df[df.isnull().any(axis=1)]