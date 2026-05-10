import pandas as pd
data={
    "name":['ram','shyam','sita','rawan','aditi','raj'],
    "age":[28,34,30,22,29,39],
    "salary":[50000,62000,44000,30000,70000,75000],
    "performance":[85,95,72,64,922,89]


}
df = pd.DataFrame(data)
print("sample data frame")
print(df)
print("name(column returned as series)")
print(df['name']) 
# print(df['salary']) #single column
#multiple columns

# name=['name','salary']
# print(df[name])

nameage=df[['name','age']]
print(nameage)