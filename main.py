import pandas as pd
import numpy as np

df = pd.read_csv("data/adult.csv")

print(df.head())
print(df.info())

df=df.replace("?",np.nan)

df["workclass"]=df["workclass"].astype("str")
df["education"]=df["education"].astype("str")
df["marital-status"]=df["marital-status"].astype("str")

print(df.info())

