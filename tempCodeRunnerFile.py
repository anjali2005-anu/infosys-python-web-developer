
#reading a text file message 
# Open file
f = open("data.txt", "r")

# Read file
content = f.read()

# Print content
print(content)

# Close file
f.close()
