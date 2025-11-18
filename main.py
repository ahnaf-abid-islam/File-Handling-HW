# Read the file
file = open('codingal.txt', 'r')
content = file.read()
print("Original content:", content)
file.close()

file = open('codingal.txt', 'w')
file.write("This is new content\n")
file.close()

file = open('codingal.txt', 'r')
content = file.read()
print("After writing:", content)
file.close()

file = open('codingal.txt', 'a')
file.write("This is appended content\n")
file.close()

file = open('codingal.txt', 'r')
content = file.read()
print("After appending:", content)
file.close()