# # series 
import pandas as pd
# import numpy as np
# my_list = [12, 32, 34, 45, 56]
# arr = pd.array([23, 45, 56, 67, 78])
# d = {'1': 12, '2': 34, '3': 45}
# print(pd.Series(my_list))
# print(pd.Series(arr))
# print(pd.Series(d))


# # pd.series(d)


# # dataframe
# data = {'name': ['abc', 'def', 'ghi'], 'age': [23, 34, 45], 'salary': [23000, 34000, 45000]}
# df=pd.DataFrame(data)
# print(df)



data_list=[['abc', 23,2300],['def', 34,3400],['ghi', 45,4500]]
col=['nameeeeeeeee','ageeeeeeee','salaryyy']
df1=pd.DataFrame(data_list,columns=col)
print(df1)


print(df1['salaryyy'])



# creating new column
df1['bonus']=df1['salaryyy']*2
print(df1)


#selecting and indexing


