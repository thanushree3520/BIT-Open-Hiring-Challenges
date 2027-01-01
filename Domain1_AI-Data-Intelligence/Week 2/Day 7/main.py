import student_functions

marks = [85, 92, 65, 78, 55]

average = student_functions.calculate_average(marks)
highest = student_functions.find_highest(marks)
lowest = student_functions.find_lowest(marks)

print("Student Marks:", marks)
print("Average:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Result:", student_functions.check_result(85))
