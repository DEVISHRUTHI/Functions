'''
#USER DEFINED
#Without return type
def detail():
    print("Shru")
detail()

#With return type
def detail():
    return("Shru")
print(detail())
'''
'''
#Keyword var Arg
#Without return type
def fn(*s):
    print(s)
fn("Shru",12,13)

def fn(*s):
    for i in s:
        print(i)
fn("Shru",12,13)

#With return type
def fn(*s):
    return(s)
print (fn("Shru",12,13))
'''
'''
#Arbitary var Arg
#Without return type
def fn(**s):
    print(s)
fn(Name ='Shru',Age=24)

def fn(**s):
    for i,j in s.items():
        print(i,":",j)
fn(name ='Shru',Age=24)

#With return type
def fn(**s):
    return(s)
print (fn(Name ='Shru',Age=24))
'''
'''
#Positional type
#Without return type

def calc(a,b):
    print(a+b)
    print(a/b)
calc(10,20)

#With return type

def calc(a,b):
    return(a+b)
    return(a/b)
print(calc(10,20))
#return(a/b) why didnt gave any op Ans: can call only one return func
'''
'''
#Getting value in I/P
#Without return type
def cal(a,b):
    print(a+b)
a = int(input("Enter num 1:"))
b = int(input("Enter num 2:"))
cal(a,b)

#With return type
def cal(a,b):
    return(a+b)
a = int(input("Enter num 1:"))
b = int(input("Enter num 2:"))
print(cal(a,b))
'''
'''
#Default Argument
#Without return type

def calc(a=5,b=6):
    print(a+b)
calc()

#with if cond
def calc(a=5,b=6):
    print(a+b)
    print(a*b)
calc(10,20)
'''
'''
#With return type
def calc(a=5,b=6):
    return(a+b)
print (calc())

#With if cond
def calc(a=5,b=6):
    return(a+b)
calc(2):
    print(calc())   
#Why the if doesnt works here ?

'''
'''
#Lambda Function
a = lambda b,c:b+c
print (a(2,3))
x = lambda z,y:z*y
print (x(2,3))
'''
'''
#Filter Function
l =[1,2,3]
def add(x):
    return x%2==0
s=filter(add,l)
print(list(s))
'''
'''
#Map Function
l =[1,2,3]
def add(x):
    return x+x
s=map(add,l)
print(list(s))
'''
'''
#Recursion Function
def login():
    name = input("Ent Name:")
    password = input("Enter password:")
    if name =="Shruthi" and password=="123":
        return "LOGIN SUCCESS"
    else:
        print("LOGIN UNSUCCESSFUL - TRY AGAIN!")
        return login()
print(login())
'''
'''       
#Factorial Num using recursion
def fact(n):
    if n ==1:
        return 1
    else:
        return n+fact(n-1)
n = int(input("Enter a number:"))
print(fact(n))
'''
    



















