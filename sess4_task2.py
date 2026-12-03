'''<p>Create a figure with 3 side-by-side `sns.histplot` charts (kde on) for the three columns, each with a solid vertical line at the mean and a dashed one at the median, and the skewness value in the title. Save it as 'skew_shapes.png'
with `plt.savefig()` before `plt.show()`.</p>'''

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
# Create DataFrame
df = pd.DataFrame({
    'Sales': [10, 20, 30, 40, 100, 150, 200],
    'Price': [100, 105, 110, 115, 120, 125, 130],
    'Quantity': [2, 3, 3, 4, 5, 10, 50]
})

# Create 3 charts
plt.figure(figsize=(15, 5))

for i, col in enumerate(['Sales', 'Price', 'Quantity']):
    plt.subplot(1, 3, i+1)

    sns.histplot(df[col], kde=True)

    plt.axvline(df[col].mean(), color='red')
    plt.axvline(df[col].median(), color='green', linestyle='--')

    plt.title(f"{col} Skew: {df[col].skew():.2f}")

plt.tight_layout()
plt.savefig('skew_shapes.png')
plt.show()