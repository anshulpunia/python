# f = open('mf.txt','r')
# i =0
# # while True:
# #  i = i+1

#  line = f.readline()
#  if not line :
#   break 
#  m1 = int(line.split(",")[0])
#  m2 = int(line.split(",")[1])
#  m3 = int(line.split(",")[2])
#  print(f"marks o fstudent {i} are {m1}")
#  print(f"marks o fstudent {i} are {m2}")
# #  print(f"marks o fstudent {i} are {m3}")
# f = open('myfile.txt','w')
# lines = ['line1\n','line2\n','line3\n']
# f.writelines(lines)
# # print(type(lines))
# f.close()
with open('mf.txt','r') as f :
    print(type(f))
    f.seek(10)
    data = f.read(5)
    print(data)
    
    print(f.tell())
    f.truncate(10)
    
    