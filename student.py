student_data=input("Enter student name , roll number and age (separated by space) : ")
with open('student.txt','a') as file:
    file.write(student_data+'\n')
print('Student data added successfully!')
with open('student.txt','r') as file:
    print('Student Data')
    print("----------------")
    print(file.read())