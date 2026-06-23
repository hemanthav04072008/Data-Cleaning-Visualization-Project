import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Age': [20, 21, None, 22, 23],
    'Marks': [85, 90, 88, None, 95]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

print("\nCleaned Data:")
print(df)

plt.bar(df['Name'], df['Marks'])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
print("\nCleaned Data:")
print(df)

plt.bar(df['Name'], df['Marks'])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()