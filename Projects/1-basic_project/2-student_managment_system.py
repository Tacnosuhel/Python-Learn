class Student:
  all_students:list=[]

  def __init__(self,roll_num,name,marks):
    self.roll_num=roll_num
    self.name=name
    self.marks=marks

  @classmethod
  def find_studnet_by_roll(cls,roll):
    for student in cls.all_students:
      if student.roll_num == roll:
        return student
    return None

  def update_marks(self,new_marks):
    self.marks=new_marks

  def show_details(self):
    print(f"\n Student roll Number {self.roll_num} | Student name {self.name} | Student Marks {self.marks} ")

  @classmethod  # classmethod ki baad wale function m hum jo argument de rhe hai vo khud class hai 
  def add_student(cls):
    roll=int(input("\n Enter Student Roll Number "))
    name=input("\n Enter Student name ")
    marks=int(input("\n Enter Student marks "))

    student=cls(roll,name,marks)
    cls.all_students.append(student)

    print(f"\n Studnet {name} Added Succesfully ")

  @classmethod
  def update_student_marks(cls):
    roll=int(input("\n Enter Student Roll Number "))
    student=cls.find_studnet_by_roll(roll)
    if student:
      new_marks=int(input("\n Enter New Marks "))
      student.update_marks(new_marks)
      print(f"\n Student {student.name} Marks Successfully Update ")
    else:
      print("\n Student Not Found ")

  @classmethod
  def show_all_student(cls):
    if not cls.all_students:
      print("No Students Founds ")
      return
    for student in cls.all_students:
      student.show_details()

# ====================
# main function 
def menu():
  while True:
    print("\n==================== Student Mng System ====================")
    print("\n 1 : Add Student")
    print("\n 2 : Update Student Marks")
    print("\n 3 : Show All Students")
    print("\n 4 : Exit")

    choice=int(input("\n Enter Your Option ( 1 - 4 ) : "))

    if choice == 1:
      Student.add_student()
    elif choice == 2:
      Student.update_student_marks()
    elif choice == 3:
      Student.show_all_student()
    elif choice == 4:
      print("\n Exiting Student Mgmt System. Goodbye!")
      break
    else:
      print("\n Invalid choice. Please Try Again")

if __name__== "__main__":
  menu()