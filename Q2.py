marks = [78, 35, 92, 40, 61]
marks_t = tuple(marks)

print("List of marks:", marks)
print("Type:", type(marks))
print("Tuple of marks:", marks_t)
print("Type:", type(marks_t))

highest = max(marks)
lowest = min(marks)
print("Highest mark:", highest)
print("Lowest mark:", lowest)

passed = 0
if marks[0] >= 40:
    passed = passed + 1
if marks[1] >= 40:
    passed = passed + 1
if marks[2] >= 40:
    passed = passed + 1
if marks[3] >= 40:
    passed = passed + 1
if marks[4] >= 40:
    passed = passed + 1
print("Students who scored 40 or more:", passed)

valid = lowest >= 0 and highest <= 100
print("Are all marks between 0 and 100?", valid)

marks[1] = 45
print("List after changing second mark:", marks)

# list can be changed because it is mutable, but tuple cannot be changed because it is immutable
# if I try marks_t[1] = 45 it gives TypeError, so I did not keep that line
