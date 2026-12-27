with open ('mf.txt','w') as f :
    f.write('hello world')
    # f.seek(10)
    f.truncate(30)
    # data = f.read(3)
    # print(data)
with open ('mf.txt','r') as f :
    print(f.read())