

def a_students_on_group(array):
    excellent_groups = set()
    for student_data in array:
        if min(student_data[2]) >= 90:
            excellent_groups.add(student_data[1])

    return excellent_groups

def build_group_dict(array):
    students = {}
    for student_data in array:
        if student_data[1] not in students:
            students[student_data[1]] = [student_data[0]]
        else:
            students[student_data[1]].append(student_data[0])

    return students

