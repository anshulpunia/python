# class person :
#     def __init__(self,n,o):
#         print("hey i am a person")
#         self.name = n
#         self.occ = o 

#     def info(self):
#         print(f"{self.name} is a {self.occ}")

# a  = person("anshul","stu")
# b  = person("noo","dont")

# # a.occ = "boss"
# a.info()
def greet(fx):
    def mfx(*args,**kwargs):
        print("gm")
        fx(*args,**kwargs)
        print("gn")
    return mfx 

# @greet
def hello():
    print("hello world")

# @greet
def add(a,b):
    print(a+b)

# greet(hello)()
# hello()
greet(add)(11,2)