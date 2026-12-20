import pandas as pd

data = pd.read_csv("tt1.1.csv",encoding='ANSI')

df = data.values.tolist()

for row in range(len(df)):
    if len(df[row][0].split())<=25:
        df[row]=""

while '' in df:
    df.remove('')



mid = pd.DataFrame(df)
mid.to_csv('tt1.2.csv', header=False, index=False ,encoding='ANSI')