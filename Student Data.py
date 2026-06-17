file = open("student.txt", "w")

name = input("Enter name: ")
marks = input("Enter marks: ")

file.write("Name: " + name + "\n")
file.write("Marks: " + marks)
file.close()

file = open("student.txt", "r")
content = file.read()
print("\nFile Content:")
print(content)
file.close()