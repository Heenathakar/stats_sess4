
'''<p>Build a table named 'skew_table' with the mean, median, skewness from pandas `.skew()`, 
skewness from `scipy.stats.skew(x, bias=False)` and a shape label for each numeric column:
 'Right skewed' above 0.5, 'Left skewed' below -0.5, otherwise 'Symmetrical'. Use `np.isclose` with `atol=0.001` to confirm the two skew values agree. Hint: pandas uses the bias-corrected formula, which is why `bias=False` is needed.</p>'''

import pandas as pd
import numpy as np
from scipy.stats import skew

# Create DataFrame
df = pd.DataFrame({
    'Sales': [10, 20, 30, 40, 100, 150, 200],
    'Price': [100, 105, 110, 115, 120, 125, 130],
    'Quantity': [2, 3, 3, 4, 5, 10, 50],
    'Profit': [-50, -20, -10, 0, 10, 20, 100]
})

# Create skew_table
skew_table = pd.DataFrame()

skew_table['Mean'] = df.mean()
skew_table['Median'] = df.median()
skew_table['Pandas Skew'] = df.skew()
skew_table['SciPy Skew'] = df.apply(lambda x: skew(x, bias=False))

# Shape classification
skew_table['Shape'] = 'Symmetrical'
skew_table.loc[skew_table['Pandas Skew'] > 0.5, 'Shape'] = 'Right skewed'
skew_table.loc[skew_table['Pandas Skew'] < -0.5, 'Shape'] = 'Left skewed'

# Check agreement
skew_table['Agreement'] = np.isclose(
    skew_table['Pandas Skew'],
    skew_table['SciPy Skew'],
    atol=0.001
)

# Final output
print(skew_table)