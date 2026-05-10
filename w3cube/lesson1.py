import pandas as pd
# x=[23,4,3,43,2,42,23]
# var=pd.Series(x)
# print(var)
# print(type(var))
# print(var[2])

#to change the index 

# var=pd.Series(x,index=['a','sa','da','r','w','u','p'])
# print(var)

#to make dictionary 
dic={
    "name":['python','java','c','c++'],
    "use":['ai','developing','kaam use hai ab ','pata nhi ']
}

var1 =pd.Series(dic)
print(var1)

#when we use mix datatype then we see object datatype 
