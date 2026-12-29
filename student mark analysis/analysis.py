import numpy as np

students = int(input("Enter number of students: "))

marks = []

for i in range(students):
    mark = float(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)

arr = np.array(marks)

print("\n----- RESULT -----")
print("All Marks:", arr)
print("Average:", np.mean(arr))
print("Highest:", np.max(arr))
print("Lowest:", np.min(arr))
print("Standard Deviation:", np.std(arr))

print("Passed:", arr[arr >= 35])
print("Failed:", arr[arr < 35])