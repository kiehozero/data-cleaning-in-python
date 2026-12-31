# %%
import pandas as pd

df = pd.read_csv('ships.csv')
df

# Pandas has full documentation on working with missing data here:
# https://pandas.pydata.org/docs/user_guide/missing_data.htmldf = pd.read_csv('ships.csv')

# %%
import pandera.pandas as pa
import numpy as np

schema = pa.DataFrameSchema({
    # using a pandera schema means you can validate the structure
    # and constraints of your DataFrame
    'name': pa.Column(pa.String),
    'lat': pa.Column(
        pa.Float,
        nullable=True,
        checks=pa.Check(
            lambda v: v >= -90 and v <= 90,
            element_wise=True,
        ),
    ),
    'lng': pa.Column(
        pa.Float,
        nullable=True,
        checks=pa.Check(
            lambda v: v >= -180 and v <= 180,
            element_wise=True,
        ),
    ),
})

schema.validate(df)
