
def read_file():# am defining a function 
    """
    Prompts the user for a filename and attempts to read its content.
    Handles FileNotFoundError if the file does not exist, and
    """
    while True:
        filename = input("Please enter the filename: ")
        try:
            with open(filename, 'r') as file:
                data = file.read()
                print(f"\ndata of '{filename}':\n{data}")
            break  # Exit the loop if file is read successfully
        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found. Please try again.")# it will as again another file name

read_file()

