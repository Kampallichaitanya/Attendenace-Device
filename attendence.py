print("=== Student Attendance Tracker ===")

students = ["Ravi", "Sita", "Arjun", "Meena"]
attendance = {}

for s in students:
    status = input(f"Is {s} present? (P/A): ")
    attendance[s] = status.upper()

print("\n--- Attendance Report ---")
present = 0
absent = 0

for name, status in attendance.items():
    print(name, ":", status)
    if status == "P":
        present += 1
    else:
        absent += 1

print("\nTotal Present:", present)
print("Total Absent:", absent)
