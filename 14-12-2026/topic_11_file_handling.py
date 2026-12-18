# Topic 11: File Handling
# Problem: Create a text file, write a few lines to it, then read the file and display its contents.

# Write content to a file
with open("sample.txt", "w") as file:
    file.write("Hello, this is line 1.\n")
    file.write("This is line 2.\n")
    file.write("Python file handling is easy.\n")

# Read the file and display its contents
with open("sample.txt", "r") as file:
    contents = file.read()
    print(contents)
