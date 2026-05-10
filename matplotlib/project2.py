# import pandas as pd
# import matplotlib.pyplot as plt

# # Load Excel file
# df = pd.read_excel(
#     r"C:\Users\jeetk\OneDrive\Desktop\Pandas\matplotlib\file_example_XLS_1000.xls",
#     sheet_name="Sheet1"
# )

# # Group by First Name
# df_grouped = df.groupby("First Name")["Age"].mean()

# # Create 4 subplots
# fig, axes = plt.subplots(2, 2, figsize=(18, 10))

# axes = axes.flatten()  # Convert 2x2 to 1D list for easy loop

# titles = [
#     "Age by First Name - Chart 1",
#     "Age by First Name - Chart 2",
#     "Age by First Name - Chart 3",
#     "Age by First Name - Chart 4"
# ]

# # Plot same bar chart 4 times (you can change each subplot later)
# for i in range(4):
#     df_grouped.plot(kind='bar', ax=axes[i])
#     axes[i].set_xticklabels(df_grouped.index, rotation=45, ha='right')
#     axes[i].set_ylabel("Age")
#     axes[i].set_title(titles[i])

# plt.tight_layout()
# plt.show()










# import matplotlib
# matplotlib.use('TkAgg')

# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.read_excel(
#     r"C:\Users\jeetk\OneDrive\Desktop\Pandas\matplotlib\file_example_XLS_1000.xls",
#     sheet_name="Sheet1"
# )

# df_grouped = df.groupby("First Name")["Age"].mean()

# fig, axes = plt.subplots(2, 2, figsize=(18, 12))
# axes = axes.flatten()

# # 1. Bar Chart
# df_grouped.plot(kind='bar', ax=axes[0])
# axes[0].set_title("Bar Chart")
# axes[0].tick_params(axis='x', rotation=45, labelsize=8)

# # 2. Line Chart
# df_grouped.plot(marker='o', ax=axes[1])
# axes[1].set_title("Line Chart")
# axes[1].tick_params(axis='x', rotation=45, labelsize=8)

# # 3. Scatter
# axes[2].scatter(range(len(df_grouped)), df_grouped.values)
# axes[2].set_title("Scatter Chart")
# axes[2].set_xticks(range(len(df_grouped)))
# axes[2].set_xticklabels(df_grouped.index, rotation=45, fontsize=8)

# # 4. Histogram
# axes[3].hist(df["Age"], bins=10)
# axes[3].set_title("Histogram")

# # ⭐ magic lines to stop overlap
# plt.subplots_adjust(
#     left=0.06,
#     right=0.98,
#     top=0.95,
#     bottom=0.15,
#     hspace=0.35,
#     wspace=0.25
# )

# plt.show()






import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# Set the backend for compatibility (especially if running in environments without a display)
try:
    matplotlib.use('TkAgg')
except ImportError:
    print("Warning: TkAgg backend not available. Using default.")


def load_and_preprocess_data(file_path: str, sheet_name: str) -> pd.DataFrame:
    """Loads the Excel file and groups the data by 'First Name' to calculate mean 'Age'."""
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return pd.DataFrame()

    # Group by 'First Name' and calculate the mean 'Age'
    df_grouped = df.groupby("First Name")["Age"].mean().reset_index()
    return df_grouped

def create_bar_chart(data_series: pd.Series, ax: plt.Axes):
    """Creates a bar chart on the given Axes object."""
    data_series.plot(kind='bar', ax=ax, color='skyblue')
    ax.set_title("1. Mean Age by First Name (Bar Chart)")
    ax.set_ylabel("Mean Age")
    ax.tick_params(axis='x', rotation=45, labelsize=8)

def create_line_chart(data_series: pd.Series, ax: plt.Axes):
    """Creates a line chart on the given Axes object."""
    data_series.plot(marker='o', linestyle='-', ax=ax, color='coral')
    ax.set_title("2. Mean Age by First Name (Line Chart)")
    ax.set_ylabel("Mean Age")
    ax.tick_params(axis='x', rotation=45, labelsize=8)

def create_scatter_chart(data_series: pd.Series, ax: plt.Axes):
    """Creates a scatter plot on the given Axes object."""
    x_values = range(len(data_series))
    ax.scatter(x_values, data_series.values, color='green', alpha=0.7)
    ax.set_title("3. Mean Age by First Name (Scatter Plot)")
    ax.set_ylabel("Mean Age")
    
    # Set custom tick labels corresponding to the names
    ax.set_xticks(x_values)
    ax.set_xticklabels(data_series.index, rotation=45, fontsize=8)

def create_histogram(age_data: pd.Series, ax: plt.Axes):
    """Creates a histogram of the Age distribution on the given Axes object."""
    ax.hist(age_data, bins=10, edgecolor='black', color='purple', alpha=0.7)
    ax.set_title("4. Distribution of Individual Ages (Histogram)")
    ax.set_xlabel("Age")
    ax.set_ylabel("Frequency")

def generate_dashboard(df_grouped: pd.DataFrame, df_original: pd.DataFrame):
    """
    Assembles all the individual plots into a 2x2 subplot dashboard.
    """
    if df_grouped.empty:
        print("Cannot generate plots because data loading failed.")
        return

    # Prepare data series for plotting
    grouped_ages = df_grouped.set_index("First Name")["Age"]
    original_ages = df_original["Age"]

    # Setup the figure and axes
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    axes = axes.flatten()

    # Call the plotting functions
    create_bar_chart(grouped_ages, axes[0])
    create_line_chart(grouped_ages, axes[1])
    create_scatter_chart(grouped_ages, axes[2])
    create_histogram(original_ages, axes[3]) # Histogram uses original data

    # Adjust layout to prevent overlap
    plt.subplots_adjust(
        left=0.06,
        right=0.98,
        top=0.95,
        bottom=0.15,
        hspace=0.40, # Increased spacing vertically
        wspace=0.25
    )

    plt.show()


# --- Main Execution Block ---
if __name__ == '__main__':
    FILE_PATH = r"C:\Users\jeetk\OneDrive\Desktop\Pandas\matplotlib\file_example_XLS_1000.xls"
    SHEET_NAME = "Sheet1"

    # 1. Load and preprocess data (We need the original DF for the histogram)
    try:
        df_original = pd.read_excel(FILE_PATH, sheet_name=SHEET_NAME)
        df_grouped = df_original.groupby("First Name")["Age"].mean()
    except Exception as e:
        print(f"Failed to load or process data: {e}")
        exit()
        
    # 2. Generate the visualization dashboard
    generate_dashboard(df_grouped.reset_index(), df_original)