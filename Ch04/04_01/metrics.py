# %%
import pandas as pd
import numpy as np

size = 5
# define the size of the DataFrame and create a sample DataFrame with random values
df = pd.DataFrame({
    'time': pd.date_range('2021', freq='17s', periods=size),
    'name': ['cpu'] * size,
    'value': np.random.rand(size) * 40
})
df

# %%
# allows for schema definition and validation of the DataFrame
import pyarrow as pa

# pyarrow allows us to define a schema for the DataFrame and enforce it when writing to Parquet
schema = pa.schema([
    ('time', pa.timestamp('ms')),
    ('name', pa.string()),
    ('value', pa.float64()),
])

# %%
out_file = 'metrics.parquet'
df.to_parquet(out_file, schema=schema)

# %%
pd.read_parquet(out_file)

# %%
df['time'] = df['time'].astype(str)
df.to_parquet(out_file, schema=schema)