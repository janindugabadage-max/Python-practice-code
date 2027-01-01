grades = {
    "Alice": 88,
    "Bob": 74,
    "Julian": 95,
    "Noel": 82,
    "Ewan": 91
}

total = 0
for score in grades.values():
    total += score

average = total / len(grades)
print("Class average:", average)

top_name = ""
top_score = 0
for name, score in grades.items():
    if score > top_score:
        top_name = name
        top_score = score

print("Highest scorer:", top_name, "with a score of", top_score)

student_name = input("Enter a student name: ")
print(grades.get(student_name, "Not found"))