# STUDENT GRADE MANAGEMENT SYSTEM
student_grades = { }

def add_student(name, grades):
    student_grades[name] = grades
    print(f"{name} has been added with {grades}. ")
    
def update_student(name, grades):
    if name in student_grades:
        student_grades[name] = grades
        print(f"{name} is added with marks {grades}")
    else:
        print(f"{name} is not found! ")
        
def remove_student(name, grade):
    if name in student_grades:
        del student_grades[name]
        print(f'student {name} has benn deleted... ')
    else:
        print(f"{name} is not found! ")
        
def view_students():
    if student_grades:
        for name, grades in student_grades.items():
            print(f'{name} : {grades} ')
    else:
        print('no students found! ')
        
        
def main():
    while True:
        print("--- Student Grade Management System ---")
        print('1. add student')
        print('2. update student')
        print('3. remove student')
        print('4. view student')
        print('5. Exit! ')
        
        choice = int(input("enter your choice: "))
        if choice == 1:
            name = input("name of student: ")
            grades = int(input("grades: "))
            add_student(name, grades)
            
        elif choice == 2:
            name = input("enter new name: ") 
            grades = int(input("enter new grade: "))
            update_student(name, grades)
            
        elif choice == 3:
            name = input("enter name to remove: ")
            remove_student(name)
            
        elif choice == 4:
            view_students()
            
        elif choice == 5:
            print("thanks for logging! ")
            break
        else:
            print("Error! Try again. ")
            
main()
    
    