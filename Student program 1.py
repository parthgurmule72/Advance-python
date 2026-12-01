import pandas as pd

data = {
    "RollNo": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Neha",
             "Karan", "Pooja", "Vikram", "Anjali", "Rohan"],
    "StudyHours": [2.0, 4.0, 1.0, 5.0, 3.0, 6.0, 2.5, 4.5, 3.5, 1.5],
    "Marks": [60, 82, 48, 95, 72, 91, 67, 88, 79, 55]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nAverage Marks:", df["Marks"].mean())

print("\nTopper:")
print(df.loc[df["Marks"].idxmax()])
