# Student grade management

student_grades = {}

while True:
    print("\nWelcome to the Student Grade Management System:")
    print("1. Add a new student and grade")
    print("2. Update an existing student’s grade")
    print("3. Print all student grades.")
    print("4. Exit")

    choice = input("Please enter your choice (1-4): ")

    if choice == '1':
        name = input("Enter the student's name: ")
        grade = input("Enter the student's grade: ")
        if name in student_grades:
            print(f"Student {name} already exists. Use option 2 to update the grade.")
        else:
            student_grades[name] = grade
            print(f"Added {name} with grade {grade}.")
    elif choice == '2':
        name = input("Enter the student's name to update: ")
        if name in student_grades:
            grade = input("Enter the new grade: ")
            student_grades[name] = grade
            print(f"Updated {name}'s grade to {grade}.")
        else:
            print(f"Student {name} not found. Use option 1 to add the student.")
    elif choice == '3':
        if student_grades:
            print("\nStudent Grades:")
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")
        else:
            print("No student records available.")
    elif choice == '4':
        print("Exiting the Student Grade Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")