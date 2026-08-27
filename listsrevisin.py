# names=["ayaansh","ryan","kyle","sam","jason"]
# names.append("alistar")
# names.remove("ayaansh")
# print(names[0])
# print(len(names))
# for i in range(0,len(names)):
#     print(names[i])
# for name in names:
#        # print(name)
#        if name=="ayaansh":
#              print("ayaansh")
import random
marks=[]
for i in range(20):
   a=random.randint(0,100) 
   marks.append(a)
small=[]
medium=[]
large=[]
for mark in marks:
    if mark<=30:
      small.append(mark)
    elif mark >=31 and mark <=69:
       medium.append(mark)
    elif mark >=70:
       large.append(mark)
print(large)

