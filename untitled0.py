import pandas as pd

df = pd.DataFrame()
df['a'] = [3,7,8]
df['b'] = [8,1,0]
df['c'] = [4,6,2]

print(df)

df.drop(columns='b',
        axis = 1,
        inplace = True)

print(df)

