class Student():
    college_name ="GCET"  #class attribute
    name = "anonymous"
    #default constructor 
    def __init__(self):
        pass
#parameterized constructor 
    def __init__(self,fullname,marks): 
        self.name= fullname #name is a new variable   (obj attr>class attr)
        self.marks= marks# obj attribute 
        print("adding a new student in database...")
# the parameter self can also be written as abcd instead of self but for understanding using self is better 
s1 = Student("karan",6)
print(s1.name) #karan will get printed
print(s1.marks)




''' we can access variables inside the class or create new variables such as name using self
usually programmers give same name, here insteadd of fullname we can use name;
constructor whose parameter matches will get executed '''


s2= Student("sam",98)
print(s2.name)
print(s2.college_name)     # this is the way to access a class attr
print(Student.college_name)  #or this