import  pandas as pd
df = pd.read_csv("day6\CSV-File\task2.py")
print(df[df['price']>5000])
 