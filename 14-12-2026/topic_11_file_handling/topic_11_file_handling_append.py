# Topic 11: File Handling
# New Problem: Append additional lines to an existing file, then read and display the full contents.

# Append new lines to the existing sample file
with open("sample.txt", "a") as file:
    file.write("This is an appended line 4.\n")
    file.write("This is an appended line 5.\n")
    file.write("Appending to a file is also easy.\n")

# Read the file and display its full contents after appending
with open("sample.txt", "r") as file:
    contents = file.read()
    print("File contents after appending:\n")
    print(contents)
