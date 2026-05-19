from analysis.containers import a_students_on_group, build_group_dict
from analysis.statistics import average_mark_student, average_mark_by_group, students_above_average
from parser.student_parser import parse_student
from reader.file_reader import read_file
from reporting.charts import build_bar_chart, build_boxplot


def main():
    file_path = 'data/grades.csv'
    students_list = []
    for line in read_file(file_path):
        students_data = parse_student(line)
        students_list.append(students_data)
    print(students_list)
    average_mark_student(students_list)
    data = average_mark_by_group(students_list)
    students_above_average(students_list)
    a_students_on_group(students_list)
    build_group_dict(students_list)
    # build_bar_chart(data)
    build_boxplot(students_list)


if __name__ == '__main__':
    main()