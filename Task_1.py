
student_list = {"koti":"65", "alice":"85", "sivani":"70"}
student_name = input("Enter the student's name: ")
try:
    print(f"{student_name.capitalize()}'s marks: {student_list[student_name.lower()]}")
except:
    print("Student not found.")