
# file_object = open("file_name", "mode")
try:
    with open("test.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    with open("test.txt", "w") as f:
        f.write("This is a test file.")
        print("File created and written to.")
        message = input("Enter a message to write to the file: ")
        with open("test.txt", "a") as f:
            f.write("\n" + message)
            print("Message appended to the file.")
