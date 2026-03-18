marks={"english" : 50,"math":60,"CRE":50,"kiswahili":20,}
total = 0
average=0
for y, i in marks.items():
    print(y,":",i)
    total += i
   
    average=total/ len(marks)
    
print("total marks is: ",total)
print("average marks:",average)

print("marks from highest to smallest:",)