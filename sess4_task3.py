'''p>Apply `np.log` to electricity_units, add a column electricity_log to the DataFrame, and build 
'skew_fix_report.csv' with the skewness and the mean-minus-median gap for electricity_units and electricity_log. Check in code that the absolute skewness of electricity_log is below 0.5,
then run Restart & Run All and submit the notebook.</p>'''

import numpy as np
import pandas as pd
df = pd.DataFrame({
    'electricity_units': [100, 120, 150, 180, 200, 250, 500, 800, 1200]
})

print(df)
# Apply log transformation
df['electricity_log'] = np.log(df['electricity_units'])

# Create report
report = pd.DataFrame({
    'Skewness': [
        df['electricity_units'].skew(),
        df['electricity_log'].skew()
    ],
    'Mean-Median Gap': [
        df['electricity_units'].mean() - df['electricity_units'].median(),
        df['electricity_log'].mean() - df['electricity_log'].median()
    ]
}, index=['electricity_units', 'electricity_log'])

# Save CSV
report.to_csv('skew_fix_report.csv')

# Check skewness
print(report)

print(abs(df['electricity_log'].skew()) < 0.5)