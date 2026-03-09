class Student():
    name = "samhita" # name is an attribute
    def __init__(self):    
         print(self)
         print("adding a new student in database")      # innit is nothing but a constructer 
# everything inside the innit function runs when u define an object and run it
# the self parameter is nothing but the object itself 

s1=Student() #s1 is an object 
print(s1)   # we basically get the location of the object, it is the same as print(self)
print(s1.name)