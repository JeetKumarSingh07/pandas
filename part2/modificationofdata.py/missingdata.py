# import pandas as pd
# data={
#     "name":['ram',None,'ghanshyam','shyanshyam','aditi','jagdish','raj','simran'],
#     "age":[24,None,46,67,43,75,23,65],
#     "salary":[50000,None,45000,52000,49000,70000,48000,58000],
#     "performance":[85,None,78,9,88,95,80,89],
# }
# df=pd.DataFrame(data)
# print(df)
# df.dropna(inplace=True)
# print(df)
# print('inplace')
# df.dropna(axis=1,inplace=True)
# print(df)





import pandas as pd

data = {
    "A": [1, 2, None],
    "B": [4, 5, 6],
    "C": [None, 8, 9]
}

df = pd.DataFrame(data)
print("Before:\n", df)

df.dropna(axis=1, inplace=True)
print("\nAfter:\n", df)
