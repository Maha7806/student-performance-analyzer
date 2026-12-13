# student-performance-analyzer
Python project that cleans student data, analyzes academic performance, and presents the results in a six-chart Matplotlib dashboard.
# Student Performance Analyzer

A Python and Pandas project that analyzes student performance across five subjects: Math, Python, Statistics, DBMS, and English. It cleans the student dataset, joins department information, calculates grades, and summarizes the results in a six-chart dashboard.

## What the project covers

- **Python and OOP** — an interactive menu for student lookup, toppers, and department counts, plus `Student` and `TopperStudent` classes.
- **Data cleaning** — duplicate removal, missing-value handling, exam-date conversion, and a join with the department lookup table.
- **NumPy** — subject-wise and student-wise statistics, array reshaping, and a separate demonstration of adding five grace marks with a cap of 100.
- **Pandas and EDA** — top 10 students, group summaries, IQR outlier checks, descriptive statistics, correlation, and covariance.

## Dashboard

![Six-chart student performance dashboard](student_dashboard.png)

The dashboard shows average marks by department, the distribution of student averages, study hours vs. marks, marks by subject, grade distribution, and average marks by exam date.

## Project files

| File | Purpose |
|---|---|
| `Project_8th_of_december.ipynb` | Notebook with the project workflow and outputs |
| `loader.py`, `analysis.py`, `charts.py` | Modules for file handling, analysis, and plotting |
| `student_performance.csv`, `department_info.csv` | Input datasets |
| `cleaned_students.csv` | Cleaned student records with calculated grades and department details |
| `summary.json` | Summary metrics for the analysis |
| `student_dashboard.png` | Exported dashboard |
| `student_performance_report.pdf` | One-page report with five findings |

## Run locally

1. Clone or download this repository.
2. Open a terminal in the project folder and install the dependencies.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Open `Project_8th_of_december.ipynb` in Jupyter or VS Code. Select the Python environment where you installed the dependencies.
4. Run the cells in order. Enter `4` to exit the interactive menu when you're ready to continue.
5. Run the export and dashboard cells to generate the CSV, JSON, and PNG in the project folder.

## Report

The [one-page report](student_performance_report.pdf) covers attendance and marks, the highest-average department, the lowest-average subject, differences by internet access, and students flagged as at risk. The at-risk rule is an average below 40 **or** attendance below 65%.
