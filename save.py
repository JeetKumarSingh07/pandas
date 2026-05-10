import pandas as pd
data={
    "Name":["Jeet","Karan","Sahil"],
    "Age":[21,22,23],   
    "City":["Mumbai","Pune","Delhi"]
}

df =pd.DataFrame(data)
print(df)

# df.to_csv("mydata.csv",index=False)

# df.to_excel("output.xlsx",index=False)

df.to_json("data.json",index=False)