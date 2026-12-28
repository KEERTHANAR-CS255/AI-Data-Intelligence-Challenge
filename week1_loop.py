marks = [75, 80, 65, 90, 85]
total = 0
for mark in marks:
    total = total + mark
average = total / len(marks)
print("Student Marks Analysis")
print("Total Marks:", total)
print("Average Mark:", average)
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))