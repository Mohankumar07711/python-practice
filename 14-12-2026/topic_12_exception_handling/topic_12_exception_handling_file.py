# Topic 12: Exception Handling
# New Problem: Try to open a file that does not exist and handle FileNotFoundError,
# plus catch any other unexpected errors with a generic Exception block.

filename = "missing_file.txt"

try:
    with open(filename, "r") as file:
        data = file.read()
        print("File contents:")
        print(data)
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
