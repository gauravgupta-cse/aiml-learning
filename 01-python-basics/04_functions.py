# def hello(): #function def
#     print("heheh")
# hello() #function call

#example 1-sum of a and b
# def sum(a,b):
#     x=a+b
#     return x
# sum(2,3)

#example 2-avg
# def avg(a,b,c):
#     avg=(a+b+c)/3
#     return avg
# print(avg(1,2,3))

#lamd function
# avg=lambda a,b:a+b
# print(avg(4,5))

#factorial ogf given number n
a=int(input("enter the number"))
def factorial(a):
    f=1
    for i in range(1,a+1):
        f=f*i
    return f
fact=factorial(a)
print(fact)