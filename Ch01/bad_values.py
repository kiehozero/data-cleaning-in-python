# %%
import pandas as pd

# %%
df = pd.read_csv('metrics.csv', parse_dates=['time'])
df.sample(10)

# %%
df.groupby('name').describe()

# %%
# Count the occurrences of each unique value in the 'name' column, 
# helpful for identifying outliers
df['name'].value_counts()

# %%
# Pivot the data to visualise each metric over time
pd.pivot(df, index='time', columns='name').plot(subplots=True)

# %%
# Identify bad CPU values based on a threshold, useful when you know the range of expected values
df.query('name == "cpu" & (value < 0 | value > 100)')

# %% 
mem = df[df['name'] == 'mem']['value']
# identifying the outliers in the memory usage based on the z-score
z_score = (mem - mem.mean())/mem.std()
bad_mem = mem[z_score.abs() > 2]
# bad_mem, returning the rows in the original dataframe that correspond to these outliers
df.loc[bad_mem.index]
