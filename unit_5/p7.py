'''7. Write a program to handle missing data using
drop na and fill na methods.'''

import pandas as pd

data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Neha'],
    'Age': [20, None, 19, 22],
    'Marks': [85, 90, None, 95]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

print("\nAfter dropna():")
print(df.dropna())

print("\nAfter fillna():")
print(df.fillna(0))