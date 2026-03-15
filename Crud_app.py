def names():

    
    while True:

        menu = int(input("\t1.Show students \n" \
    "        2.Add students\n" \
    "        3.Update student\n" \
    "        4.Delete student\n" \
    "        5.Exist\n " \
    "Choose: "))
        if menu == 1:
            with open("crud_app.txt", "r") as file:
                print(file.read())
        elif menu == 2:
            user_input_2 = str(input("Student name: "))
            student_age = int(input("Student age: "))
            with open("crud_app.txt", "a") as file:
                file.write(f"{user_input_2}, {student_age}\n")
        elif menu == 3:
            updated_lines = []
            update_student = input("Choose a student: ")
            new_student_name = str(input("Update student name: "))
            new_student_age = int(input("Updated student age: "))
            with open("crud_app.txt", "r") as file:
                lines = file.readlines()
            
                for line in lines:
                    name, age = line.strip().split(",")

                    if name == update_student:
                        updated_lines.append(f"{new_student_name}, {new_student_age}\n")
                    else:
                        updated_lines.append(line)
                    
                
            with open("crud_app.txt", "w") as file:
                file.writelines(updated_lines)
        elif menu == 4:
            user_delete = input("Who do you want to delete?: ")
            with open("crud_app.txt", "r") as file:
                lines = file.readlines()
            with open("crud_app.txt", "w") as file:
                with open("crud_app.txt", "w") as file:
                    for line in lines:
                        name, age = line.strip().split(", ")
                        if name != user_delete:
                            file.write(line)
        elif menu == 5:
            print("Goodbye.")
            break
        else:
            print("invalid input.")

names()