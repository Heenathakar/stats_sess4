'''<p>Generate 250 flats for a fictional housing society in a notebook named 'society_skew.ipynb', with flat_id, electricity_units (`np.random.lognormal
(5.4, 0.5, 250)`), water_tank_pct (`np.clip(100 - np.random.exponential(12, 250), 0, 100)`) 
and lift_wait_seconds (normal, mean 45, standard deviation 8).
Use `np.random.seed(42)` before generating and save the data as
'society_flats.csv'.</p>'''


import pandas as pd
import numpy as np

# Set seed
np.random.seed(42)

# Generate 250 flats
df = pd.DataFrame({
    'flat_id': range(1, 251),

    'electricity_units': np.random.lognormal(5.4, 0.5, 250),

    'water_tank_pct': np.clip(
        100 - np.random.exponential(12, 250), 0, 100
    ),

    'lift_wait_seconds': np.random.normal(45, 8, 250)
})

# Display data
print(df)

# Save CSV
df.to_csv('society_flats.csv', index=False)