import pandas as pd
df = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv')


#Drop Irrelevant Columns
#df = df.drop(columns=["species", "sepal_width"])

# Handle NULLS drop & fill
#df = df.dropna(subset=["species","sepal_length"]).to_string()
#df = df.fillna({"sepal_width": "null"}).to_string()

#inconcistent values make all values the same so its constant
#df["species"] = df["species"].replace({"setosa": "SETOSA", "virginica": "VIRGINICA" })

#standardize text
#df["species"] = df["species"].str.lower()
#df["species"] = df["species"].str.upper()

#fix & change data types
#df["sepal_length"] = df["sepal_length"].astype(int)


#remove duplicates
#df = df.drop_duplicates()

print(df)