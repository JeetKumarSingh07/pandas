#head()  tail()
import pandas as pd
df = pd.read_json("sample_data.json")
print('Data Frame of first 2 rows')
print(df.head(2))
#must pass integer value
print('Data Frame of last 5 rows')
print(df.tail(5))
#must pass integer value
# --- IGNORE ---
