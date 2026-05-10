import pandas as pd
# var=pd.DataFrame({"a":[1,2,3,4,5,6],"b":[9,8,7,6,5,4]})
# print(var)
# # varc=var["a"]+var["b"]
# # print(varc)
# var["python"]=var["a"]<=2
# var["python1"]=var["b"]>=4
# print(var)

var=pd.DataFrame({"a":[1,2,3,4,5],"b":[6,7,8,9,0]})
print(var)
var.insert(1,"python",var["a"])
print(var)