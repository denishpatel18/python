# #  Q2
# list =[1,4,9,16,25,36,49,64,81,100]

# for val in list:
#     print(val)


tup =(1,4,9,16,25,36,49,64,81,100 , 49)
x=4
idx=0
for val in tup:
    if(val ==x):
        print("number found at indx",idx)
        break
    idx+=1