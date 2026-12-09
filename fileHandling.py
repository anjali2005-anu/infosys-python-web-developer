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
