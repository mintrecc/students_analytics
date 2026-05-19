from analysis.containers import a_students_on_group, build_group_dict
from analysis.statistics import average_mark_student, average_mark_by_group, students_above_average
from cli.args import get_args
from parser.student_parser import parse_student
from reader.file_reader import read_file
from reporting.charts import build_bar_chart, build_boxplot
import json



def main():
    args = get_args()
    file_path = args.file
    students_list = []
    for line in read_file(file_path):
        students_data = parse_student(line)
        students_list.append(students_data)

    if args.group:
        filtered_students_list = []
        for student in students_list:
            if student[1] == args.group:
                filtered_students_list.append(student)
        students_list = filtered_students_list

    average_mark = average_mark_student(students_list)
    average_mark_group = average_mark_by_group(students_list)
    above_avg = students_above_average(students_list)
    a_students = a_students_on_group(students_list)
    group_dict = build_group_dict(students_list)

    build_bar_chart(average_mark_group)
    build_boxplot(students_list)

    final_report = {
        "students_average_marks": average_mark,
        "groups_average_marks": average_mark_group,
        "students_above_average": above_avg,
        "excellent_students_by_group": list(a_students),
        "raw_group_data": group_dict
    }

    if args.export:
        with open(args.export, 'w') as f:
            json.dump(final_report, f, indent=4, ensure_ascii=False)


if __name__ == '__main__':
    main()