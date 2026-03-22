import numpy as np

data_type =[('name', 'U15'), ('class',int), ('height', float)]

students_details = [
    ('John', 5, 48.5),
    ('Naly', 6, 58.5),
    ('Paul', 5, 54.9),
    ('pit', 5, 40.23),
]

students = np.array(students_details, dtype=data_type)

print("original array")
print(students)

sorted_by_height = np.sort(students, order= 'height')

print("original array")
print(students)

sorted_multi = np.sort(students, order=['class', 'height'])
print("\nSorted by class then height")
print(sorted_multi)

print("\nHeights only:")
print(students['height'])