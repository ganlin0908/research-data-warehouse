import pandas as pd
import glob

df = pd.read_csv("wb_chatGPT.csv")
print(df)

df = df.drop(df[df.notice.str.len()<=30].index)
print(df)
df.to_csv('deletoutput.csv',encoding="gb18030",index=False)