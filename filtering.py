import pandas as pd
df=pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv')
#filtering
#long_species = df[df["petal_length"] >= 5]

#wide_species = df[df["petal_width"] >= 2]

# or example df[(df["type 1] == "water") or (df["type 2"] == "water")]
# same format for and statement
print(df)
