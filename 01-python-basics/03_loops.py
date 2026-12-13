# while loop:
#example 1
# count=1
# while count<5:
#     print("hello wold")
#     print("hello")
#     count=count+1

#example 2
# count=5
# while count>=1:
#     print(count)
#     count=count-1

#example 3
#table from 1 to 10
# a=int(input("enter the number"))
# i=1
# while i<=10:
#     print(a,"*",i,"=",a*i)
#     i=i+1

#example-4
#print odd numbers using continue statement
i=1
# while i<=10:
#     if(i%2==0):
#         i=i+1
#         continue
#     print(i)
#     i=i+1

#for loop
# string="hello"
# for val in string:
#     print(val)
# range-based
# for i in range(5):
#     print(i)

#in-memebership operator
# string="hello"
# if 'o' in string:
#     print("hi")

#exaample-5 vowel count
# string=input("enter the string")
# c=0
# for i in string:
#     if i in "aeiou":
#         c=c+1
# print("total count is",c)

#example-6 sum of first n natural number
a=int(input("enter the upto number"))
sum=0
for i in range(1,a+1):
    sum=sum+i
print("the sum is",sum)

