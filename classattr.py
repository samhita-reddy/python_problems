class Student():
    college_name = "GEETANJALI"

    def __init__(self,name,marks):
        self.name = name   #this data is diff for every object hence we define by self.data
        self.marks = marks
        print("adding a new student...")
   
s1=Student("sam",100)
print(Student.college_name)    # rem we dont use brackets in writing classs here 
print(s1.name)