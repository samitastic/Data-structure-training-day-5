#program 1
#Reverse List
#Q- Check for palindrome list
# list = [1, 2, 3, 4, 5]
# print(list)
# print(list[::-1])
# if list == list[::-1]:
#      print("Palindrome list")
# else:
#      print("Not palindrome")


#program 2
#Python object oriented programming

# class Student: 
#     roll_no = 101 #data member
#     def studentData(self): #method/ member function
#         print("Student information")
# obj = Student()
# print(obj.roll_no)
# obj.studentData()


#program 3
# class Demo:
#     def __init__(self):
#         print("I am constructure:")
#     def msg(self):
#         print("Hello class !")
# obj1 = Demo() 
# #print(obj1)
# obj2 = Demo()
# obj1.msg()


#program 4
# class Hod:
#     def __init__(self): #constructure
#         self.name='prashant jha' #2 byte
#         self.age=53 #3 byte
#         self.empid=1001 #1 byte
#     def info(self): #instance method
#         print("My name is:", self.name)
#         print("My Age is:", self.age)
#         print("My emp id:", self.empid)    
# obj = Hod() 
# obj.info()        



#program 5
# class Hod:
#     def __init__(self,name,age,rollno):
#         self.name = name
#         self.age = age
#         self.rollno = rollno
#     def show(self):
#         print('name = ',self.name) 
#         print('age = ', self.age)
#         print('rollno = ', self.rollno)   
# obj = Hod('Arjun',45,101)
# obj.show()


#program 6
# class New:
#     def __init__(self):
#         self.a = 10
# obj1 = New()
# obj2 = New()
# obj3 = New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# obj1.a = 20
# print()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


#program 7
#declaring instance variable outside a class by using object
# class Student:
#     def __init__(self):
#         self.s_name = "prashant"
#         self.s_rollno = 101 #declaring a instance var inside a constructure
#     def getdata(self):
#         self.s_mb  = 1212121212 #declaring a instance var inside a instance method
# obj = Student()
# obj.getdata()
# del obj.s_mb #delete the instance variable using obj
# obj.s_branch = "CS" #adding instance variable by using object
# print(obj. __dict__)


#program 8
#static variable
# class New:
#     a = 10
#     def __init__(self):
#         self.name="prashant"
# obj1 = New()
# obj2 = New()
# obj3 = New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# New.a = 50
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


#program 9
# import sys
# class CRUD:
#     def __init___(self):
#         print("Student Management System")
#         self.studentID=[]
#         self.studentName=[]
#         self.studentRollNo=[]
#         self.studentCity=[]
#     def addStudent(self):
#         self.studentID.append(input("Enter student ID: "))
#         self.studentName.append(input("Enter student Name: "))
#         self.studentRollNo.append(input("Enter student RollNo: "))
#         self.studentCity.append(input("Enter student City: "))


#program 10
#instance method
# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name= name #instance variable
#         self.rollno= rollno
#         self.mob= mob
#     def display(self): #instance method
#         print(self.name," ",self.rollno, " ",self.mob)

# stud = Student("prashant", 1001, 2323232323)
# stud.display()


#program 11
# class Student:
    
#     @staticmethod 
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)

#     @staticmethod
#     def contact_detail(mob_no,rollno):
#         print("your contact detail=",mob_no,rollno)

# Student.get_personal_detail("samita","sharma")
# Student.contact_detail(4545454545,1001)


#program 12
#single level inheritance
# class college: #parent class
#     def college_name(self): #member function of college
#         print("Modern College")
# class Student(college): #child class
#     def student_info(self):
#         print("Name: Prashant Jha")
#         print("Branch: Computer Science")
# obj = Student()
# obj.college_name()
# obj.student_info()


#program 13
#multilevel inheritance
# class College: #first class first-level
#     def college_name(self):
#         print("Modern College")

# class Student(College): #second class second - level
#     def student_info(self):
#         print("Name: Samita Sharma")
#         print("Branch: Computer Science")

# class Exam(Student): #child class
#     def subject(self):
#         print("Subject1: Design Engineering")
#         print("Subject2: Math")
#         print("Subject3: C-Language")

# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()


#program 14
#Multiple inheritance
# class SubjMark: #class-1
#     math = int(input("Enter paper of math :"))
#     DE = int(input("Enter paper marks of design engineering :"))
#     C = int(input("Enter paper marks of c language :"))
#     english = int(input("Enter paper marks of english :"))

# class PractMarks:
#     cpract = int(input("Enter practicals marks of c language :"))

# class Result(SubjMark,PractMarks):
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.english>=40 and self.cpract>=20:
#             print("Pass")
#         else:
#             print("Fail")
# obj = Result()
# obj.total()


#program 15
#polymorphism example
# class Principal:
#     def role(self):
#         print("i am managing all activity of college")
# class Dean:
#     def role(self):
#         print('Dean= I am decision taking person')
# class HOD:
#     def role(self):
#         print('HOD= Ihave responsibility of Teachers and Students')
# class Faculty:
#     def role(self):
#         print('Faculty= I have to complete syllabus successfully')
# def func(obj): #called func obj=1.Dean
#     obj.role() #calling func
# campus=[Principal(),Dean(),HOD(),Faculty()]
# for obj in campus: #obj=[0:Principal(),1:Dean(),2:HOD(),3:Faculty()]
#     func(obj) #calling fun


#program 16
# class Arithmatic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None and c!=None:
#             print(a+b+c)
#         else:
#             print("enter atleast two argumment")

# obj = Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)
    

#program 17
# class Arithmatic:
#     def __init__(self):
#         print("There is no argument")
#     def __init__(self,a):
#         print("Passing one argument")
#     def __init__(self,a,b):
#         print("Passing two arguments")

# obj = Arithmatic()
# obj = Arithmatic(10)
# obj = Arithmatic(2,2)


#program 18
#method overriding(parent and child relationship must be thre)
# class Rbi:
#     def home_loan(self):
#         print("Home Loan = 7.5")
#     def carLoan(self):
#         print("Car Loan 8 %")

# class Sbi(Rbi):
#     def home_loan(self):
#         print("Sbi Provide home loan = 6.5")
#         super().home_loan()
# obj = Sbi()
# obj.home_loan() #child class method override the parent class method


#program 19
#constructure overriding
# class Father:
#     def __init__(self):
#         print("Father:= i am allready at breakfast table")

# class Child(Father):
#     def __init__(self):
#         print("child:= i will be late for breakfast")
# obj = Child()



