# # # import pandas as pd
# # # var1=pd.DataFrame({"a":[1,2,3,4,5],"b":[0,9,8,7,6]})
# # # var2=pd.DataFrame({"a":[11,22,33,44,55],"c":[34,5,23,34,2]})


# # # pd.merge(var1,var2,on="a")
# # # # result = pd.merge(df1, df2, on="a")
# # # # print(result)
# # import pandas as pd


# # left = pd.DataFrame(
# #     {
# #         "key": ["K0", "K1", "K2", "K3"],
# #         "A": ["A0", "A1", "A2", "A3"],
# #         "B": ["B0", "B1", "B2", "B3"],
# #     }
# # )


# # right = pd.DataFrame(
# #     {
# #         "key": ["K0", "K1", "K2", "K3"],
# #         "C": ["C0", "C1", "C2", "C3"],
# #         "D": ["D0", "D1", "D2", "D3"],
# #     }
# # )


# # result = pd.merge(left, right, on="key")

# # result



# f=open('myfile.txt','r')
# i=0
# while True:
#     i=i+1
#     line =f.readline()
#     if not line:
#         break
#     m1=line.split(",")[0]
#     m2=line.split(",")[1]
#     m3=line.split(",")[2]
#     print(f"marksin english is {i}in{m1}")
#     print(f"marksin hindiis {i}in{m2}")
#     print(f"marksin mathf is {i}in {m3}")
#     print(line)


a=5
b=10
a,b=b,a
print("vLue of a is ",a,"value of b is ",b)
