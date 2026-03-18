marks=int(input("Enter your marks:",))
if marks>=80:
   print("congratulation you passed with a grade A:",)
else:
   print("Work harder next time:")
   if marks>=60: 
    print("good work your grade is B:",)
    if marks>=50:
       print("your grade is a c+:",)
       if marks>=40:
          print("sorry but you failed your exam your grade is c-:")
       else:
          print( "sorry but you failed your exam grade is D")

