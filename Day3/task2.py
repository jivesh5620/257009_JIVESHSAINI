def ran():
    import random
    num = random.randint(-100,100)

    print("Generated Number is:", num)

    #check positive or negative
    if num>0 :
        print("Number is Positive", num)
    else :
        print("Number is Negative", num)
    if num%5==0:
        print("Number is Divisible by 5",num)
    else :
        print("Number is Not Divisible by 5",num) 
    if(num%2==0):
        print("Number is Even",num)
    else:
        print("Number is Odd",num)    

ran()