import pandas as pd

# series one dimensional table like in excel
#data = [100,120,303,200,203,204]
#series = pd.Series(data, index=["a", "b", "c", "d", "e", "f"])
#print(series[series >= 200])



#inter - iloc label - loc
# [series <> number] to filter out


calories = {"Day 1": 1750, "Day 2": 3000, "Day 3":2500}
series = pd.Series(calories)

#series.loc["Day 3"] += 500
print(series[series < 2000])

