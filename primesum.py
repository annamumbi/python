primetotal=0
for number in range(2,100):
        isprime=True
        for divisor in range(2,number):
             if number% divisor==0:
                 isprime=False
             break
        if isprime==True:
                 primetotal+=number
                 print("the sum of prime numbers is: ", primetotal)  
                 print(number)
            
   