students=[]
while True:
    print("1. Add student info")
    print("2. remove student info")
    print("3. View student info")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name : ")
        id = int(input("Enter student id : "))
        dept= input("Enter your department :")
        student = {"name": name, 
                   "id": id, 
                   "dept": dept}
        
        students.append(student)
        print("Student info added successfully!")
        

    elif choice == "2":
        id = int(input("Enter student id to remove : "))
        found = False
        for info in students:
            if info["id"] == id:
                students.remove(info)
                print("Student info removed successfully!")
                found = True
                break
        if not found:
            print("Student with the given ID not found.")


    elif choice == "3":
        print("\n students list :")
        if len(students) == 0:
            print("No student info available.")
        else:

         for info in students:
            print("Name:", info["name"])
            print("ID:", info["id"])
            print("Department:", info["dept"])
            print("-------------")

    elif choice == "4":
        print("program exited successfully!")
        break
    else:
        print("Invalid choice!")