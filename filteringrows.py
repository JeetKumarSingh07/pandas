import pandas as pd
data={
    "name":['ram','shyam','ghanshyam','dhyanshyam','aditi'],
    "age":[28,29,32,40,48],
    "salary":[50000,75000,52000,48000,89000],
    "performance":[85,95,72,64,92]
}
df = pd.DataFrame(data)
print(df)
high_salary=df['salary']>40000
print(df[high_salary])
print('employes with salary greater than 40000')
print(df[df['salary']>40000])

# using and condition 

filtered=df[(df['age']>30)&(df['salary']>50000)]
print(f'employeee list are>30 +salary >50000')
print(filtered)



#now we using or condition 
print('or condition ')
filtered_or=df[(df['age']>40) | (df['performance']>95)]
print(filtered_or)
