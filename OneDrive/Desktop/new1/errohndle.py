a = input("enter the no between 4 and 9  ")
try :
 if(a.lower()=="exit"):
  print("you are saved ")
 else :
  a_int = int(a)
  if a_int<4 or a_int>9 :
   raise ValueError("enter the no again ")



except Exception as e :
 print(e)


