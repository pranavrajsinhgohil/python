'''5. Write a program to perform basic data analysis
using Pandas Data Frame.'''

import pandas as pd

data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Neha'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 90, 88, 95]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nFirst 2 Records:")
print(df.head(2))

print("\nData Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Marks:")
print(df['Marks'].mean())