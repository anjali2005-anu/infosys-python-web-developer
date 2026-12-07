# local variable code 
def student():
    name = "Anjali"
    age = 21
    print(name)
    print(age)
student()

# global variable code 
name = "Anjali"
age = 21
def student():
    print(name)
    print(age)
student()
print(name)
print(age)

# same name different variable 
x = 100  # Global Variable
def my_function():
    x = 50  # Local Variable
    print("Local x =", x)
my_function()
print("Global x =", x)


# using the global keyword
total = 100
def add():
    global total
    total = total + 50
    print(total)
add()


#nested function
def outer(a):
    def inner(b):
        print(a + b)
    inner(20)
outer(10)

#non local keyword
def counter():
    count = 0
    def increase():
        nonlocal count
        count = count + 1
    increase()
    increase()
    increase()
    print("Count:", count)
counter()


#LEGB in action code
x = "Global"
def outer():
    x = "Enclosing"
    def inner():
        x = "Local"
        print(x)
    inner()
outer()

# error finding
n=1
def f():
    n+=1
    f()
    #cannot access local variable 'n' where it is not associated with a value

n = 1
def f():
    global n
    n += 1
    print(n)
f()


def f():
    y=5
    f()
    print(y)
     #RecursionError: maximum recursion depth exceeded
    def f():
        y = 5
        print(y)
        f()
        
    def f():
     print (x)
     global x       
     #usko fucnction me define krne se phle declare krna jruri he 
    def f():
      global x
    print(x)
x = 10
f()


#syntex error
#non local ka use nested func me hota he
#outer()
#def inner():
#nonlocal x
def outer():
    x = 10
    def inner():
        nonlocal x
        x = 20
        print(x)
    inner()
outer()


#que 1 
n=5
def f():
    n=10
    print(n)
    
    f()
    print(n)
    
n = 5
def f():
    n = 10
    print(n)

    f()
    print(n)

f()
    

#que 2
total=0
def add(n):
    total=total+n
    add(5)
    print(total)

total = 0
def add(n):
    global total
    total = total + n
    print(total)
    
add(5)
add(5)
add(5)

#que 3 
def outer():
    n=5
    def inner():
        nonlocal n
        n=n+3
        inner()
        inner()
        return n
    print (outer())

def outer():
    n = 5
    def inner():
        nonlocal n
        n = n + 3
        return n
    inner()
    inner()

    print(n)
outer()
