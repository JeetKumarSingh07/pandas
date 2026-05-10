import pandas as pd 
def day2():
    data={'Name':['Jeet','Ankit','Rahul','Sahil'],
          'Age':[21,22,23,24],
          'City':['Patna','Delhi','Bangalore','Mumbai'],
          'salary':[10000,222222222222,333333333,444444444] }
    df=pd.DataFrame(data)
    print(df)
day2()