"Static and Instance variable"

"""class Student:
    def __init__(self, roll):
        self.roll = roll
        
    def display(self):
        print(self.roll)    

"instance variable creates a"
"separate memory for each object"
obj1 = Student(10)
obj2 = Student(20)
obj3 = Student(30)
obj1.display()
obj2.display()
obj3.display()

obj1.roll = 100 
print()
obj1.display()
obj2.display()
obj3.display()"""
"""obj2 and obj3 has seperate memories 
hence their value do not change
"""



class College:
    collegename = "Modern College"  # static variable (1 memory)

    def __init__(self):
        self.studentname = "prashant"  # instance variable (3 separate memory)


principal = College()  # object creation
teacher = College()
accountant = College()

print("principal=", principal.collegename, "....", principal.studentname)
print("teacher =", teacher.collegename, "....", teacher.studentname)
print("accountant=", accountant.collegename, "....", accountant.studentname)

College.collegename = "HBD"  # second way to add static variable
principal.studentname = "prashant jha"

print("principal=", principal.collegename, "|", principal.studentname)
print("teacher =", teacher.collegename, "|", teacher.studentname)
print("accountant=", accountant.collegename, "|", accountant.studentname)
   
   
"""collegename is a static/class variable,
 so changing College.
 
 collegename to "HBD" changes it for all three objects.
studentname is an instance variable,

 so changing principal.studentname affects only principal.
 
teacher and accountant retain "prashant"."""   


mylist = [[100, 198, 333, 323],
          [122, 232, 221, 111],
          [223, 565, 245, 764]]

newlist = []

for i in range(3):  # i = 0
    j = 0  # j = 3
    max = mylist[i][j]

    for j in range(4):
        c_max = mylist[i][j]

        if max < c_max:
            max = c_max

    newlist.append(max)

print(newlist)