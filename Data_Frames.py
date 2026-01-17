import pandas as pd
#loc lac iloc  int
data ={
    "Name": ["Lightning", "Mator", "doc"],
    "Age": [30,22,34]
  }
df = pd.DataFrame(data, index=["ep1", "ep2", "ep3"])

#add column
df["job"]=["cook","trainee","cashier"]
#add row
new_rows = pd.DataFrame([{"Name": "Sandy", "Age": 30, "job": "engineer"},
                        {"Name": "Pat", "Age": 55, "job": "scientist"}],
                       index=["ep4 ", "ep5"])
df=pd.concat([df,new_rows])
print(df)

