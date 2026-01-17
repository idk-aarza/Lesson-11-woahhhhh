class Person():
    def __init__(self, name, idnumber):
        self.name= name
        self.idnumber= idnumber
        
    def details(self):
        print(self.name)
        print(self.idnumber)
        
class Employee(Person):
    def __init__(self, salary, post, name, idnumber):
        self.salary=salary
        self.post=post
        
        Person.__init__(self, name, idnumber)
    
obj=Employee( 2000000, "CE0", "Penguin", 731025)
obj.details()