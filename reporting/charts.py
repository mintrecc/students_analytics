import matplotlib.pyplot as plt
from analysis.statistics import average_mark_by_group

def build_bar_chart(data):
    groups = list(data.keys())
    average_scores = list(data.values())

    plt.bar(groups, average_scores)
    plt.xlabel('Group')
    plt.ylabel('Marks')
    plt.ylim([0, 100])
    plt.show()

def build_boxplot(array):
    math_marks = []
    physics_marks = []
    python_marks = []

    for students_data in array:
            math_marks.append(students_data[2][0])
            physics_marks.append(students_data[2][1])
            python_marks.append(students_data[2][2])

    data_to_plot = [math_marks, physics_marks, python_marks]
    plt.boxplot(data_to_plot, labels=['Maths', 'Physics', 'Python'])
    plt.ylabel('Marks')
    plt.title('Distribution of grades by subject')
    plt.grid(axis='y')
    plt.show()

