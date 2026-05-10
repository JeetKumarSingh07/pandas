import pandas as pd
data={
    "name":['ram','shyam','ghanshyam','shyanshyam','aditi','jagdish','raj','simran'],
    "age":[24,23,46,67,43,75,23,65],
    "salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "performance":[85,90,78,9,88,95,80,89],
}
df=pd.DataFrame(data)
print(df)