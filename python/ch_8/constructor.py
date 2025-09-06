
class Student :  #class
    
    def __init__(self , name , mark):   #this part is Constructor
        self.name = name
        self.mark = mark
        print("adding new student in database..")
        
s1 = Student("denish",99)  # object
print(s1.name ,s1.mark)