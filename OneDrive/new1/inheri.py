class employee :
    def __init__(self,name,id):
        self.name=name 
        self.id = id 
        self.__yo = "idontno"

    def showdetails(self):
        print(f"the name o femployee :{self.id} is {self.name}")
class Programmer(employee):
    def showlang(self):
        print("def lang in spyhotn ")
e = employee("ansul",200)
# e.showdetails()
# e2 = Programmer("asd",23)
# e2.showdetails()
# e2.showlang()
# print(e.__dir__())

              