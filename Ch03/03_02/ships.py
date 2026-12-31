# %%
import pandas as pd

df = pd.read_csv('ships.csv')
df
# %%
import pandera.pandas as pa
import numpy as np

# Define a schema for the ships dataframe to validate its structure and data types
schema = pa.DataFrameSchema({
    'name': pa.Column(pa.String),
    'lat': pa.Column(pa.Float, nullable=True),
    'lng': pa.Column(pa.Float, nullable=True),
})

# validate is from pandera and checks if the dataframe conforms to the defined schema
schema.validate(df)
