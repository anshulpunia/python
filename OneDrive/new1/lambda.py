# def double(x):

#     return x*2
# double = lambda x : x*2
# avg = lambda a,b,c : (a+b+c)/3
# # print(avg(12,12,12))
# def cube(x):
#     return x*x*x

# l = [1,2,3,4,5]
# # newl = []
# # for item in l :
# #     newl.append(cube(item))
# newl = list(map(cube,l))
# print(newl)
# def filter_func(a):
#     return a>4
# nl = list(filter(filter_func,newl))
# print(nl)
from functools import reduce
no = [1,2,3,4,5]
sum = reduce(lambda x,y:x+y,no)
print(sum)