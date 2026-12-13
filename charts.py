import matplotlib.pyplot as plt

def plot_average_histogram(ax, student_averages):
    ax.hist(student_averages, bins=15, color="steelblue", edgecolor="white")
    ax.set_title("Distribution of average marks")
    ax.set_xlabel("Average mark")
    ax.set_ylabel("Number of students")

def plot_dashboard(students, subjects, output_path="student_dashboard.png"):
    fig, axes = plt.subplots(2, 3, figsize=(17, 9), constrained_layout=True)
    fig.suptitle("Student Performance Dashboard", fontsize=18)

    # 1. Bar chart: average mark by department
    department_means = (
        students.groupby("Department")["Average"]
        .mean()
        .sort_values(ascending=False)
    )
    axes[0, 0].bar(department_means.index, department_means.values, color="teal")
    axes[0, 0].set_title("Average marks by department")
    axes[0, 0].set_ylabel("Average mark")
    axes[0, 0].tick_params(axis="x", labelrotation=25)

    # 2. Histogram: distribution of student averages
    plot_average_histogram(axes[0, 1], students["Average"])

    # 3. Scatter plot: study hours versus average mark
    axes[0, 2].scatter(
        students["Study_Hours_Per_Week"],
        students["Average"],
        alpha=0.55,
        s=22,
    )
    axes[0, 2].set_title("Study hours vs. average mark")
    axes[0, 2].set_xlabel("Study hours per week")
    axes[0, 2].set_ylabel("Average mark")

    # 4. Box plot: marks across students for each subject
    subject_marks = [students[subject].dropna() for subject in subjects]
    axes[1, 0].boxplot(subject_marks)
    axes[1, 0].set_xticks(range(1, len(subjects) + 1))
    axes[1, 0].set_xticklabels(subjects, rotation=25)
    axes[1, 0].set_title("Marks by subject")
    axes[1, 0].set_ylabel("Mark")

    # 5. Pie chart: share of students in each grade
    grade_counts = students["Grade"].value_counts().sort_index()
    axes[1, 1].pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90,
    )
    axes[1, 1].set_title("Grade distribution")

    # 6. Line chart: average mark by exam date
    daily_means = students.groupby("Exam_Date")["Average"].mean().sort_index()
    axes[1, 2].plot(daily_means.index, daily_means.values, color="darkorange")
    axes[1, 2].set_title("Average marks by exam date")
    axes[1, 2].set_xlabel("Exam date")
    axes[1, 2].set_ylabel("Average mark")
    axes[1, 2].tick_params(axis="x", labelrotation=30)

    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    return fig