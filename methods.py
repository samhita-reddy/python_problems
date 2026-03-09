class Student():
    college_name = "GCET"


    def __init__(self,name,marks):
      self.name=name
      self.marks=marks

    def welcome(self):
       print("welcome student,",self.name)

    def get_marks(self):
     return  self.marks
    
s1=Student("samhita",98)
s1.welcome()  #this is how u call a method
print(s1.get_marks())