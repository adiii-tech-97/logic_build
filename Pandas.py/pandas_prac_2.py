
import pandas as pd 


data = {
    'Name': ['Amit', 'Rahul', 'Sneha', 'Priya'],
    'Age': [22, 25, 21, 24],
    'Marks': [85, 90, 78, 95]
}

df = pd.DataFrame(data)
print(df)

print(df['Name'])

print(df[df['Marks']>80])

data = pd.Series([10, 20, 30, 40, 50])
print(data)
print(data[2])
print(data[data > 25])

s = pd.Series(
    [100, 200, 300, 400],
    index=["a","b","c","d"]
    )
print(s)

s = pd.Series([10, 20, 30, 40, 50])
print(s.mean())


s = pd.Series([12, 25, 8, 40, 15, 30, 5, 50])
print(s[(s>15) & (s<40)])



s = pd.Series([10, 20, 10, 30, 20, 40, 50, 30])
print(s.drop_duplicates())


s = pd.Series([45, 12, 78, 23, 56, 9],index=[0,1,2,3,4,5])
print(s.sort_values())
print(s)