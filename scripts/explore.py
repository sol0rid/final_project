import pandas as pd

m = pd.read_csv("data/mammoths.csv")

print(m.shape)
print(m.head(10))
print(m["Date"].describe().round(2))