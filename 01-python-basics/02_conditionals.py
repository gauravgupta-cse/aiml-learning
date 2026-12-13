# example-1-color system
# color=input("enter the color")
# if color=="red":
#     print("yes","no")
# else:
#     print("no")

#example 2-check multiple of 5
# n=int(input("enter the number"))
# if(n%5==0):
#     print("it is multiple of 5")
# else:
#     print("it is not")

# match case
color=input("enter the color")
match color:
    case "green":
        print("go")
    case "yellow":
        print("look")
    case "red":
        print("stop")
    case _:
        print("wrong input")