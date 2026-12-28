class student:
    def __init__(self,name,roll,department):
        self.name=name
        self.roll=roll
        self.department=department
    def display(self):
        print(self.name)
        print(self.roll)
        print(self.department)
        print()

s1=student("ram",1,"cse")
s2=student("ravi",2,"aids")
s3=student("raja",3,"aiml")


s1.display()
s2.display()
s3.display()
