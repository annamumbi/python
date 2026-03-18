for number in range (1,100):
        isprime=True
        for  divisor in range(2, number):
            if number% divisor==0:
                 isprime=False
            continue
        else:
            if isprime==True:
             print(number)

