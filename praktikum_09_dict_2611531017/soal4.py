all_students = input().split()
submitted = input().split()

submitted_set=set(submitted)
not_submitted=set(all_students)-(submitted_set)

print("Submitted: ", len(submitted_set), "students")
print("Not submitted", len(not_submitted), "students")

for number in all_students:
    if number not in submitted_set:
        print(number)
