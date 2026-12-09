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
