'''import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))

server.listen(1)

print("Server is waiting...")

conn, addr = server.accept()

print("Connected with:", addr)

data = conn.recv(1024)

print("Client:", data.decode())

conn.send("Hello Client!".encode())

conn.close()
server.close()
'''
#regular expression
import re

text = "Hello World"

pattern = r"^Hello"

if re.search(pattern, text):
    print("String starts with Hello")
else:
    print("String does not start with Hello")



#email validation  in regular expression    
import re

email = input("Enter your email: ")

pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")    



  
 #age data phone validation code
    import re

#  Age Validation
def validate_age(age):
    if re.match(r'^(1[0-9]{2}|[1-9][0-9]?)$', age):
        print("Valid Age")
    else:
        print("Invalid Age")


#  Phone Number Validation
def validate_phone(phone):
    if re.match(r'^[6-9][0-9]{9}$', phone):
        print("Valid Phone Number")
    else:
        print("Invalid Phone Number")

       
 #age data phone validation code
    import re

#  Age Validation
def validate_age(age):
    if re.match(r'^(1[0-9]{2}|[1-9][0-9]?)$', age):
        print("Valid Age")
    else:
        print("Invalid Age")


#  Phone Number Validation
def validate_phone(phone):
    if re.match(r'^[6-9][0-9]{9}$', phone):
        print("Valid Phone Number")
    else:
        print("Invalid Phone Number")


#  Date Validation
def validate_date(date):
    if re.match(r'^(0[1-9]|[12][0-9]|3[01])-(0[1-9]|1[0-2])-[0-9]{4}$', date):
        print("Valid Date")
    else:
        print("Invalid Date")


# Hashtag Validation
def validate_hashtag(tag):
    if re.match(r'^#[A-Za-z0-9_]+$', tag):
        print("Valid Hashtag")
    else:
        print("Invalid Hashtag")


# Function Calling
validate_age("21")
validate_phone("9876543210")
validate_date("09-12-2026")
validate_hashtag("#Python123")   


# Open file
f = open("data.txt", "r")

# Read file
content = f.read()

# Print content
print(content)

# Close file
f.close()
