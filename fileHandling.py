# Open file
f = open("data.txt", "r")

# Read file
content = f.read()

# Print content
print(content)

# Close file
f.close()



#reading a text file
def read_file():
    file = open("data.txt", "r")
    
    content = file.read()
    
    print(content)
    
    file.close()

read_file()



#exception handling class
class AgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise AgeError("Age must be 18 or above")

    print("You are eligible")

except AgeError as e:
    print("Exception:", e)

except ValueError:
    print("Please enter a valid number")

finally:
    print("Program Ended")
    
    


