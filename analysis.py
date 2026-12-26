import pandas as pd
df = pd.read_csv(r"C:\Users\Bhanvi\Desktop\Ayushi projects\student-marks-analyzer\student_performance.csv")
print(df)
print("First 5 rows:")
print(df.head())

print("Dataset shape:")
print(df.shape)

print("Column names:")
print(df.columns)

print("Dataset information:")
df.info()

print("Statistical summary:")
print(df.describe())
print("Missing values in each column:")
print(df.isnull().sum())
print("Invalid marks:")

invalid_marks = df[
    (df["marks"] < 0) | (df["marks"] > 100)
]

print(invalid_marks)
print("Duplicate rows:")
print(df[df.duplicated()])
print("Average marks by subject:")

subject_average = df.groupby("subject")["marks"].mean()

print(subject_average)
print("Top performing subject:")
print(subject_average.idxmax())

print("Lowest performing subject:")
print(subject_average.idxmin())
attendance_summary = df.groupby("student_id").agg(
    attendance=("attendance_percentage", "mean"),
    average_marks=("marks", "mean")
)

print("Attendance vs Average Marks:")
print(attendance_summary)
correlation = attendance_summary["attendance"].corr(
    attendance_summary["average_marks"]
)

print("Correlation between attendance and marks:")
print(correlation)
import matplotlib.pyplot as plt

# Graph 1: Average Marks by Subject
plt.figure(figsize=(8, 5))

subject_average.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)


# Graph 2: Attendance vs Average Marks
plt.figure(figsize=(8, 5))

plt.scatter(
    attendance_summary["attendance"],
    attendance_summary["average_marks"]
)

plt.title("Attendance vs Average Marks")
plt.xlabel("Attendance Percentage")
plt.ylabel("Average Marks")
plt.grid(True)

# Show both graphs
plt.show()