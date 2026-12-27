# class employee :
#     def __init__(self,name,salary):
#         self.name = name 
#         self.salary = salary 
#     def sow(self):
#         print(f"the salaray of {self.name} is {self.salary}")
#     @classmethod
#     def fromstr(cls,string):
#         return cls(string.split("-")[0],string.split("-")[1])

# e1 = employee("harry",12000)
# string = "john-10000"
# e2 = employee.fromstr(string)
# e2.sow()
class prntcls:
    def prntmthod(self):
        print("yes this is  parenrt cls")

class chldcls(prntcls):
    def prntmthod(self):
        print("anshul")
        super().prntmthod()

    def chldmthd(self):
        print("this is child method")
        super().prntmthod()

child = chldcls()
child.chldmthd()
child.prntmthod()