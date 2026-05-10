# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# import numpy as np
# # dots = sns.load_dataset("dots")
# # sns.relplot(
# #     data=dots, kind="line",
# #     x="time", y="firing_rate", col="align",
# #     hue="choice", size="coherence", style="choice",
# #     facet_kws=dict(sharex=False),
# # )
# # plt.show()
# age_data = [21, 23, 22, 24, 26, 27, 28, 30, 32, 25, 24, 23, 21, 29, 31, 27]

# # Create figure and axes
# fig, ax = plt.subplots()

# # Histogram
# ax.hist(age_data, bins=10, color='purple', alpha=0.7)

# # Labels and title
# ax.set_title("4. Age Distribution (Histogram)")
# ax.set_xlabel("Age")
# ax.set_ylabel("Frequency")

# plt.show()




# 1. Import necessary libraries
import seaborn as sns
import matplotlib.pyplot as plt

# 2. Apply the default theme
sns.set_theme()

# 3. Load the example dataset
tips = sns.load_dataset("tips")

# 4. Create the visualization
sns.relplot(
    data=tips,
    x="total_bill", 
    y="tip", 
    col="time",        # Separates data into columns based on Lunch vs Dinner
    hue="smoker",      # Colors points based on Smoker status
    style="smoker",    # Changes point shapes based on Smoker status
    size="size",       # Changes point size based on party size
)

# 5. Show the plot (Crucial step for scripts)
plt.show()