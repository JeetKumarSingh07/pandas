import pandas as pd
import matplotlib.pyplot as plt

# ✅ Load Excel file
df = pd.read_excel(
    r"C:\Users\jeetk\OneDrive\Desktop\Pandas\SampleSuperstore.xlsx",
    sheet_name='Orders'
)

# ✅ Drop missing values
df = df.dropna(subset=[
    'Order Date', 'Ship Date', 'Sales', 'Profit', 'Quantity', 'Discount',
    'Category', 'Sub-Category', 'Region', 'Segment', 'State', 'City',
    'Country', 'Postal Code', 'Customer Name', 'Customer ID',
    'Product Name', 'Product ID', 'Order ID'
])

# ✅ Count values for different columns
state_count = df['State'].value_counts().head(10)
region_count = df['Region'].value_counts()
category_count = df['Category'].value_counts()
segment_count = df['Segment'].value_counts()

# ✅ Create 2x2 subplot grid
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# --- Plot 1: Orders by State ---
axes[0, 0].bar(state_count.index, state_count.values, color='skyblue', edgecolor='black')
axes[0, 0].set_title('Top 10 States by Number of Orders')
axes[0, 0].set_xlabel('State')
axes[0, 0].set_ylabel('Number of Orders')
axes[0, 0].tick_params(axis='x', rotation=45)

# --- Plot 2: Orders by Region ---
axes[0, 1].bar(region_count.index, region_count.values, color='lightgreen', edgecolor='black')
axes[0, 1].set_title('Number of Orders by Region')
axes[0, 1].set_xlabel('Region')
axes[0, 1].set_ylabel('Number of Orders')

# --- Plot 3: Orders by Category ---
axes[1, 0].bar(category_count.index, category_count.values, color='salmon', edgecolor='black')
axes[1, 0].set_title('Number of Orders by Category')
axes[1, 0].set_xlabel('Category')
axes[1, 0].set_ylabel('Number of Orders')

# --- Plot 4: Orders by Segment ---
axes[1, 1].bar(segment_count.index, segment_count.values, color='plum', edgecolor='black')
axes[1, 1].set_title('Number of Orders by Segment')
axes[1, 1].set_xlabel('Segment')
axes[1, 1].set_ylabel('Number of Orders')

# ✅ Adjust layout
plt.tight_layout()
plt.show()
