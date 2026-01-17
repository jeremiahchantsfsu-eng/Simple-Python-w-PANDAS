import pandas as pd
df = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv')





#print(df.mean(numeric_only=True)) how to find mean of numeric data in a dataset
#print(df.sum(numeric_only=True)) find sum
#print(df.min(numeric_only=True)) find min
#print(df.max(numeric_only=True))
#print(df.count())

#aggregate functions for single columns


#print(df["sepal_length"].mean()) # how to find mean of numeric data in a dataset
#print(df["sepal_width"].sum())  #find sum
#print(df["petal_length"].min()) #find min
#print(df["petal_length"].max()) #find max
#print(df["sepal_width"].count())#find all count


#group func


#group = df.groupby("species")
#grouped by species for length
#print(group["sepal_length"].mean())
#print(group["sepal_width"].sum())
#and so on for all other functions

