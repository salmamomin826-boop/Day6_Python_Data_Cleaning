import pandas as pd

data = {
    "Name": ["Salma", "Ayesha", "Rahul", "Salma", "Ali"],
    "Age": [20, 21, 22, 20, None],
    "Marks": [85, 90, 75, 85, 80]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

df = df.drop_duplicates()

df["Age"] = df["Age"].fillna(df["Age"].mean())

print("\nCleaned Data:")
print(df)

print("\nData Report")
print("Total Records:", len(df))
print("Average Marks:", df["Marks"].mean())
print("Missing Values:", df.isnull().sum().sum())

df.to_csv("cleaned_data.csv", index=False)

print("\nReport Generated Successfully!")
