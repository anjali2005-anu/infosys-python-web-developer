#class classname:
    #statement
class Student:
    name = "Anjali"
    age = 21
    college_name = "Arya College"
# Creating Object
s1 = Student()

# Accessing variables
print(s1.name)
print(s1.age)
print(s1.college_name)


#defining init problem and self problem
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
# Object creation
s1 = Student("Anjali", 21)
s1.display()
    
    
#create object "tarjan" of human class  and display its info using display_info() fuctions     
class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
# Create object
tarjan = Human("Tarjan", 21, "Male")
# Display object information
tarjan.display_info()



#change the property of the object
class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
# Create object
tarjan = Human("Tarjan", 21, "Male")
# Display original information
tarjan.display_info()
# Change properties
tarjan.name = "Anjali"
tarjan.age = 22
tarjan.gender = "Female"
print("\nUpdated Information:")
# Display updated information
tarjan.display_info()




#delete an object
class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        
# Create object
tarjan = Human("Tarjan", 21, "Male")

# Display information
tarjan.display_info()

# Delete object
del tarjan

print("Object deleted successfully")




# attribute existence ka code ki ye h ya nhi class me 
class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)

# Create object
tarjan = Human("Tarjan", 21, "Male")

# Check age property exists or not
if hasattr(tarjan, 'age'):
    print("Age property exists")
else:
    print("Age property does not exist")
    



#lets  create a car class with the properties .model,brand,fuel type and price and also add the method one to display the cars detail and another the calculate the price after applying discount
class Car:
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price

    # Method 1: Display car details
    def display_info(self):
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price:", self.price)

    # Method 2: Calculate discounted price
    def calculate_discount(self, discount):
        discount_amount = self.price * discount / 100
        final_price = self.price - discount_amount
        print("Discount:", discount, "%")
        print("Final Price:", final_price)

# Creating object
car1 = Car("Swift", "Maruti", "Petrol", 800000)

# Display car details
car1.display_info()

# Calculate price after discount
car1.calculate_discount(10)
