'''6. Write a program to create a Data Frame from
CSV or Excel files.'''

import pandas as pd

df = pd.read_csv("students.csv")

print("CSV File Data:")
print(df)

df2 = pd.read_excel("students.xlsx")

print("\nExcel File Data:")
print(df2)