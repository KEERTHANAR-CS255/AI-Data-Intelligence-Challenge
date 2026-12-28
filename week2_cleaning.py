import csv
data = [75, 80, 75, "", 90, 65, 80, 85]
clean_data = []
for mark in data:
    if mark != "" and mark not in clean_data:
        clean_data.append(mark)
with open("cleaned_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Marks"])
    for mark in clean_data:
        writer.writerow([mark])
print("Original Data:", data)
print("Cleaned Data:", clean_data)
print("CSV file created successfully")