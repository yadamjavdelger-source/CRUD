class Student:
    def __init__(self, student_id, first_name, last_name, email):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email


available_ids = [1,2,3,4,5]


def create_student(student_id):
    first = input("First name: ")
    last = input("Last name: ")
    email = input("Email: ")
    return Student(student_id, first, last, email)


while True:

    menu = int(input(
        "\n1. Show students\n"
        "2. Add student\n"
        "3. Update student\n"
        "4. Delete student\n"
        "5. Exit\n"
        "Choose: "
    ))

    if menu == 1:
        with open("crud_app.txt","r") as f:
            print(f.read())

    elif menu == 2:

        print("Available IDs:", available_ids)
        student_id = int(input("Choose ID: "))

        if student_id not in available_ids:
            print("Invalid ID")
            continue

        student = create_student(student_id)

        with open("crud_app.txt","a") as f:
            f.write(f"{student.student_id}, {student.first_name}, {student.last_name}, {student.email}\n")

        available_ids.remove(student_id)

    elif menu == 3:

        update_id = input("Enter student ID to update: ")

        with open("crud_app.txt","r") as file:
            lines = file.readlines()

        updated_lines = []

        for line in lines:

            sid, first, last, email = line.strip().split(", ")

            if sid == update_id:

                new_first = input("New first name: ")
                new_last = input("New last name: ")
                new_email = input("New email: ")

                updated_lines.append(f"{sid}, {new_first}, {new_last}, {new_email}\n")

            else:
                updated_lines.append(line)

        with open("crud_app.txt","w") as file:
            file.writelines(updated_lines)


    elif menu == 4:

        delete_id = input("Enter student ID to delete: ")

        with open("crud_app.txt","r") as file:
            lines = file.readlines()

        with open("crud_app.txt","w") as file:

            for line in lines:

                sid, first, last, email = line.strip().split(", ")

                if sid != delete_id:
                    file.write(line)
                else:
                    available_ids.append(int(sid))

    elif menu == 5:
        print("Goodbye.")
        break

    else:
        print("Invalid choice.")