import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv', index_col="species")

#selection by column
#print(df["sepal_width"]. to_string())
#print(df["petal_length"]. to_string())
#print(df["petal_width"]. to_string())
#print(df["species"]. to_string())
#print(df[["sepal_length", "sepal_width", "petal_length",]].to_string())

#selection by row/rows

#print(df.loc["virginica", ["sepal_length", "sepal_width"]])
#print(df.iloc[0:100, 0:2].to_string())

#species = input("Enter a species:")
#try:
   # print(df.loc[species])
#except KeyError:
   # print(f"{species} species not found")
    #print(df.iloc[0:1])