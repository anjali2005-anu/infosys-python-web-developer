#single inheritance in code 
# Parent Class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child Class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Creating object
d1 = Dog()

# Calling methods
d1.eat()
d1.bark()




#nultiple inheritance 
# Parent Class 1
class Father:
    def skills1(self):
        print("Father: Driving")

# Parent Class 2
class Mother:
    def skills2(self):
        print("Mother: Cooking")

# Child Class
class Child(Father, Mother):
    def my_skill(self):
        print("Child: Coding")

# Creating object
c1 = Child()

# Calling methods
c1.skills1()
c1.skills2()
c1.my_skill()




#multilevel inheritance
# Grandparent Class
class Animal:
    def eat(self):
        print("Animal is eating")

# Parent Class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Child Class
class Puppy(Dog):
    def weep(self):
        print("Puppy is weeping")

# Creating object
p1 = Puppy()

# Calling methods
p1.eat()
p1.bark()
p1.weep()




#hierarchical inheritance 
# Parent Class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child Class 1
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Child Class 2
class Cat(Animal):
    def meow(self):
        print("Cat is meowing")

# Creating objects
d1 = Dog()
c1 = Cat()

# Calling methods
d1.eat()
d1.bark()

c1.eat()
c1.meow()




# questions
#the init fuction of animal superclass being inherited using the objet of derived class dog code de
# Parent Class
class Animal:
    def __init__(self, name):
        self.name = name
        print("Animal constructor called")

# Child Class
class Dog(Animal):
    def display(self):
        print("Dog name:", self.name)

# Creating object of Dog class
d1 = Dog("Tommy")

# Calling method
d1.display()