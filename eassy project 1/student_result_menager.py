Student = {}

while True:
    print("\n-----STUDENT NAME APP----")
    print("1. Add student")
    print("2. View student")
    print("3. Check result")
    print("4. Exit")

    choice = input("Enter your choice:")

    # add student
    if choice == "1":
        name = input("enter student name:")
        marks = int (input("Enter your marks:"))
        Student[name] = marks
        print (f"{name} sucessfully added!:")

        #view students
    elif choice == "2":
        if not Student:
            print("No studnt found! ")
        else:
            for name,marks in Student.items():
                print (name,":",marks)

    #check result
    elif choice == "3":
        name = input("enter student name: ")

        if name in Student:
            marks = Student[name]

            if marks >= 40 :
                print("pass")
            else:
                print("fail")
        
        else:
            print("student not found:")
    
    # exit
    elif choice == "4":
        print ("exiting...")
        break

    else:
        print ("invalid input...")