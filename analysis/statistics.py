import numpy as np

def average_mark_student(array):
    average_marks = []
    for arr in array:
        average_marks.append(float(np.average(arr[2:])))

    return average_marks

def average_mark_by_group(array):
    average_marks = {}
    groups = {}
    for arr in array:
        if arr[1] not in groups:
            groups[arr[1]] = arr[2]
        else:
            groups[arr[1]].extend(arr[2])

    for key, value in groups.items():
        average_marks[key] = float(np.average(value))

    return average_marks

def students_above_average(array):
    students = {}
    average_marks = average_mark_by_group(array)
    for arr in array:
        if np.average(arr[2]) > average_marks[arr[1]]:
            students[arr[0]] = float(np.average(arr[2]))
    return students