import pandas as pd
# l=[3,4,6,34,56,45,5],
# var=pd.DataFrame(l)
# print(var)
# #type
# print(type(var))



# d={"a":[1,2,3,4,5],"b":[1,2,3,4,5]}
# var1=pd.DataFrame(d)
# print(type(var1))
# print(var1)


#if we want to print particular column 
# var1=pd.DataFrame(d,columns=["b"])
# print(type(var1))
# print(var1)


#to create special index 

# var1=pd.DataFrame(d,columns=["a"],index=["a","b","c","d","e"])
# print(var1)


#to print specific element 

# var2=pd.DataFrame(d)
# print(var2)
# print("this is specific element ")
# print(var2["a"][3])



# same things with list 
# list=[[2,3,4,34,23,4],[45,34,64,25,67,34]]
# list2=pd.DataFrame(list)
# print(list2)
# print(list[0][1])



#creating dataframe with 2 series 
sr1={"s":pd.Series([1,2,3,4,5,6]),"r":pd.Series([11,22,33,44,55,66])}
sr2=pd.DataFrame(sr1)
print(sr2)

