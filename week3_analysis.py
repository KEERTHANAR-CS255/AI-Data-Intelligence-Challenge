import csv
marks = []
with open("cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        marks.append(int(row["Marks"]))
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)
print("Student Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Week 3 Data Analysis Completed Successfully")