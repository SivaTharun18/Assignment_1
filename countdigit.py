def digitcount(num):
    count=0
    while num!=0:
        count+=1
        num=num//10
    print("number of digits is",count)

a=int(input("enter a number"))
digitcount(a)
