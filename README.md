# Student Marks Analyzer 📝

## 📌 Project Description
Student Marks Analyzer is a simple Python-based project that helps analyze a student's academic performance. It accepts marks for multiple subjects and calculates the total marks, average, and percentage. It also assigns grades based on clearly defined conditions and displays the highest and lowest subject marks.

## 🎯 Features
- Accepts student name and number of subjects.
- Takes subject names and marks as input.
- Calculates total marks.
- Calculates average marks.
- Calculates percentage.
- Assigns grades using if-elif-else conditions.
- Displays the highest and lowest marks with subject names.
- Checks for invalid marks (below 0 or above 100).

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Concepts:** Variables, Lists, Loops, Conditional Statements, Built-in Functions.

## ⚙️ How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or IDLE.
4. Run the Python file:

```bash
python student_marks_analyzer.py
```

5. Enter the student name, number of subjects, subject names, and marks.
6. View the final result.

## 📊 Grading System

| Percentage | Grade |
|---|---|
| 90–100% | A+ |
| 80–89.99% | A |
| 70–79.99% | B |
| 60–69.99% | C |
| 50–59.99% | D |
| 40–49.99% | E |
| Below 40% | F |

## 🧮 Calculations

- **Total Marks:** Sum of marks obtained in all subjects.
- **Average:** Total Marks / Number of Subjects.
- **Percentage:** (Obtained Marks / Maximum Marks) × 100.

## 📚 Python Concepts Learned
- Input and Output
- Variables and Data Types
- Lists
- For Loop
- If-elif-else Statements
- Built-in Functions: `sum()`, `max()`, `min()`, `round()`
- List Methods: `append()` and `index()`

## 🚀 Future Improvements
- Add a graphical user interface (GUI).
- Generate detailed student result reports.
- Support multiple students.
- Add data storage functionality.

## 👩‍💻 Author
**Ayushi**

## 📄 License
This project is created for educational and learning purposes.

# Student Performance Data Explorer

## 1. Project Introduction

Student Performance Data Explorer is a Python-based data analysis project. It analyzes student marks and attendance using Pandas and Matplotlib. This project is an extension of the existing Student Marks Analyzer project.

## 2. Project Objectives

- Analyze student academic performance.
- Calculate average marks for each subject.
- Identify the highest and lowest performing subjects.
- Study the relationship between attendance and average marks.
- Find missing values, invalid marks, and duplicate records.
- Understand student performance using data analysis.

## 3. Technologies Used

- Python
- Pandas
- Matplotlib

## 4. Dataset Information

The dataset contains 20 records and 4 columns.

| Column Name | Description |
|---|---|
| student_id | Unique ID of each student |
| subject | Name of the subject |
| marks | Marks obtained by the student |
| attendance_percentage | Student's attendance percentage |

## 5. Project Features

- Load CSV data using Pandas.
- Display the first five records.
- Display dataset shape and column names.
- Display dataset information and statistical summary.
- Check missing values.
- Detect invalid marks.
- Identify duplicate rows.
- Calculate subject-wise average marks.
- Identify the top and lowest performing subjects.
- Calculate student-wise average marks.
- Analyze the relationship between attendance and average marks.
- Calculate correlation between attendance and marks.

## 6. Data Analysis Results

### Dataset Information

- Total Records: 20
- Total Columns: 4
- Missing Marks: 2
- Missing Attendance Values: 2
- Invalid Marks: 0
- Duplicate Rows: 1

### Subject-wise Average Marks

| Subject | Average Marks |
|---|---:|
| English | 45.30 |
| Math | 58.67 |
| Python | 92.58 |
| Science | 79.75 |

### Top Performing Subject

Python (92.58)

### Lowest Performing Subject

English (45.30)

### Attendance vs Average Marks

Correlation: 0.1164

## 7. Observations

1. Python has the highest average marks (92.58).
2. English has the lowest average marks (45.30).
3. The dataset contains 2 missing marks and 2 missing attendance values.
4. One duplicate record is present in the dataset.
5. Attendance and average marks show a very weak positive correlation (0.1164) in this sample dataset.

## 8. How to Run the Project

1. Install Python on your computer.
2. Install the required libraries:

   ```bash
   pip install pandas matplotlib
   ```

3. Keep `analysis.py` and `student_performance.csv` in the same project folder.
4. Open the terminal in the project folder.
5. Run the following command:

   ```bash
   python analysis.py
   ```

## 9. Conclusion

Student Performance Data Explorer helps analyze student marks and attendance using Python. It uses Pandas for data handling and analysis and Matplotlib for data visualization. This project provides a basic understanding of data cleaning, data analysis, statistical summaries, and correlation.
